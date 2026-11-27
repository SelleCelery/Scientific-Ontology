import { preferredDocumentForLanguage, presentationKeyForDocument } from "./language-core.js";
// Reader presentation only: neither canonical metadata nor assessment state.
const TEXT = {
    document: ["文書", "Document"],
    read: ["本文を読む", "Read"],
    toc: ["目次", "Contents"],
    readingTools: ["読書設定", "Reading settings"],
    textSize: ["文字", "Text size"],
    standard: ["標準", "Standard"],
    large: ["大", "Large"],
    larger: ["特大", "Larger"],
    theme: ["配色", "Theme"],
    themeSystem: ["端末に合わせる", "System"],
    themeLight: ["明るい", "Light"],
    themeDark: ["暗い", "Dark"],
    themePaper: ["紙", "Paper"],
    copyLink: ["リンクをコピー", "Copy link"],
    copied: ["リンクをコピーしました。", "Link copied."],
    copyFailed: ["コピーできませんでした。アドレス欄のURLをコピーしてください。", "Copy was unavailable. Copy the URL from the address bar instead."],
    settingsNotSaved: ["このブラウザでは設定を保存できません。今回の表示には適用しました。", "This browser could not save the setting. It has been applied for this visit."],
    selectedSearch: ["選択した語句を探す", "Search selected text"],
    selectedSearchShort: ["この語句を探す", "Search this text"],
    selectedDismiss: ["閉じる", "Close"],
    selectionHint: ["分からない語句は本文で選択すると、そのままNavigator内を検索できます。", "Select an unfamiliar phrase in the text to search the Navigator without retyping it."],
    unavailable: ["この文書は読書用カタログにありません。メニューから選び直してください。", "This document is not in the reading catalog. Choose a document from the menu."],
    loadFailed: ["本文を正しく読み込めませんでした。再読み込みしても続く場合は、原ファイルの確認が必要です。", "The document could not be read correctly. Reload the page; if the problem persists, the source file needs checking."],
    graphNotFound: ["関係の出発点を一つに特定できません。検索結果の「関係を見る」から開いてください。", "A unique starting point could not be found. Open Relations from a document in the search results."],
    chapterNotFound: ["指定された節が見つからないため、文書の先頭を表示しています。", "The requested section was not found. The document is shown from the beginning."],
    sectionAfterLanguage: ["言語版を切り替えました。見出しの対応を仮定せず、文書の先頭から表示します。", "Language edition changed. The document opens at the beginning because section correspondence is not assumed."],
    relatedIntro: ["本文リンクまたは明示された関係でつながる文書です。人気や重要度の順位ではありません。", "Documents connected by a source link or a declared relation. This is not a popularity or importance ranking."],
    brand: ["存在境界論", "Scientific Ontology"],
    subtitle: ["Scientific Ontology · 読書ナビゲーター", "Reading Navigator"],
    homeLabel: ["存在境界論の読書トップへ", "Scientific Ontology reading home"],
    footer: ["検索上の関連と概念の同一性、関係と真理、本文リンクと定義の所有は、それぞれ別です。", "Search association is not conceptual identity; a relation is not truth; a source link is not definition ownership."],
    startIntro: ["全体の見取り図と、読み進めるための入口を確認できます。", "An overview of the framework and the routes into it."],
    layerCount: ["この層の文書", "Documents in this layer"],
    fallbackJa: ["本文は日本語", "Text in Japanese"],
    fallbackEn: ["本文は英語", "Text in English"],
    editorialEditor: ["読書編集", "Reading editor"],
    editorialExport: ["選択をJSON出力", "Export selection JSON"],
    editorialImport: ["JSONを読み込む", "Import JSON"],
    editorialReset: ["現在の公開設定へ戻す", "Reset to published settings"],
    editorialAdd: ["追加", "Add"],
    editorialRemove: ["外す", "Remove"],
    editorialUp: ["上へ", "Up"],
    editorialDown: ["下へ", "Down"],
    editorialPreview: ["公開プレビュー", "Public preview"],
    editorialAllDocs: ["公開カタログの全文書", "All documents in the public catalog"],
    editorialSavedLocal: ["この選択はブラウザ内だけに保存されています。公開設定の変更にはJSONを出力し、repository-side applyを通します。", "This selection is saved only in this browser. Export JSON and use the repository-side apply step to change the public configuration."],
};
export function readerText(lang, key) {
    return TEXT[key][lang === "ja" ? 0 : 1];
}
export function isTechnicalLabel(label, doc) {
    const clean = label.trim().replace(/^`|`$/g, "");
    if (!clean)
        return true;
    const path = String(doc?.path ?? "");
    if ([doc?.id, doc?.doc_id, path, path.split("/").at(-1)].filter(Boolean).includes(clean))
        return true;
    return /^(?:doc|observed|path-family):/.test(clean) || /(?:^|[/\\])[^\s]+\.(?:md|markdown)(?:#.*)?$/i.test(clean);
}
export function publicDocumentTitle(doc, lang) {
    const title = doc.title;
    const candidates = typeof title === "string" ? [title] : [title?.[lang], title?.[lang === "ja" ? "en" : "ja"]];
    for (const value of candidates) {
        if (typeof value === "string" && value.trim() && !isTechnicalLabel(value, doc))
            return value.trim();
    }
    return readerText(lang, "document");
}
export function publicLinkLabel(label, doc, lang) {
    // Preserve authored prose; replace mechanical filename/identity labels only.
    return isTechnicalLabel(label, doc) ? publicDocumentTitle(doc, lang) : label;
}
export function sectionSlug(text) {
    return text.normalize("NFKC").toLowerCase()
        .replace(/[`*_~[\](){}<>]/g, "")
        .replace(/[^\p{Letter}\p{Number}]+/gu, "-")
        .replace(/^-+|-+$/g, "") || "section";
}
export function fragmentFromLink(href) {
    const index = href.indexOf("#");
    if (index < 0)
        return "";
    const fragment = href.slice(index + 1);
    try {
        return decodeURIComponent(fragment);
    }
    catch {
        return fragment;
    }
}
export function isEscaped(text, index) {
    let slashes = 0;
    for (let i = index - 1; i >= 0 && text[i] === "\\"; i -= 1)
        slashes += 1;
    return slashes % 2 === 1;
}
function findInlineDollarClose(text, start) {
    for (let i = start + 1; i < text.length; i += 1) {
        if (text[i] === "\n")
            return -1;
        if (text[i] !== "$" || isEscaped(text, i))
            continue;
        if (text[i - 1]?.trim() === "")
            continue;
        // Pandoc-style guard: avoid reading currency such as "$100-$200" as math.
        if (/\d/.test(text[i + 1] ?? ""))
            continue;
        return i;
    }
    return -1;
}
function findInlineParenClose(text, start) {
    for (let i = start + 2; i + 1 < text.length; i += 1) {
        if (text[i] === "\n")
            return -1;
        if (text[i] === "\\" && text[i + 1] === ")" && !isEscaped(text, i))
            return i;
    }
    return -1;
}
/** Split prose into raw text and TeX math without interpreting Markdown code spans. */
export function splitInlineMath(text) {
    const output = [];
    let cursor = 0;
    let i = 0;
    const pushText = (end) => {
        if (end > cursor)
            output.push({ kind: "text", value: text.slice(cursor, end) });
    };
    while (i < text.length) {
        // A matching backtick run protects literal TeX and footnote examples.
        if (text[i] === "`" && !isEscaped(text, i) && text[i - 1] !== "`") {
            const run = text.slice(i).match(/^`+/)[0];
            const close = new RegExp(`(?<!\x60)${run}(?!\x60)`, "g");
            close.lastIndex = i + run.length;
            const end = close.exec(text);
            if (end) {
                i = end.index + run.length;
                continue;
            }
            i += run.length;
            continue;
        }
        if (text[i] === "\\" && text[i + 1] === "(" && !isEscaped(text, i)) {
            const close = findInlineParenClose(text, i);
            if (close >= 0) {
                const value = text.slice(i + 2, close);
                if (value.trim()) {
                    pushText(i);
                    output.push({ kind: "math", value, delimiter: "\\(" });
                    cursor = close + 2;
                    i = cursor;
                    continue;
                }
            }
        }
        if (text[i] === "$" && !isEscaped(text, i) && text[i - 1] !== "$" && text[i + 1] !== "$" && text[i + 1] && !/\s/.test(text[i + 1])) {
            const close = findInlineDollarClose(text, i);
            if (close >= 0) {
                const value = text.slice(i + 1, close);
                if (value.trim()) {
                    pushText(i);
                    output.push({ kind: "math", value, delimiter: "$" });
                    cursor = close + 1;
                    i = cursor;
                    continue;
                }
            }
        }
        i += 1;
    }
    if (cursor < text.length)
        output.push({ kind: "text", value: text.slice(cursor) });
    if (!output.length)
        output.push({ kind: "text", value: text });
    return output;
}
/** Parse a display-math block beginning at lines[start]. Returns null for ordinary prose. */
export function displayMathBlockAt(lines, start) {
    const line = lines[start] ?? "";
    const trimmed = line.trim();
    if (trimmed.startsWith("$$")) {
        if (trimmed.length > 4 && trimmed.endsWith("$$")) {
            const tex = trimmed.slice(2, -2).trim();
            return tex ? { tex, nextIndex: start + 1, delimiter: "$$" } : null;
        }
        if (trimmed === "$$") {
            const body = [];
            let i = start + 1;
            while (i < lines.length && lines[i].trim() !== "$$") {
                body.push(lines[i]);
                i += 1;
            }
            if (i < lines.length && body.join("\n").trim()) {
                return { tex: body.join("\n").trim(), nextIndex: i + 1, delimiter: "$$" };
            }
        }
    }
    if (trimmed.startsWith("\\[")) {
        if (trimmed.length > 4 && trimmed.endsWith("\\]")) {
            const tex = trimmed.slice(2, -2).trim();
            return tex ? { tex, nextIndex: start + 1, delimiter: "\\[" } : null;
        }
        if (trimmed === "\\[") {
            const body = [];
            let i = start + 1;
            while (i < lines.length && lines[i].trim() !== "\\]") {
                body.push(lines[i]);
                i += 1;
            }
            if (i < lines.length && body.join("\n").trim()) {
                return { tex: body.join("\n").trim(), nextIndex: i + 1, delimiter: "\\[" };
            }
        }
    }
    return null;
}
export function isDisplayMathStart(line) {
    const trimmed = line.trim();
    return trimmed === "$$" || /^\$\$.+\$\$$/.test(trimmed) || trimmed === "\\[" || /^\\\[.+\\\]$/.test(trimmed);
}
export function markdownFenceAt(line) {
    const match = line.match(/^ {0,3}(`{3,}|~{3,})[ \t]*(.*)$/);
    if (!match || (match[1][0] === "`" && match[2].includes("`")))
        return null;
    return { marker: match[1], language: match[2].trim().split(/\s+/)[0] ?? "" };
}
export function isMarkdownFenceClose(line, fence) {
    const match = line.match(/^ {0,3}(`{3,}|~{3,})[ \t]*$/);
    return Boolean(match && match[1][0] === fence.marker[0] && match[1].length >= fence.marker.length);
}
/** Document-local definitions, not a general Markdown AST or link inventory.
 * Keep ambiguous/empty definitions in the original body. Code/math are literal.
 * Four-space or tab continuation lines can contain normal block Markdown.
 */
