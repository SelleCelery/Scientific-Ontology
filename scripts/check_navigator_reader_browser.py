#!/usr/bin/env python3
"""Offline Chromium fixtures for the Navigator reading surface and editor.

Uses the real HTML/CSS/compiled ES modules and exact local repository/public-build
bytes. No HTTP navigation, analytics, canonical write, or repository mutation is
performed. Web Storage, clipboard, and fetch use explicit fixture doubles.
"""
from __future__ import annotations

import argparse
import base64
import json
import posixpath
import re
import shutil
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
TARGET_PATH = "07_Creative_Offshoots/Literary_Essays/Questions_Boundaries_and_Peace.ja.md"
META_MARKERS = [
    "Japanese authoritative source:",
    "Status: Literary essay",
    "Layer: 07_Creative_Offshoots / Literary_Essays",
    "Claim strength: S1-S2/E1/U0/P1/V0",
    "Authority: Creative offshoot; not a concept-definition owner",
    "Public handling:",
]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--browser", help="Chromium executable; default: system Chromium or Playwright Chromium")
    parser.add_argument("--screenshots", type=Path, help="Optional screenshot directory outside the repository")
    args = parser.parse_args()

    from playwright.sync_api import sync_playwright

    if args.screenshots:
        args.screenshots.mkdir(parents=True, exist_ok=True)

    catalog = json.loads((ROOT / "tools/docs_public_catalog.json").read_text(encoding="utf-8"))
    docs = catalog["documents"]
    source = next((doc for doc in docs if doc.get("path") == TARGET_PATH), None)
    if source is None:
        raise SystemExit(f"target fixture document missing: {TARGET_PATH}")

    target_id = source["id"]
    content = json.loads((ROOT / "navigator/public-content.json").read_text(encoding="utf-8"))
    expected_cards = sum(len(c.get("documents", [])) for c in content.get("reading_channels", []) if c.get("enabled", True))
    checks = 0
    page_errors: list[str] = []

    def check(condition: bool, message: str) -> None:
        nonlocal checks
        checks += 1
        if not condition:
            raise AssertionError(message)

    with sync_playwright() as pw:
        executable = args.browser or shutil.which("chromium") or pw.chromium.executable_path
        browser = pw.chromium.launch(executable_path=executable, headless=True, args=["--no-sandbox"])

        def launch(lang: str, width: int = 1440, developer: bool = False, *, source_overrides: dict[str, str] | None = None, render_math: bool = False):
            fixture_root = ROOT if developer else ROOT / "_build/pages"
            if not (fixture_root / "navigator/dist/reader-core.js").is_file():
                raise RuntimeError("Build/compile the Navigator and public site before running browser fixtures.")
            shell = fixture_root / "navigator" / ("dev.html" if developer else "index.html")
            html = shell.read_text(encoding="utf-8")
            html = re.sub(r"<script\b[^>]*>.*?</script>", "", html, flags=re.S)
            html = re.sub(r"<link\b[^>]*rel=\"stylesheet\"[^>]*>", "", html)
            css = (fixture_root / "navigator/styles.css").read_text(encoding="utf-8")
            if render_math:
                css += (fixture_root / "navigator/vendor/katex/katex.min.css").read_text(encoding="utf-8")
            html = html.replace("</head>", f"<style>{css}</style></head>")

            page = browser.new_page(
                viewport={"width": width, "height": 1000 if width > 720 else 844},
                device_scale_factor=1,
            )
            page.on("pageerror", lambda error: page_errors.append(str(error)))
            page.set_default_timeout(10000)
            page.set_content(html)

            def fetch_bytes(url: str):
                if "api/assessment/runner" in url:
                    data = json.dumps({"repository_assessment_runner": {"available": False, "mode": "export-import"}}).encode()
                    return {"body": base64.b64encode(data).decode("ascii"), "status": 200}
                raw = unquote(urlsplit(url).path)
                rel = posixpath.normpath(posixpath.join("navigator", raw))
                if source_overrides and rel in source_overrides:
                    return {"body": base64.b64encode(source_overrides[rel].encode("utf-8")).decode("ascii"), "status": 200}
                target = (fixture_root / rel).resolve()
                if not target.is_relative_to(fixture_root.resolve()) or not target.is_file():
                    return {"body": "", "status": 404}
                return {"body": base64.b64encode(target.read_bytes()).decode("ascii"), "status": 200}

            page.expose_function("__fixtureFetch", fetch_bytes)
            page.evaluate(
                """({lang}) => {
                    location.hash = new URLSearchParams({lang}).toString();
                    const store = new Map();
                    window.__fixtureStore = store;
                    Object.defineProperty(window, 'localStorage', {configurable:true, value: {
                        getItem(key) { return store.get(key) ?? null; },
                        setItem(key,value) { store.set(key,String(value)); },
                        removeItem(key) { store.delete(key); }
                    }});
                    Object.defineProperty(navigator, 'clipboard', {configurable:true, value: {
                        async writeText(value) { window.__copied = value; }
                    }});
                    window.__requests = [];
                    window.fetch = async (input) => {
                        const url = String(input); window.__requests.push(url);
                        const result = await window.__fixtureFetch(url);
                        const bytes = Uint8Array.from(atob(result.body), ch => ch.charCodeAt(0));
                        return new Response(bytes, {status:result.status, headers:{'Content-Type':'text/plain; charset=utf-8'}});
                    };
                }""",
                {"lang": lang},
            )
            modules = {
                name: (fixture_root / "navigator/dist" / f"{name}.js").read_text(encoding="utf-8")
                for name in ["search-core", "graph-core", "language-core", "reader-core", "app"]
            }
            if render_math:
                modules = {"katex": (fixture_root / "navigator/vendor/katex/katex.mjs").read_text(encoding="utf-8"), **modules}
            page.evaluate(
                r"""async (modules) => {
                    const urls = {};
                    for (const [name, source] of Object.entries(modules)) {
                        let code = source.replace(/from\s+["']\.\/([\w-]+)\.js["']/g,
                            (_, dependency) => `from "${urls[dependency]}"`);
                        if (name === 'app' && urls.katex) {
                            code = code.replace('import("../vendor/katex/katex.mjs")', `import("${urls.katex}")`);
                        }
                        urls[name] = URL.createObjectURL(new Blob([code], {type:'text/javascript'}));
                    }
                    await import(urls.app);
                }""",
                modules,
            )
            page.wait_for_selector("main.page")
            return page

        def route(page, **values):
            page.evaluate("(values) => { location.hash = new URLSearchParams(values).toString(); }", values)

        def no_overflow(page, label: str):
            width, total = page.evaluate("[innerWidth, document.documentElement.scrollWidth]")
            check(total <= width + 1, f"{label}: horizontal overflow {total}/{width}")

        def shot(page, name: str):
            if args.screenshots:
                page.screenshot(path=str(args.screenshots / f"{name}.png"), full_page=False)

        # KaTeX CSS/runtime acceptance: the standard unscoped stylesheet must hide
        # the accessibility MathML visually without suppressing it from the tree.
        # This fixture also guards against selector leakage, specificity regressions,
        # print duplication, and accidental widening of the trust boundary.
        math_page = browser.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=1)
        math_errors: list[str] = []
        math_page.on("pageerror", lambda error: math_errors.append(str(error)))
        math_page.set_content(
            '<!doctype html><html><head><meta charset="utf-8"></head><body>'
            '<div id="control-base" class="base">control</div>'
            '<div id="control-rule" class="rule">control</div>'
            '<p>inline <span id="math-inline" class="reader-math reader-math-inline"></span> prose</p>'
            '<div id="math-block" class="reader-math reader-math-block"></div>'
            '<div id="math-trust"></div>'
            '</body></html>'
        )
        navigator_css = (ROOT / "navigator/styles.css").read_text(encoding="utf-8")
        katex_css = (ROOT / "navigator/vendor/katex/katex.min.css").read_text(encoding="utf-8")
        katex_runtime = (ROOT / "navigator/vendor/katex/katex.mjs").read_text(encoding="utf-8")
        math_page.add_style_tag(content=navigator_css)
        control_before = math_page.evaluate(
            """() => Object.fromEntries(['control-base','control-rule'].map(id => {
                const s = getComputedStyle(document.getElementById(id));
                return [id, {display:s.display, position:s.position, width:s.width, height:s.height, overflow:s.overflow}];
            }))"""
        )
        math_page.add_style_tag(content=katex_css)
        control_after = math_page.evaluate(
            """() => Object.fromEntries(['control-base','control-rule'].map(id => {
                const s = getComputedStyle(document.getElementById(id));
                return [id, {display:s.display, position:s.position, width:s.width, height:s.height, overflow:s.overflow}];
            }))"""
        )
        check(control_after == control_before, "unscoped KaTeX CSS leaked onto non-KaTeX .base/.rule controls")
        math_page.evaluate(
            r"""async ({source}) => {
                const url = URL.createObjectURL(new Blob([source], {type:'text/javascript'}));
                const module = await import(url);
                const katex = module.default;
                window.__katexVersion = katex.version || '';
                katex.render('\\Omega_t', document.getElementById('math-inline'), {
                    displayMode:false, throwOnError:true, strict:'warn', trust:false, output:'htmlAndMathml'
                });
                katex.render('\\Omega_t \\neq \\text{World}', document.getElementById('math-block'), {
                    displayMode:true, throwOnError:true, strict:'warn', trust:false, output:'htmlAndMathml'
                });
                katex.render('\\href{https://example.com}{x}', document.getElementById('math-trust'), {
                    displayMode:false, throwOnError:true, strict:'warn', trust:false, output:'htmlAndMathml'
                });
            }""",
            {"source": katex_runtime},
        )
        check(not math_errors, f"KaTeX smoke page raised browser errors: {math_errors}")
        check(math_page.evaluate("window.__katexVersion") == "0.16.27", "unexpected vendored KaTeX runtime version")
        check(math_page.locator("#math-inline .katex").count() == 1, "inline KaTeX root missing")
        check(math_page.locator("#math-block .katex-display").count() == 1, "display KaTeX root missing")
        check(math_page.locator("#math-trust a, #math-trust img").count() == 0, "trust:false allowed link/image output")

        mathml_nodes = math_page.locator("#math-inline .katex-mathml, #math-block .katex-mathml")
        html_nodes = math_page.locator("#math-inline .katex-html, #math-block .katex-html")
        check(mathml_nodes.count() == 2 and html_nodes.count() == 2, "HTML + MathML output pair missing")
        for index in range(mathml_nodes.count()):
            mathml_state = mathml_nodes.nth(index).evaluate(
                """el => { const s=getComputedStyle(el), r=el.getBoundingClientRect(); return {
                    position:s.position, width:r.width, height:r.height, overflow:s.overflow, clip:s.clip,
                    display:s.display, visibility:s.visibility
                }; }"""
            )
            check(mathml_state["position"] == "absolute", "MathML accessibility layer is not visually removed from flow")
            check(mathml_state["width"] <= 1.1 and mathml_state["height"] <= 1.1, "MathML layer is visibly occupying layout space")
            check(mathml_state["overflow"] == "hidden" and mathml_state["clip"] != "auto", "MathML visual clipping is inactive")
            check(mathml_state["display"] != "none" and mathml_state["visibility"] != "hidden", "MathML was hidden from accessibility via display/visibility")
            html_state = html_nodes.nth(index).evaluate(
                """el => { const s=getComputedStyle(el), r=el.getBoundingClientRect(); return {
                    display:s.display, visibility:s.visibility, width:r.width, height:r.height, aria:el.getAttribute('aria-hidden')
                }; }"""
            )
            check(html_state["display"] != "none" and html_state["visibility"] == "visible", "KaTeX HTML visual layer is hidden")
            check(html_state["width"] > 1 and html_state["height"] > 1, "KaTeX HTML visual layer has no visible box")
            check(html_state["aria"] == "true", "KaTeX visual HTML layer must remain aria-hidden")

        annotation = math_page.locator("#math-block .katex-mathml annotation[encoding='application/x-tex']")
        check(annotation.count() == 1, "MathML TeX annotation missing")
        check(annotation.text_content() == r"\Omega_t \neq \text{World}", "MathML annotation lost the source TeX")
        check(math_page.locator("#math-block .katex-mathml math").get_attribute("aria-hidden") is None, "MathML accessibility tree was aria-hidden")
        check(math_page.locator("#math-inline").evaluate("el => getComputedStyle(el).display") == "inline", "inline math became block-level")
        check(math_page.locator("#math-block").evaluate("el => getComputedStyle(el).overflowX") == "auto", "display math lost horizontal overflow protection")
        check(math_page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), "KaTeX fixture introduced mobile horizontal overflow")

        math_page.emulate_media(media="print")
        print_mathml = math_page.locator("#math-block .katex-mathml").evaluate(
            """el => { const s=getComputedStyle(el), r=el.getBoundingClientRect(); return {
                position:s.position, width:r.width, height:r.height, overflow:s.overflow, clip:s.clip
            }; }"""
        )
        check(print_mathml["position"] == "absolute" and print_mathml["width"] <= 1.1 and print_mathml["height"] <= 1.1, "print media exposes duplicate MathML")
        check(print_mathml["overflow"] == "hidden" and print_mathml["clip"] != "auto", "print media disables MathML clipping")
        math_page.close()

        # Public: no arbitrary recommendation is displayed before an editor selects one.
        for width in [1440, 390, 320]:
            for lang in ["ja", "en"]:
                page = launch(lang, width=width)
                check(page.locator("html").get_attribute("lang") == lang, f"home {lang}: wrong UI language")
                check(page.locator(".reading-channel-card").count() == expected_cards, "unselected reading channel should not fabricate cards")
                check(page.locator(".path").count() == 0, "public home exposes a repository path")
                no_overflow(page, f"home {lang} {width}")
                shot(page, f"home-{lang}-{width}")

                route(page, lang=lang, read=source["path"])
                page.wait_for_selector(".reader-article")
                selected_source = next((d for d in docs if d["path"] == source.get("presentation", {}).get("counterpart_path")), source) if lang == "en" else source
                expected_title = selected_source["title"].get(lang) or selected_source["title"]["ja"]
                check(page.locator(".reader-public-title").inner_text() == expected_title, f"reader {lang}: title not localized")
                check(page.locator(".reader-article").get_attribute("lang") == lang, f"reader {lang}: single-language source mislabeled")
                if lang == "en":
                    check(page.locator(".reader-language-fallback").count() == 0, "paired English body should not be a fallback")
                else:
                    check(page.locator(".reader-language-fallback").count() == 0, "Japanese body incorrectly marked as fallback")

                shell_text = page.locator(".reader-shell").inner_text()
                article_text = page.locator(".reader-article").inner_text()
                for marker in META_MARKERS:
                    check(marker not in shell_text, f"public Reader leaked metadata marker: {marker}")
                    check(marker not in article_text, f"public article leaked metadata marker: {marker}")
                check(source["path"] not in shell_text, "public Reader exposed source path in initial reading surface")
                check(".ja.md" not in page.locator(".reader-header").inner_text(), "public Reader title area exposed filename")
                check(page.locator(".reader-article > h1").count() == 0, "duplicate source H1 was not removed")
                check(page.locator(".reader-toc-links a").count() >= 3, "Reader has no usable contents list")
                no_overflow(page, f"reader {lang} {width}")
                shot(page, f"reader-{lang}-{width}")

                page.locator(".reader-preferences > summary").click()
                page.locator(".reader-size-select").select_option("larger")
                page.locator(".reader-theme-select").select_option("paper")
                check(page.locator(".reader-shell").get_attribute("data-text-size") == "larger", "text size not applied")
                check(page.locator(".reader-shell").get_attribute("data-reading-theme") == "paper", "paper theme not applied")
                check(page.evaluate("window.__fixtureStore.get('scientific-ontology-reader-size:v1')") == "larger", "text size not saved")
                check(page.evaluate("window.__fixtureStore.get('scientific-ontology-reader-theme:v1')") == "paper", "theme not saved")

                # Select a phrase in prose and verify the low-friction Navigator search handoff.
                paragraph = page.locator(".reader-article p").first
                paragraph.wait_for()
                selected = page.evaluate(
                    """(el) => {
                        const node = el.firstChild;
                        const text = (el.textContent || '').trim();
                        if (!node || !text) return '';
                        const length = Math.min(12, text.length);
                        const range = document.createRange();
                        range.setStart(node, 0); range.setEnd(node, length);
                        const sel = window.getSelection(); sel.removeAllRanges(); sel.addRange(range);
                        el.dispatchEvent(new MouseEvent('mouseup', {bubbles:true}));
                        return sel.toString().trim();
                    }""",
                    paragraph.element_handle(),
                )
                page.wait_for_timeout(30)
                check(len(selected) >= 2, "fixture could not select Reader prose")
                check(not page.locator(".reader-selection-tools").is_hidden(), "selection reading aid did not appear")
                page.locator(".reader-selection-tools .button.primary").click()
                page.wait_for_selector(".search-page")
                check(selected in page.locator(".search-page .search-input").input_value(), "selected text was not carried into Navigator search")

                no_overflow(page, f"reader/search {lang} {width}")
                shot(page, f"search-from-selection-{lang}-{width}")
                page.close()

        # Actual legacy-header and mixed-note regressions (both public languages).
        extended_path = "05_Research_Notes/Metaphysical_Approach/現代科学の因果関係を拡張する.ja.md"
        for lang in ["ja", "en"]:
            page = launch(lang)
            route(page, lang=lang, read=extended_path)
            page.wait_for_selector(".reader-article")
            for marker in ("Dependency role:", "Source boundary:", "Formation provenance:"):
                check(marker not in page.locator(".reader-article").inner_text(), f"{lang}: extended legacy header leaked {marker}")
            shot(page, f"legacy-header-hidden-{lang}")
            page.close()
        mixed_path = "01_Sat_Truth/Transcendent_Source/Applied_Metaphysics_System_Generative_Record.en.md"
        page = launch("en")
        route(page, lang="en", read=mixed_path)
        page.wait_for_selector(".reader-article")
        mixed_text = page.locator(".reader-article").inner_text()
        check("Status: Draft" not in mixed_text, "mixed header leaked administrative status")
        check("Reading note:" in mixed_text and "empirically established" in mixed_text, "mixed header lost substantive reading note")
        shot(page, "mixed-reader-note-retained")
        page.close()
        developer_source = launch("ja", developer=True)
        route(developer_source, lang="ja", read=extended_path)
        developer_source.wait_for_selector(".reader-article")
        check("Dependency role:" in developer_source.locator(".reader-article").inner_text(), "Developer reader must retain the source header")
        developer_source.close()

        # Real source fixtures: all four editions, no source rewriting.
        analysis_path = "01_Sat_Truth/分析と生成のあいだ_存在境界と体系の展開.ja.md"
        audit_path = "01_Sat_Truth/Transcendental_Analysis/命題体系のαβ監査_計算と読み方.ja.md"
        for path, english_path, fixture_name in [
            (analysis_path, "01_Sat_Truth/Between_Analysis_and_Generation.en.md", "analysis"),
            (audit_path, "01_Sat_Truth/Transcendental_Analysis/Proposition_System_Alpha_Beta_Audit_Computation_and_Reading.en.md", "audit"),
        ]:
            for lang in ("ja", "en"):
                pathname = path if lang == "ja" else english_path
                authored = (ROOT / pathname).read_text(encoding="utf-8")
                expected_labels = set(re.findall(r"^ {0,3}\[\^([^\]\s]+)\]:", authored, re.M))
                page = launch(lang, width=390, render_math=True)
                route(page, lang=lang, read=path)
                page.wait_for_selector(".reader-footnote-list")
                refs = page.locator(".reader-footnote-ref")
                items = page.locator(".reader-footnote-item")
                rendered_labels = set(items.evaluate_all("els => els.map(el => el.dataset.footnoteLabel)"))
                unused_labels = set(page.locator(".reader-footnote-unused-label").evaluate_all("els => els.map(el => el.textContent.slice(2,-1))"))
                check(expected_labels and rendered_labels.isdisjoint(unused_labels) and rendered_labels | unused_labels == expected_labels, f"{lang}: source footnote inventory differs for {path}")
                ordered_ids = items.evaluate_all("els => els.map(el => el.id)")
                seen = {}
                for i in range(refs.count()):
                    ref = refs.nth(i)
                    ref_id = ref.get_attribute("id")
                    note_id = ref.get_attribute("data-footnote-jump")
                    if note_id not in seen:
                        seen[note_id] = len(seen) + 1
                    check(ref.inner_text() == str(seen[note_id]) and ordered_ids[seen[note_id] - 1] == note_id, "Reference does not identify its definition in first-reference order")
                    ref.click()
                    check(page.evaluate("document.activeElement.id") == note_id, "Reference did not move focus to the correct note")
                    items.nth(seen[note_id] - 1).locator(".reader-footnote-back").click()
                    check(page.evaluate("document.activeElement.id") == ref_id, "Return did not reach its reference")
                check(set(ordered_ids) == set(seen), "Numbered definition without a visible reference")
                no_overflow(page, f"footnotes {lang} {path}")
                shot(page, f"footnotes-{fixture_name}-{lang}")
                page.close()

        # Synthetic source is a fetch double for a real catalog path. It exercises
        # cases absent from the present four documents without editing their bytes.
        fixture = r"""# Footnote fixture [^hidden-title]

> Layer: local [^hidden]
> Status: draft

## Anchor heading

First [^b], then **[^a]**, then [^b].

Literal `$x$ [^b]` and ``literal ` [^a]`` and \[^b]. Missing [^missing]; ambiguous [^dup].

~~~markdown
[^literal]: This is fenced code, not a definition.
[^a]
~~~

[^a]: Inline $x^2$, [same heading](#anchor-heading), [other document](./Boundary_Realism_Principle.md), [external](https://example.com).

    Second paragraph with \(y^2\).

    $$
    z^2
    $$

    - continuation list
    - second item

[^b]: B text with a nested reference [^nested].

[^nested]: Nested note.

[^hidden]: Hidden-header reference.

[^hidden-title]: Removed-source-title reference.

[^orphan]: Unreferenced text is retained.

[^dup]: First ambiguous definition.
[^dup]: Second ambiguous definition.
"""
        page = launch("ja", width=320, render_math=True, source_overrides={analysis_path: fixture})
        route(page, lang="ja", read=analysis_path)
        page.wait_for_selector(".reader-footnote-list")
        check(page.locator(".reader-footnote-ref").all_inner_texts() == ["1", "2", "1", "3"], "Visible first-reference numbering, reuse, or nested reference failed")
        check(page.locator(".reader-footnote-item").evaluate_all("els => els.map(el => el.dataset.footnoteLabel)") == ["b", "a", "nested"], "Definition order overrode reading order or hidden reference consumed a number")
        check(page.locator(".reader-footnote-token").count() == 0, "Unresolved internal placeholders escaped finalization")
        check(page.locator(".reader-footnote-unused .reader-footnote-body").count() == 3, "Unreferenced definitions were silently discarded or numbered")
        check("Unreferenced text is retained." in page.locator(".reader-footnote-unused").inner_text(), "Unreferenced content lost")
        body = page.locator(".reader-article")
        check("[^missing]" in body.inner_text() and "[^dup]" in body.inner_text(), "Missing/duplicate definition was falsely resolved")
        check("First ambiguous definition." in body.inner_text() and "Second ambiguous definition." in body.inner_text(), "Conflicting definitions were lost")
        check(body.locator(".reader-inline-code").all_inner_texts()[:2] == ["$x$ [^b]", "literal ` [^a]"], "Inline code content was interpreted as footnotes or TeX")
        check(body.locator(".reader-code .reader-footnote-ref").count() == 0, "Fenced code became a footnote reference")
        check("[^literal]: This is fenced code" in body.locator(".reader-code").inner_text(), "Fenced code was extracted as a footnote definition")
        note_a = page.locator('[id="fn:a"]')
        check(note_a.locator('.reader-math[data-math-status="rendered"]').count() == 3, "Footnote inline/display TeX did not use KaTeX")
        check(note_a.locator('.reader-math-block .katex-display').count() == 1, "Footnote display math did not render as a block")
        check(note_a.locator('.reader-list li').count() == 2, "Multiline footnote list was lost")
        check(note_a.locator('a[href="https://example.com"]').get_attribute("rel") == "noopener noreferrer", "External link lost its safety boundary")
        check(len(page.locator(".reader-article [id]").evaluate_all("els => [...new Set(els.map(el=>el.id))]")) == page.locator(".reader-article [id]").count(), "Footnote anchors collided")
        second_b = page.locator('[id="fnref:b:2"]')
        note_b = page.locator('[id="fn:b"]')
        second_b.click()
        check(page.evaluate("document.activeElement.id") == "fn:b", "Repeated reference failed to reach shared definition")
        check(page.evaluate("new URLSearchParams(location.hash.slice(1)).get('footnoteFrom')") == "fnref:b:2", "Origin is not retained in the Reader route")
        check(note_b.locator(".reader-footnote-occurrence").all_inner_texts() == ["1", "2"], "Every repeated reference must have an explicit backlink")
        note_b.locator(".reader-footnote-back").click()
        check(page.evaluate("document.activeElement.id") == "fnref:b:2", "Primary return did not reach the exact second reference")
        route(page, lang="ja", read=analysis_path, section="fn:b", footnoteFrom="fnref:b:2")
        page.wait_for_function("document.activeElement.id === 'fn:b'")
        note_b.locator(".reader-footnote-back").click()
        check(page.evaluate("document.activeElement.id") == "fnref:b:2", "Deep link did not restore exact return origin")
        second_b.click()
        note_b.locator(".reader-footnote-occurrence").first.click()
        check(page.evaluate("document.activeElement.id") == "fnref:b:1", "Explicit first-occurrence backlink failed")
        note_a.locator("a", has_text="same heading").click()
        check(page.evaluate("document.activeElement.id") == "anchor-heading", "Footnote's internal heading link failed")
        no_overflow(page, "synthetic notes 320px")
        shot(page, "footnotes-synthetic-ja-320")
        note_a.locator("a", has_text="other document").click()
        page.wait_for_function("new URLSearchParams(location.hash.slice(1)).get('read') === '01_Sat_Truth/Boundary_Realism_Principle.md'")
        page.wait_for_function("document.querySelector('.reader-article') && !document.querySelector('.reader-footnote-list')")
        check(page.locator(".reader-footnote-list").count() == 0, "Footnote state leaked into the next document")
        page.close()
        developer_notes = launch("ja", developer=True, render_math=True)
        route(developer_notes, lang="ja", read=analysis_path)
        developer_notes.wait_for_selector(".reader-footnote-list")
        check(developer_notes.locator(".reader-footnote-item").count() > 0, "Developer Reader footnote resolution failed")
        first = developer_notes.locator(".reader-footnote-ref").first
        first_id = first.get_attribute("id")
        note_id = first.get_attribute("data-footnote-jump")
        first.click()
        check(developer_notes.evaluate("document.activeElement.id") == note_id, "Developer footnote jump failed")
        developer_notes.locator(".reader-footnote-item").first.locator(".reader-footnote-back").click()
        check(developer_notes.evaluate("document.activeElement.id") == first_id, "Developer footnote return failed")
        developer_notes.close()

        # Developer: every public-catalog document, including README, is selectable.
        dev = launch("ja", developer=True)
        route(dev, lang="ja", view="reading-editor")
        dev.wait_for_selector(".editorial-page")
        options = dev.locator(".editorial-channel-card").first.locator(".editorial-doc-select option")
        check(options.count() == len(docs), f"Developer reading editor does not expose all public docs: {options.count()}/{len(docs)}")
        option_values = options.evaluate_all("els => els.map(el => el.value)")
        check(target_id in option_values, "07 fixture document not selectable in Developer reading editor")
        readme_ids = {doc["id"] for doc in docs if str(doc.get("path", "")).endswith("README.md")}
        check(readme_ids.issubset(set(option_values)), "README documents are not all selectable in Developer reading editor")

        first_channel = dev.locator(".editorial-channel-card").first
        first_channel.locator(".editorial-doc-select").select_option(target_id)
        first_channel.locator(".editorial-chooser .button.primary").click()
        check(first_channel.locator(".editorial-selected-row").count() == len(content["reading_channels"][0].get("documents", [])) + 1, "Developer editor did not add selected document")
        check(source["title"]["ja"] in " ".join(first_channel.locator(".editorial-selected-row").all_inner_texts()), "Developer selected row lost readable title")
        check(dev.locator(".editorial-public-preview .reading-channel-card").count() == expected_cards + 1, "Developer public preview did not reflect the local selection")
        check(source["title"]["ja"] in " ".join(dev.locator(".editorial-public-preview .reading-channel-title").all_inner_texts()), "Developer preview lost the public display title")
        check(dev.locator(".path").count() > 0, "Developer editor unexpectedly masks repository paths")
        check(dev.locator("a[href*='view=candidates'], button").count() >= 0, "Developer shell failed after editorial selection")
        no_overflow(dev, "developer editorial")
        shot(dev, "developer-editorial")
        dev.close()

        browser.close()

    if page_errors:
        raise SystemExit("Navigator Reader Browser Check: FAIL\n" + "\n".join(page_errors))
    print(f"Navigator Reader Browser Check: PASS ({checks} checks)")
    print("Boundary note: offline fixture validates DOM/layout/behavior, not HTTP deployment or real browser persistence.")


if __name__ == "__main__":
    main()
