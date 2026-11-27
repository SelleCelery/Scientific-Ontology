#!/usr/bin/env node
/** Reader/editorial presentation checks. Run after: tsc -p navigator/tsconfig.json */
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import {
  publicDocumentTitle, publicLinkLabel, isTechnicalLabel,
  readingChannels, readingChannelEntries, documentForEditorialId,
  sectionSlug, fragmentFromLink, sourceHeaderPresentation, readerText,
  splitInlineMath, displayMathBlockAt, isDisplayMathStart, extractFootnotes, markdownFenceAt, isMarkdownFenceClose,
} from '../navigator/dist/reader-core.js';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const read = (rel) => JSON.parse(fs.readFileSync(path.join(root, rel), 'utf8'));
const catalog = read('tools/docs_public_catalog.json');
const docs = catalog.documents;
const headerPolicy = catalog.header_policy;
const content = read('navigator/public-content.json');
let assertions = 0;
function check(condition, message) { assertions++; assert.ok(condition, message); }

for (const lang of ['ja', 'en']) {
  for (const doc of docs) {
    const title = publicDocumentTitle(doc, lang);
    check(Boolean(title), `${lang}: empty title: ${doc.path}`);
    check(!isTechnicalLabel(title, doc), `${lang}: technical title: ${doc.path}`);
    check(title !== readerText(lang, 'document'), `${lang}: existing catalog title was lost: ${doc.path}`);
    check(publicLinkLabel(String(doc.path), doc, lang) === title, `${lang}: link path is not masked: ${doc.path}`);
    check(publicLinkLabel(String(doc.path).split('/').at(-1), doc, lang) === title, `${lang}: filename is not masked: ${doc.path}`);
    check(publicLinkLabel('An authored description', doc, lang) === 'An authored description', 'Authored prose must remain unchanged');
  }
  for (const channel of readingChannels(content)) {
    const entries = readingChannelEntries(channel, docs, lang);
    check(entries.length <= (channel.documents ?? []).length, `${lang}: reading channel expansion is invalid: ${channel.id}`);
    for (const entry of entries) {
      check(Boolean(documentForEditorialId(docs, entry.documentId)), `Unknown editorial document: ${entry.documentId}`);
      check(fs.existsSync(path.join(root, entry.document.path)), `Reading-channel source is missing: ${entry.document.path}`);
    }
  }
  for (const layer of content.layers) {
    check(Boolean(layer.label?.[lang]), `Missing localized layer label: ${layer.id}`);
    check(!String(layer.label[lang]).includes(String(layer.path)), `Raw layer path shown in ${lang}`);
  }
}

const rootReadme = docs.find((doc) => doc.path === 'README.md');
const literaryFixture = docs.find((doc) => String(doc.path).endsWith('/Questions_Boundaries_and_Peace.ja.md'));
check(Boolean(rootReadme), 'Root README must remain eligible for editorial selection');
check(Boolean(literaryFixture), '07 literary fixture must remain eligible for editorial selection');
for (const lang of ['ja', 'en']) {
  const entries = readingChannelEntries({documents:[rootReadme.id,literaryFixture.id]}, docs, lang);
  check(entries.length === 2, `${lang}: arbitrary README + 07 editorial selection did not resolve`);
  check(entries.every((entry) => Boolean(publicDocumentTitle(entry.document, lang))), `${lang}: editorial selection lost readable title`);
}