export function extractFootnotes(text) {
    const lines = text.replace(/\r\n?/g, "\n").split("\n");
    const candidates = [];
    const counts = new Map();
    let fence = null;
    for (let i = 0; i < lines.length;) {
        if (fence) {
            if (isMarkdownFenceClose(lines[i], fence))
                fence = null;
            i += 1;
            continue;
        }
        fence = markdownFenceAt(lines[i]);
        if (fence) {
            i += 1;
            continue;
        }
        const math = displayMathBlockAt(lines, i);
        if (math) {
            i = math.nextIndex;
            continue;
        }
        const match = lines[i].match(/^ {0,3}\[\^([^\]\s]+)\]:[ \t]*(.*)$/);
        if (!match) {
            i += 1;
            continue;
        }
        const start = i++;
        const label = match[1];
        const content = [match[2]];
        while (i < lines.length) {
            const continuation = lines[i].match(/^(?: {4}|\t)(.*)$/);
            if (continuation) {
                content.push(continuation[1]);
                i += 1;
                continue;
            }
            if (!lines[i].trim()) {
                let next = i + 1;
                while (next < lines.length && !lines[next].trim())
                    next += 1;
                if (next < lines.length && /^(?: {4}|\t)/.test(lines[next])) {
                    content.push(...lines.slice(i, next).map(() => ""));
                    i = next;
                    continue;
                }
            }
            break;
        }
        counts.set(label, (counts.get(label) ?? 0) + 1);
        candidates.push({ label, start, end: i, content: content.join("\n") });
    }
    const definitions = new Map();
    for (const candidate of candidates) {
        if (counts.get(candidate.label) !== 1 || !candidate.content.trim())
            continue;
        definitions.set(candidate.label, candidate.content);
        for (let i = candidate.start; i < candidate.end; i += 1)
            lines[i] = "";
    }
    return { body: lines.join("\n"), definitions };
}
// null: not a recognized legacy header (preserve everything).
// []: pure legacy header; otherwise return substantive note lines to retain.
// A missing/stale policy fails open, never guesses fields from document prose.
export function sourceHeaderPresentation(text, policy) {
    if (!policy || typeof policy !== "object")
        return null;
    const config = policy;
    const key = (value) => value.normalize("NFKC").trim().toLowerCase();
    if (!Array.isArray(config.legacy_header_fields) || !Array.isArray(config.reader_note_fields))
        return null;
    const metadata = new Set();
    const notes = new Set();
    for (const [values, target] of [[config.legacy_header_fields, metadata], [config.reader_note_fields, notes]]) {
        for (const value of values) {
            if (typeof value !== "string" || value !== value.trim() || !key(value) || /[:*\r\n]/.test(key(value)))
                return null;
            const name = key(value);
            if (metadata.has(name) || notes.has(name))
                return null;
            target.add(name);
        }
    }
    if (!metadata.size)
        return null;
    const recognized = new Set();
    const retained = [];
    let separator = false;
    for (const line of text.split(/\r?\n/)) {
        if (!line.trim()) {
            separator = retained.length > 0;
            continue;
        }
        // Accept plain and bold field names, including full-width colons.
        const match = line.trim().match(/^(?:\*\*([^*:：]+?)[：:]\*\*|\*\*([^*:：]+?)\*\*\s*[：:]|([^*:：]+?)\s*[：:])/);
        if (!match)
            return null;
        const name = key(match[1] ?? match[2] ?? match[3]);
        if (metadata.has(name)) {
            recognized.add(name);
            continue;
        }
        if (!notes.has(name))
            return null;
        if (separator)
            retained.push("");
        retained.push(line);
        separator = false;
    }
    // Never treat a lone label or an ordinary quotation as a managed header.
    return recognized.size >= 2 ? retained : null;
}
export function documentKey(doc) {
    return String(doc.id ?? doc.doc_id ?? doc.path ?? "");
}
export function documentForEditorialId(documents, documentId) {
    return documents.find((doc) => documentKey(doc) === documentId);
}
export function readingChannels(content) {
    return [...(content.reading_channels ?? [])]
        .filter((channel) => channel && typeof channel === "object")
        .sort((a, b) => Number(a.order ?? 999) - Number(b.order ?? 999) || String(a.id ?? "").localeCompare(String(b.id ?? ""), "en"));
}
export function readingChannelEntries(channel, documents, lang) {
    const seen = new Set();
    const output = [];
    for (const rawId of channel.documents ?? []) {
        const documentId = String(rawId ?? "");
        const source = documentForEditorialId(documents, documentId);
        if (!source)
            continue;
        const document = preferredDocumentForLanguage(source, documents, lang);
        const family = presentationKeyForDocument(document);
        if (seen.has(family))
            continue;
        seen.add(family);
        output.push({ documentId, source, document });
    }
    return output;
}
export function sameEditorialSelection(a, b) {
    return JSON.stringify(a ?? []) === JSON.stringify(b ?? []);
}
