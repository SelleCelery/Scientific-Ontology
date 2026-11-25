# Euclid's Elements, Book I, 48 Propositions — First Limited Test of Language, Reference, Proposition Support, Spine, and Resource Reuse

> Status: Research Note
> Language: English commensurated rendering
> Japanese authoritative source: [Euclid_BookI_48_ReferenceSpine_Study.ja.md](./Euclid_BookI_48_ReferenceSpine_Study.ja.md)
> Role: Historical support; limited research report, not formal verification of the proofs.

## Abstract

Using the 48 propositions of Book I of Euclid's *Elements*, this study investigates what can be computed and what remains undetermined when reading prose from lexical occurrence through reference to previous propositions to argumentation supporting a conclusion. It graphed 99 explicit references displayed in the Heath translation and 16 unnumbered candidate uses separately. Cut candidates can be calculated under the assumption that the specified reference relations are mandatory, but this differs from discovering mathematically indispensable Spine. In particular, the existence of a point of intersection of circles in Proposition I.1 and permission to superpose figures in I.4 do not appear in a mere list of reference numbers.

In expanding the references of the 48 propositions, the model retaining no results required 4,295 node visits, while the model using a shared cache from the outset required 147 visits or lookups. This is a computational reuse effect, not a measurement of actual proof costs or the β resource ceiling. For α, it is necessary to review whether alternative routes are actually legitimate and relative to what they are indispensable. For β, even a route that has ceased to be indispensable may be worth retaining for rechecking, alternatives, or preservation of history. **This is a research report on visualization of reference relations and limited computation, not complete formal verification of the 48 proofs or proof of the establishment of SO's α and β theories.**