const mock = {id:'example',path:'sub/Example.ja.md',title:{ja:'例の文書',en:'Example document'}};
check(publicDocumentTitle({id:'raw_id',title:{}}, 'en') === 'Document', 'Missing title must not leak an ID');
check(publicDocumentTitle({...mock,title:{en:'sub/Example.ja.md',ja:'例の文書'}}, 'en') === '例の文書', 'Technical titles must fall back to a real localized title');
check(publicLinkLabel('`Example.ja.md`',mock,'en') === 'Example document', 'Inline code filenames must be masked');
check(publicLinkLabel('Example.en.md',mock,'ja') === '例の文書', 'Counterpart filenames must be masked');
check(sectionSlug('Chapter I. Definitions') === 'chapter-i-definitions', 'English section slug');
check(sectionSlug('第1章 境界') === '第1章-境界', 'Japanese section slug');
check(fragmentFromLink('file.md#chapter%20one') === 'chapter one', 'Decoded section fragment');
check(fragmentFromLink('#bad%escape') === 'bad%escape', 'Invalid URL escape must not crash');
const header = (text, policy = headerPolicy) => sourceHeaderPresentation(text, policy);
check(Boolean(headerPolicy), 'Catalog must project the manifest header dictionary');
check(JSON.stringify(headerPolicy) === JSON.stringify(read('tools/docs_index.json').header_policy), 'Index and catalog header policy must agree');
check(Object.keys(headerPolicy).sort().join(',') === 'legacy_header_fields,reader_note_fields', 'Only presentation dictionary crosses public boundary');
check(header('Status: Draft\nScope: conceptual model\nLanguage: en')?.length === 0, 'Known metadata must be masked');
check(header('Status: Literary essay\nLayer: 07_Creative_Offshoots / Literary_Essays\nScope: holiday reading\nLanguage: Japanese authoritative; English commensuration pending\nClaim strength: S1-S2/E1/U0/P1/V0\nAuthority: Creative offshoot; not a concept-definition owner\nPublic handling: not a scientific proof')?.length === 0, 'Full public metadata header must be recognized');
check(header('Layer: 05\nStatus: Draft\nRevision: R2\nDependency role: upstream\nSource boundary: local\nRevision rule: keep history')?.length === 0, 'Extended legacy header must be masked');
check(header('状態: 草稿\n**層**：05\n**言語:** 日本語')?.length === 0, 'Japanese and bold metadata names must be recognized');
check(header('Status: Draft\nScope: local\n\n**Reading note:** Not an empirical claim.\n\n**Reference text:** [Record](record.md)')?.join('\n') === '**Reading note:** Not an empirical claim.\n\n**Reference text:** [Record](record.md)', 'Mixed block must retain authored notes and links');
check(header('Status: Draft\nScope: local\nThis is not an empirical claim.') === null, 'Unstructured caveats must not be masked as metadata');
check(header('Status: Draft\nScope: local\nUnregistered field: keep everything') === null, 'Unknown field must fail open');
check(header('A quotation\nwith two lines') === null, 'Ordinary quotation must not be masked');
check(header('Status: Draft') === null && header('Status: one\nStatus: two') === null, 'One field is not a header');
check(sourceHeaderPresentation('Status: Draft\nScope: local', undefined) === null, 'Missing policy must fail open');
check(header('Status: Draft\nScope: local', {...headerPolicy, reader_note_fields:['scope']}) === null, 'Overlapping fields must fail open');
const extendedPolicy = {...headerPolicy, legacy_header_fields:[...headerPolicy.legacy_header_fields, 'Synthetic display field']};
check(header('Status: Draft\nSynthetic display field: local') === null, 'Unregistered field must not be guessed');
check(header('Status: Draft\nSynthetic display field: local', extendedPolicy)?.length === 0, 'Policy extension must work without code change');

// Real-source regression: read the initial quote from each existing fixture.
function initialQuote(pathname) {
  const lines = fs.readFileSync(path.join(root, pathname), 'utf8').split(/\r?\n/);
  const start = lines.findIndex((line) => /^\s*>/.test(line));
  check(start >= 0 && start < 20, `Initial quote fixture missing: ${pathname}`);
  const quote = [];
  for (let i = start; i < lines.length && /^\s*>/.test(lines[i]); i++) quote.push(lines[i].replace(/^\s*>\s?/, ''));
  return quote.join('\n');
}
for (const pathname of [
  '05_Research_Notes/Metaphysical_Approach/現代科学の因果関係を拡張する.ja.md',
  '05_Research_Notes/Metaphysical_Approach/Extending_Causality_in_Modern_Science.en.md',
  '05_Research_Notes/Metaphysical_Approach/光の読み方とそれに伴うアポリアの再配置.ja.md',
  '05_Research_Notes/Metaphysical_Approach/Engineering Research on Correctness/α監査_構造仕様と計算機LLM分担設計.ja.md',
]) check(header(initialQuote(pathname))?.length === 0, `Legacy header not fully masked: ${pathname}`);
const mixedFixture = '01_Sat_Truth/Transcendent_Source/Applied_Metaphysics_System_Generative_Record.en.md';
const retainedFixture = header(initialQuote(mixedFixture));
check(Boolean(retainedFixture?.some(line => line.includes('**Reading note:**'))) && !retainedFixture.some(line => line.startsWith('Status:')), 'Real commensuration must keep the reading note, not its administrative header');
const headerlessFixture = '05_Research_Notes/Social_Boundary_Notes/通信から構造変更へ――EU制度設計との比較通約とロック解体費用.md';
check(header(initialQuote(headerlessFixture)) === null, 'Headerless EU reader context must not be treated as legacy metadata');


const inlineMath = splitInlineMath('At $t$, compare $\\Omega_t$ with prose.');
check(inlineMath.filter((part) => part.kind === 'math').length === 2, 'Inline $...$ math must be detected');
check(inlineMath.filter((part) => part.kind === 'math')[1].value === '\\Omega_t', 'Inline TeX source must be preserved exactly');
check(splitInlineMath('Price $100-$200 stays prose.').every((part) => part.kind === 'text'), 'Currency-like text must not be misread as math');
check(splitInlineMath('Escaped \\$ stays prose.').every((part) => part.kind === 'text'), 'Escaped dollar must not open math');
check(splitInlineMath('Use \\(x^2 + y^2\\) here.').some((part) => part.kind === 'math' && part.value === 'x^2 + y^2'), '\\(...\\) inline math must be detected');
const displayFixture = ['$$', '\\Omega_t \\neq \\text{World}', '$$'];
const displayBlock = displayMathBlockAt(displayFixture, 0);
check(Boolean(displayBlock), 'Display $$...$$ block must be detected');
check(displayBlock?.tex === '\\Omega_t \\neq \\text{World}', 'Display TeX source must be preserved');
check(displayBlock?.nextIndex === 3, 'Display block must consume the closing delimiter');
check(isDisplayMathStart('$$') && isDisplayMathStart('$$ x = y $$') && isDisplayMathStart('\\['), 'Display math starts must be recognized');