**Materials:** [View the reference graph of the 48 propositions in a browser (after GitHub Pages publication)](https://sellecelery.github.io/Scientific-Ontology/navigator/euclid-book1-48-reference.html). The viewer HTML is self-contained; verification of the delivery URL and operation after publication is for the Human side.

## Connection to the Methodology

The principle used here — not conflating grammar, dictionaries, and lexical references with logical support between sentences and propositions — is summarized in [From Language to Spine — Principles Connecting Grammar, Dictionaries, Reference Graphs, and Proposition Support](../../Language_Meaning_and_Communication_Phase_Studies/Language_to_Spine_Grammar_Dictionary_Proposition_Study.ja.md). To recheck sources from the formation process, consult the [reading ZIP containing the integrated manuscript and the original five formative materials](https://sellecelery.github.io/Scientific-Ontology/navigator/reading-bundles/SO_Grammar_Dictionary_Proposition_Spine_Reading_Bundle.zip).

The Euclid test below is a trial application of that methodology to an external proof sequence; it does not mean that the methodology itself has been adopted as canonical or that mathematical Spine has been fully recognized.

## Position and Extent Reached

This is a test applying SO's method of connecting grammar, dictionaries, lexical reference, sentences/propositions, support structures, Spine, and resources to a structured system of argumentation outside SO. Its target is **all 48 propositions of Book I of Euclid's Elements**, using the English edition edited and translated by Thomas L. Heath (1908), in the public HTML by David R. Wilkins at Trinity College Dublin.

- **Completed:** Japanese summaries and construction/theorem classifications for all 48 propositions; Web sources for each; a ledger of numbered references to preceding propositions in the selected English translation; separation of unnumbered candidate uses; reference graph; conditional cut calculations by target; reuse calculations for reference expansion; static HTML reading materials; tests.
- **Limited prototype:** surface lexical matching of 28 headwords and extraction of surface grammatical clues from the Japanese summaries. This is **not full syntactic parsing of Euclid's Greek original or the English translation**. Retention of the full proof texts and segmentation into individual proof steps were not performed in this work.
- **Unfinished:** independent annotation and verification of each of the 48 proofs; complete fine-grained dependencies on definitions, postulates, and common notions; exhaustive implicit premises; search for alternative proofs of the same conclusions; semantic adoption or rejection of Spine; actual measurement of β resources including formation, recognition, and rechecking.
- **Authority:** First draft of external-source research. Not a new axiom or definition of the Japanese SO canonical text. A manuscript intended for inclusion in the Repository as public research material. Reflection in the Human Repository and confirmation of GitHub Pages publication are recorded as separate implementation facts.

“Euclid” here refers to the particular sequence of proofs recorded in Book I of the *Elements*, not axiomatic systems formalizing modern Euclidean space in general. Do not identify these without qualification.

## 1. What Was and Was Not Constructed from the Source

| Layer | Unit handled here | Artifact | Current constraint |
|---|---|---|---|
| Prose and grammar | Japanese summaries of individual propositions (AI-edited) | `euclid_book1_48_statement_surface_overlay.json` | Actual grammatical scope in the translation or Greek original was not analyzed. Proof relations are not derived from particles or syntax. |
| Dictionary and lexical reference | Occurrences of 28 headword forms in Japanese summaries | Same as above | Substring matches. Sense disambiguation and review of geometric definitions were not performed. |
| Sentence and proposition | Propositions I.1–I.48 and source URLs | `euclid_book1_48_casebook.json`, TSV | Proposition texts and internal proof steps are distinct. Extraction of proposition units is not claimed to represent all proof internals. |
| Reference graph | Explicit references and unnumbered candidate uses | `euclid_book1_reference_layers.graphml` | Reference is not identical to inferential necessity. |
| Limited Spine | Ancestor and removal tests in a model treating all references as necessary AND premises | `euclid_book1_alpha_beta_reference_results.json` | Computation is conditional on the model; indispensability and legitimacy of original proofs are not certified. |
| β resource proxy | Node visits in repeated expansion of references of 48 propositions | Same as above | Symbolic operation counts, not semantic-judgment or LLM costs or changes in actual resource ceilings. |

Forms such as “triangle,” “angle,” and “parallel” in the summaries and preceding propositions supporting a proposition differ both in origin and relation type. Proof support is not generated from occurrences of lexical forms. This is the first constraint when applying the formative principles of the SO side to external documents.

## 2. Reference Ledger of the 48 Propositions

In the selected English translation, preceding proposition numbers (`I. n`) displayed alongside the proofs were extracted for each proposition. The results were as follows.

| Indicator | Count |
|---|---:|
| All target propositions | 48 |
| Construction propositions | 14 |
| Theorem propositions | 34 |
| **Explicit numbered inter-proposition references** | **99 edges** |
| **Locations possibly using preceding propositions without numbers** | **16 edges, research candidates** |
| Propositions with zero explicit numbered references | I.1, I.4, I.6, I.22 |

These numbers depend on the display of the chosen translation. Since proofs can contain implicit dependencies, zero explicit references does not mean absence of premises. In I.6, which contains no reference number to a preceding proposition, operations involving cutting off a length and congruence are visible. The construction of I.22 takes conditions such as intersection of two circles for granted.

The highest direct citation counts for explicit references are I.4 (10), I.29, I.31, and I.34 (8 each), I.13 (6), and I.3, I.8, and I.16 (5 each). These are **citation counts as displayed in this translation**, not a theoretical ranking of Spine.

Representative examples:

| Proposition | Explicit preceding propositions | Unnumbered-use candidates and cautions |
|---|---|---|
| I.1 (construction of an equilateral triangle) | None | Additional existence condition that two circles have a point of intersection |
| I.4 (SAS congruence) | None | Conditions for permitting the operation of superposition |
| I.5 (isosceles triangle) | I.3, I.4 | A fragment of another proof is mixed into the retrieved display of the Heath HTML. The contaminating part was not recorded. |
| I.22 (construction from three sides) | None | Cutting-off operation resembling I.3; existence of an intersection of two circles |
| I.47 (Pythagorean theorem) | I.46, I.14, I.4, I.41 | Unnumbered candidate for a parallel-line construction corresponding to I.31 |
| I.48 (converse of the Pythagorean theorem) | I.47, I.8 | Candidates for perpendicular construction corresponding to I.11 and equal-segment construction corresponding to I.3 |

The full table of 48 propositions and their source URLs is included in `results/euclid_book1_48_reference_inventory.tsv`. Here the establishment of an inference is not judged solely from the presence or absence of references.

### Points for Confirmation Found on the Source Side

In the retrieved HTML display of I.5 in Heath 1908, text concerning ASA/AAS congruence that should belong to I.26 appeared after the opening isosceles-triangle proof. Importing the numbered I.16 reference as a reference of I.5 would create **an invalid route in which Proposition 5 depends on the later Proposition 16**. After collation with another text of I.5, the contaminating I.16 reference was not recorded as an I.5 reference. Whether this observation reflects a data defect specific to the public site or contamination during retrieval/display remains undetermined.

Contamination of the input to source processing itself is an audit target distinct from failure of the Spine extractor.

## 3. α: Necessity of References and Necessity of Support Routes

For a reference graph directed toward a single proposition `t`, this first calculation model provisionally assumes that all preceding references written for t are necessary AND conditions. No alternative proof routes were supplied. Under this condition, the test checks whether a route to the target proposition remains after removal of an ancestor reference node.

- **I.47:** 24 preceding propositions reached by tracing only explicit references; 25 including unnumbered candidate uses.
- **I.48:** 25 preceding propositions reached by tracing only explicit references; 26 including unnumbered candidate uses.
- Because each reference is a necessary AND condition in this model, every listed ancestor becomes a cut candidate. This follows from the construction of the model, not from independent determination of actual mathematical necessity.

Cut candidates in this limited model must not be identified with SO's Spine in general. To validate actual Spine, the proof steps of each proposition must be separated and conditions, necessity, sufficiency, alternative support, and permissible inference rules reviewed.

### 3.1 I.1: Even Zero References Do Not Close Support

I.1 draws circles centered at the two endpoints of segment AB and constructs an equilateral triangle using their intersection as C. Yet deriving the existence of an intersection C of the circles from the listed postulates requires another existence condition. Even with zero premise propositions in the reference graph, the actual constructive argument may have an unfilled establishment route.

- Partial model **not supplying** existence of an intersection: no support route establishing the target opens. The judgment is unclosed and undetermined, not “construction impossible.”
- Partial model **adding** existence of an intersection externally: closure occurs under the specified support rules. This is not computation from Euclid's own explicit postulates unchanged.

Examples of model computation are in `results/euclid_book1_step_support_probes.json`; they do not fully formalize the original proofs.

### 3.2 I.4: Permission of Operations Is at Issue, Not Only Supporting Propositions

SAS congruence uses superposition of figures. Referencing the common notion that figures coinciding with one another are equal is distinct from permission to move one onto the other. In this partial model the support route does not close if the provisional premise permitting superposition is removed. This tests the location of a possible omission; it does not mean the congruence theorem cannot be proved in modern axioms of geometry.

### 3.3 I.48: An Alternative Route Changes Spine Candidates, but the Route's Legitimacy Remains at Issue

If only the explicit references of I.48 are adopted as one set of AND conditions, both members of `{I.47, I.8}` become cut candidates in that model. On the other hand, artificially adding a second route bypassing I.47 **solely for counterexample testing** removes I.47 from the intersection of both routes. This work has not shown that the second route actually exists as a geometric proof.

This is a sensitivity test detecting that misconnections can make a Spine candidate disappear for the same target. **Separate computability from semantic adoption or rejection of support rules.**

## 4. β: Reference-Expansion Cost Resembling Proof Reuse

Examining the 48 propositions in order from I.1 to I.48, count the **calls** required to recursively expand the preceding references of each proposition, comparing repeated expansion with caching the results of already expanded propositions.

| Model | No result retention: recursive visits over all 48 propositions | Result retention: initial visits/lookups | Propositions cached |
|---|---:|---:|---:|
| Explicit references only | 4,295 | 147 | 48 |
| With unnumbered-use candidates added | 7,420 | 163 | 48 |

The first pass in the explicit-reference model totals 147 because it performs 48 direct queries for all the propositions and explores each of the 99 preceding references once. After retaining results in the cache, re-querying the same 48 propositions requires 48 additional lookups. With the candidate uses included, the initial total is 48+99+16=163.

**This is not a measurement of computational resources needed to prove the theorems of the Elements.** It excludes the cost of reading proposition texts, interpreting the source, approving support relations, testing, actual memory retention and retrieval, actual CPU time, and LLM token costs. It merely compares structural calculations that repeatedly expand references or reuse earlier expansion results.

### Limited Model with a Fixed Budget

In a simplified proxy-cost model treating visits and lookups as the same one unit and setting memory-maintenance and inconsistency-checking costs to zero, the cost of one pass through the 48 propositions is:

- Without result retention: **4,295 units** per pass (explicit references only).
- With result retention: **147 units** for the first pass and **48 units** per subsequent pass.

It is possible to compare the number of passes under a fixed budget B. However, equivalence of the cost units itself is not guaranteed by measurement. This comparison therefore does not show generation or increase/decrease of the resource ceiling B in β, but a proxy measure of exploration volume in a model reusing structure.

Moreover, conditions change when modifications increase rechecking costs under memoization, interpretations of propositions are invalidated, or alternative proofs are added. The scope β should address is broader than reuse of node references alone.

## 5. What the 48-Proposition Test Revealed and What Remains Undetermined

1. **The reference graph can be constructed.** It is reproducible as typed data of 48 propositions, 99 explicit references, and 16 supplementary candidates.
2. **It is unconfirmed that the reference graph is a complete support graph.** Existence premises in I.1, operational premises in I.4, unnumbered uses in I.6 and I.22, and contamination in source acquisition are problems distinct from counting references.
3. **An entrance into testing target dependence of Spine was created.** AND cuts of ancestors in the present model are consequences of assumptions; recognition of Spine in the mathematical sense was not performed. Independent review of support rules including alternative proofs is necessary.
4. **A cost difference from reuse was observed computationally.** Changes in the resource ceiling itself, actual LLM inference costs, and actual formation and correction costs were not measured. Connecting α results to actual β requires cost measurement including support checking.
5. **Generalization to external systems is a promising experimental design, but establishment of the theory in general remains undetermined.** Although the same distinctions among relation types and error detection can be useful in a non-SO system, this one case does not prove the generality of SO concepts.

## 6. How to Proceed with the Next Test

**Retain all 48 propositions as test targets** while staging deeper reading of the proofs. First focus on I.1 (intersection existence), I.4 (superposition), I.22 (construction from three sides), I.47 (composition of area and congruence), and I.48 (reuse of a preceding theorem), separating the English proofs into argumentation steps. Record provenance, syntax, argumentative relation type, AND/OR, the distinction between citation and inference, and implicit premises. Then collate two or more independent proposition annotations, reviewing only the places where differences arise.

Make the other proofs of the 48 propositions incrementally expandable into the same format. For the present work, however, fix the state in which all propositions have source links and reference edges, without treating this as semantic review of all proofs.

Subsequently compare separately cut tests using approved support structures, cache tests merely repeating references, and cost measurement including semantic review and proof rechecking. This is the next experimental entrance from α to β.

## 6.1 New Research Questions — Alternative Routes and Redundancy Worth Retaining

The artificial alternative route to I.48 in this test only showed that the Spine candidate is sensitive to the supplied support rules. **Being able to write an alternative route, its validity as an inference, absence of hidden dependence on the old route, and its admissibility within the system** must be reviewed separately. Adding an invalid alternative route to OR conditions without review can make a genuinely necessary structure disappear from Spine. Therefore do not perform the α removal test before deciding whether to admit the alternative route. First check establishment, scope, and permissible rules of that support route.

Moreover, when multiple approved routes exist to a target proposition and it can be established without one of them, **the fact that a route is not currently indispensable** is not synonymous with **the absence of any need to retain it in the future**. It may be useful for different purposes, including subsequent proofs and rechecking objections, alternatives when rules change, explainability, recovery from failure, and preservation of formative history. Investigate these as β objects including retention costs, update costs, and mutual contradiction checking. Conversely, retaining erroneous structures, rule conflicts, and growing maintenance burdens are negative effects of redundancy.

As an **application candidate to another domain (untested)**, consider the relation between written law and customary law. Article 3 of Japan's Act on General Rules for Application of Laws and Article 92 of the Civil Code concretely show that legal treatment of custom changes with conditions. Custom must not be treated as a simple spare part of written law; its status as a source of law, priority relations, party intent, scope, and public order must be judged first. Legal conclusions on individual cases cannot be derived from this note. This is a proposal for a later comparative experiment, not a claim that Euclid's mathematical tests have been transferred to legal institutions.

- [Act on General Rules for Application of Laws, Article 3 (e-Gov)](https://laws.e-gov.go.jp/law/418AC0000000078)
- [Civil Code, Article 92 (e-Gov)](https://laws.e-gov.go.jp/law/129AC0000000089)

## 7. Sources, Recalculation Materials, and Confirmation Status

- Primary source: T. L. Heath, *Euclid's Elements*, Book I (1908), public edition by Trinity College Dublin / D. R. Wilkins. Index: <https://www.maths.tcd.ie/~dwilkins/Euclid/Elements_Heath1908/BookI/>. Individual URLs of propositions 1–48 are in the casebook and TSV.
- Collation material: David E. Joyce's Book I and commentary on I.1 (including intersection existence) <https://www.euclids-elements.org/elements/books/bookI/>, <https://www.euclids-elements.org/elements/books/bookI/propositions/propI1/>.
- Collation material: Euclid Lab reconstruction and dependencies of I.1–I.8 <https://euclidlab.net/propositions.html>.
- Supplied data: `euclid_book1_48_casebook.json`, `results/euclid_book1_48_reference_inventory.tsv`, `results/euclid_book1_reference_layers.graphml`.
- Research outputs: `results/euclid_book1_alpha_beta_reference_results.json`, `results/euclid_book1_step_support_probes.json`, `results/euclid_book1_48_statement_surface_overlay.json`, `results/euclid_book1_48_reference_viewer.html`.
- Recalculation: `python run_euclid_experiment.py`.
- Automated tests: `python -m unittest -v test_euclid_experiment.py`, **12 PASS (confirmed on AI side)**. Tests check data consistency and computational reproducibility only, not validity of proofs.
- **Browser rendering check unconfirmed:** On the AI side Chromium connections to both local files and localhost were blocked by administrator policy. HTML syntax and embedded data can be checked separately, but display and operation on the Human side remain unconfirmed.

**Public position:** This text is a research note, not a derived mathematical Spine or new definition of the SO canonical text. Repository reflection and GitHub Pages publication are implementation facts to be confirmed separately through Git history and the delivery URL.