// Footnote extraction is local and conservative: no implicit repair or source edits.
const notes = extractFootnotes([
  'Second first[^b], then [^a], then [^b].',
  '[^a]: A',
  '',
  '    second paragraph [Link](other.md)',
  '    $$',
  '    x^2',
  '    $$',
  '[^b]: B',
  '~~~markdown',
  '[^code]: not a footnote',
  '~~~',
  '````markdown',
  '```',
  '[^nested-code]: not a footnote',
  '````',
  '$$',
  '[^math]: literal formula',
  '$$',
  '> [^quote]: literal quote',
  '[^dup]: first',
  '[^dup]: second',
  '[^empty]:',
].join('\r\n'));
check([...notes.definitions.keys()].join(',') === 'a,b', 'Only valid unique top-level definitions are collected');
check(notes.definitions.get('a') === 'A\n\nsecond paragraph [Link](other.md)\n$$\nx^2\n$$', 'Multiline note preserves block math and links');
check(notes.body.includes('Second first[^b], then [^a], then [^b].') && !notes.body.includes('[^a]: A'), 'Extraction must retain references and remove collected definitions from prose');
for (const literal of ['[^code]: not a footnote', '[^nested-code]: not a footnote', '[^math]: literal formula', '> [^quote]: literal quote', '[^dup]: first', '[^dup]: second', '[^empty]:']) {
  check(notes.body.includes(literal), `Literal or ambiguous source lost: ${literal}`);
}
check(extractFootnotes('[^日本語]: 日本語\n\t続き').definitions.get('日本語') === '日本語\n続き', 'Unicode labels and tab continuations');
check(extractFootnotes('    [^indented]: indented example').definitions.size === 0, 'Indented code cannot supply a top-level footnote definition');
check(extractFootnotes('ordinary text').body === 'ordinary text', 'Footnote-free text remains unchanged');
check(markdownFenceAt('~~~md')?.marker === '~~~' && !isMarkdownFenceClose('```', markdownFenceAt('~~~md')), 'Fence delimiter types must not be mixed');
check(splitInlineMath('`$x$ [^a]` then $y$').filter(part => part.kind === 'math').map(part => part.value).join(',') === 'y', 'Inline code protects literal math and footnote examples');
check(splitInlineMath('`` literal ` and $x$ [^a] `` then $y$').filter(part => part.kind === 'math').map(part => part.value).join(',') === 'y', 'Multi-backtick literal examples are protected');
for (const pathname of [
  '01_Sat_Truth/分析と生成のあいだ_存在境界と体系の展開.ja.md',
  '01_Sat_Truth/Between_Analysis_and_Generation.en.md',
  '01_Sat_Truth/Transcendental_Analysis/命題体系のαβ監査_計算と読み方.ja.md',
  '01_Sat_Truth/Transcendental_Analysis/Proposition_System_Alpha_Beta_Audit_Computation_and_Reading.en.md',
]) {
  const source = fs.readFileSync(path.join(root, pathname), 'utf8');
  const extracted = extractFootnotes(source);
  // Current authored fixtures use unique top-level definitions. Derive their
  // inventory rather than freezing a release-specific count in the gate.
  const expected = [...source.matchAll(/^ {0,3}\[\^([^\]\s]+)\]:/gm)].map(match => match[1]);
  check(expected.length > 0 && extracted.definitions.size === new Set(expected).size && expected.every(label => extracted.definitions.has(label)), `Real footnote definitions missing or ambiguous: ${pathname}`);
  const labels = [...extracted.body.matchAll(/\[\^([^\]\s]+)\](?!:)/g)].map(match => match[1]);
  check(labels.some(label => extracted.definitions.has(label)), `Real source fixture has no resolvable body reference: ${pathname}`);
}

const app = fs.readFileSync(path.join(root,'navigator/src/app.ts'),'utf8');
check(app.includes('if (!page.isConnected) return;'), 'Detached-reader race protection is required');
check(app.includes('removePublicSourceHeader(article, path)'), 'Public source metadata must be removed from the reading surface');
check(app.includes('selectionSearchTools(article)'), 'Selection-to-search assistance is required');
check(app.includes('function renderReadingEditor()'), 'Developer reading editor is required');
check(app.includes('import("../vendor/katex/katex.mjs")'), 'Reader must load vendored KaTeX locally');
check(app.includes('katex.render(tex, node'), 'Reader must render parsed TeX with KaTeX');
check(app.includes('trust: false'), 'Reader KaTeX trust boundary must remain false');
check(app.includes('output: "htmlAndMathml"'), 'Reader must preserve HTML + MathML accessibility output');
check(app.includes('node.dataset.mathStatus = "fallback"'), 'Reader must preserve raw-TeX fallback state');
check(app.includes('for (const doc of allDocuments())'), 'Developer editor must enumerate all public-catalog documents');
check(!fs.readFileSync(path.join(root,'navigator/src/reader-core.ts'),'utf8').includes('fetch('), 'Reader presentation must not add a network/analytics service');
console.log(`NAVIGATOR READING CHECK PASS: ${docs.length} documents in JA and EN; ${readingChannels(content).length} editorial channels; ${assertions} assertions`);
