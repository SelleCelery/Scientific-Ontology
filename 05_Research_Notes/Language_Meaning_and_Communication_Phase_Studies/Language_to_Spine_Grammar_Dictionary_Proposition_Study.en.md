# From Language to Spine — Principles Connecting Grammar, Dictionaries, Reference Graphs, and Proposition Support

> Status: Research Note
> Language: English commensurated rendering
> Japanese authoritative source: [Language_to_Spine_Grammar_Dictionary_Proposition_Study.ja.md](./Language_to_Spine_Grammar_Dictionary_Proposition_Study.ja.md)
> Role: Historical support for the formation of the research method; not a new canonical definition.

## Abstract

Research proceeding from language to Spine in the SO Repository is divided here into distinct tasks: grammar, dictionaries, lexical reference, sentences and propositions, and support relations. Grammar provides clues for reading the operation of conditions and negation; dictionaries provide references for word senses; lexical graphs trace mentions and locations of surface forms. None of these alone guarantees logical support for a proposition. Only after extracting proposition candidates from source locations of sentences or groups of sentences and separately reviewing the validity of premise sets and support rules can Spine candidates for a specified target be calculated.

It is confirmed that a 1,500-entry dictionary and a lexical reference graph were formed and that a limited test reached 30 propositions and seven candidate support models derived from sentences. Semantic review of grammar and word senses across the corpus, automatic approval of support relations extracted from source text, completion of α and β theory, and measurement of actual resource costs remain unfinished. This is a **research canonical candidate connecting methods**, not a document settling new SO definitions or axioms.

**Reading materials:** [Complete package of the five formative materials and the integrated manuscript (ZIP)](https://sellecelery.github.io/Scientific-Ontology/navigator/reading-bundles/SO_Grammar_Dictionary_Proposition_Spine_Reading_Bundle.zip). The package preserves the draft status of the materials and their different times of formation.

**External validation:** [Euclid's Elements, Book I, 48 Propositions — A Test of Reference, Spine, and Resource Reuse](../Metaphysical_Approach/Engineering%20Research%20on%20Correctness/Euclid_BookI_48_ReferenceSpine_Study.ja.md) / [Interactive graph of the 48 propositions](https://sellecelery.github.io/Scientific-Ontology/navigator/euclid-book1-48-reference.html). This investigates the principle of not automatically elevating lexical relations to proposition support, using a mathematical proof document.

> State recorded by the source: Public research note; Human adoption as canonical remains undecided. The Japanese text is primary, and the draft texts of the five materials are not incorporated without qualification as canonical definitions.

## 1. What This Document Addresses

When transferring Scientific Ontology prose into a computable structure, what is retained, and what has not yet been judged? This note describes that connection. It addresses the method from referencing grammatical operations and word senses in source forms, through distinguishing sentences, propositions, and support relations, to testing Spine candidates.

The purpose of this connection is not to reconstruct Scientific Ontology automatically from vocabulary. **Vocabulary is a resource for reading sentences. Spine becomes a candidate only after examining which support structure establishes a specified target proposition.** Word frequency or centrality in a reference graph must not be substituted for Spine necessity.

Nor does the policy of obtaining Spine from sentences mean treating every sentence as one indivisible logical proposition. A sentence is an entrance into reading the source text; the conditions, negations, qualifications, quotations, and multiple assertions in one sentence are divided into several proposition candidates where needed. Conversely, support relations extending across multiple sentences must not be lost merely because of sentence boundaries.

These are described as **methodological principles** for reading and audit. They do not declare that α audit is complete, that β audit is effective, or that the entire Repository has been propositionized. The test results below are a record of checking the method, not proof of these principles or additional axioms of the theoretical canonical text.

## 2. Distinct Units — Characters, Words, Grammatical Operations, Sentences, Propositions, and Support Structures

When handling source text, do not conflate at least the following units.

| Unit | Object | What is retained here | What it does not determine |
|---|---|---|---|
| Form / surface match | Character strings, candidate particles, heading forms | Occurrence location, original surface form | Actual part of speech, word sense, proposition |
| Grammatical operation | Topic, condition, negation, quotation, qualification, connection, etc. | Candidate operations and their scope, undecided readings | Truth of premises, validity of inference |
| Word sense / usage | General terms, SO terms, external technical terms | Headword, contextual sense candidates, provenance and status | Whether the author necessarily adopted that sense |
| Sentence / utterance location | Source sentence or group of sentences | Original text, version, document, line or span, quotation relations | Whether one sentence constitutes one proposition |
| Proposition candidate | Assertion with conditions, negation, and scope | Assertion, attribution, interpretation, return path to the sentence | Whether the support rule is valid |
| Support-structure candidate | Premise set, rule, target proposition | AND conditions, alternative routes, adoption status, grounds | Actual establishment of the target or necessity in logic generally |
| Spine candidate | Indispensability for a specified target in a specified support model | Model, target, removal test, status of result | General importance of that word or proposition |

This table is not a stage theory in which meaning is automatically generated in one direction from words to propositions. Grammar and dictionaries are auxiliary information that contact the same source text in different ways; they have no authority to fill in relations that cannot be read there.

## 3. Grammar — Distinguish Candidate Relations Without Inventing Logical Relations

Grammar first handles both **what a text asserts** and **what it does not yet assert**.

“If ... then” and “in the case that” present conditions without establishing their antecedents as facts of the world. “Not necessarily” may reject a uniform consequence but does not necessarily deny the event expressed in the antecedent. “Define as,” “treat as,” and “can be read as” may have distinct statuses: a definition declaration, operational treatment, and possibility of interpretation.

“Therefore” and “hence” provide clues to argumentation. Yet the appearance of a connective cannot automatically approve a `support` relation. Conversely, support relations may exist even without visible connectives. “By” or “through” must be read with distinctions among cause, means, and mediation, while tense and order do not uniformly determine clock time, descriptive order, or generative dependence.

What the grammar side hands to later processes is the **candidate** scope of condition clauses and negation, quotation and attribution, quantities and application scope, and expressions of relations. Semantic recognition, division into propositions, and adoption of inference rules belong to the next process.

The first Japanese grammar book inventoried 238 Markdown files, took 236 documents as inspection targets, and collated 170 surface forms across the corpus. Syntactic parsing that distinguishes string matches from actual grammatical functions was not completed. “Collated across the corpus” therefore does not mean “semantically analyzed across the corpus.” This reservation is retained when evaluating subsequent proposition-extraction accuracy.

## 4. Dictionaries — Distinguish Reference to Word Senses from Ownership of the Source

A dictionary is a reference basis for word senses when reading sentences. In this research process, the dictionary of 1,500 entries with headwords and definition texts is treated as an **already constructed and usable reference basis**. Spine testing from sentences need not be returned to word extraction until final review of every sense is complete.

Being usable, however, is distinct from all 1,500 definitions having been adopted as official SO definitions. Their texts are AI-edited drafts; the headwords, senses, and correspondence with external technical terms have not received item-by-item Human approval.

Dictionary formation was not a single determination. Independent formation without using the existing glossary as definition-generation input organized 1,365 provisional definitions and tracked all 27,901 candidate surface forms. The next stage organized three classes — general terms, SO terms, and technical terms — with 1,387 provisional definitions. Finally, a reference basis with 1,500 definitions was created. The final dictionary contains 901 general terms, 395 SO terms, and 204 technical terms.

The three classes are not a hierarchy of origin or importance. For technical terms from other fields, it is useful to present their usage when reading SO documents first. Identity with official definitions in other fields and measurement correspondence remain separate matters of collation. General terms may also acquire special senses in SO; usage is not determined by category alone.

Failure to find a headword does not show that a source passage has no meaning. Twelve of 14 specified forms in the test matched headwords; the other two leave room for further exploration of sense. The dictionary is not grounds establishing propositions but a reference that makes differences between candidate readings visible.

## 5. Lexical Reference Graph — A Tool for Finding Related Passages, Not a Support Edge

A lexical reference graph is formed to connect the dictionary to documents. It connects terms to terms and terms to documents, but the two kinds of edges are restricted to the following meanings.

| Connection | What it can record | What it does not record |
|---|---|---|
| `definition_lexically_mentions` | The surface form of another headword appeared in a definition text | Definitional dependence, causation, logical support, entailment |
| `surface_attested_in` | A term's surface form was confirmed at a source reference location | Determination of the sense of that occurrence, adoption of the definition by the author |

At this stage `term_reference_graph.json` contains 1,500 dictionary-term nodes, 115 registered document-reference nodes, and 20 unregistered source-reference nodes, a total of 1,635 nodes. It has 10,416 lexical-mention edges and 4,067 source-surface-attestation edges, a total of 14,483 edges. Unregistered source references must not be changed to the same status as registered documents.

Such a graph is useful for moving to documents using the same word, re-collating word senses, and finding sentences. It does not identify Spine from word concentration or connection counts. A lexical graph is **a map for exploration**; the later logical support graph is **a model for testing conditions of establishment**. Connection types must be preserved even when nodes of the two graphs are joined.

## 6. Connecting Vocabulary and Sentences — Words as Annotations, Propositions as Test Units

The basis for transferring source text to proposition candidates is the source location. Place document version, path, line span, source text, the word-sense candidates referenced there, grammatical scope, and proposition candidates cut out from the sentences so that they can be mutually referenced.

```text
Source text, document version, source location
     ├─ Grammatical clues (condition / negation / quantification / quotation / attribution / time)
     ├─ Dictionary-headword references (general / SO / technical terms)
     │     └─ Lexical graph (mentions in definitions; surface attestations in source text)
     └─ Reading of sentences or groups of sentences
             └─ Proposition candidates [assertion, conditions, scope, attribution, reading status]
                     └─ Candidate support rules [premise set, target, relation type, grounds]
                             └─ Proposition support graph [minimal support sets, removal tests]
                                     └─ Spine candidates [relative to target and support model]
```

The “vocabulary–sentence graph” is a **reference and annotation layer** representing which candidate usages of headwords accompany which source locations and proposition candidates. The “Spine graph” is a **support and removal-test layer** representing under which adopted rules several proposition candidates support a target proposition. The edges of the latter are not automatically derived from those of the former.

When connecting the two layers, preserve at least (1) source location, (2) source text, (3) correspondence between sentences and proposition candidates, (4) negation, conditions, quotation, and scope, (5) sense references and their undecidedness, (6) candidate support rules and adoption status, and (7) routes for rechecking after changes or removals. This specifies information that must not be lost at the connection, not adoption of a final schema.

For example, “A alone is insufficient for B” must not be transformed into either “A is false” or “A supports B.” Grammar and dictionaries help detect erroneous transformations, but final recognition of support is based on the relation between source text and target proposition.

## 7. Proposition Support Graphs and Spine Testing

Spine is not the word itself, the sentence itself, or node centrality. It becomes a candidate through a test of **which support elements, if lost, would eliminate the establishment routes of a specified target proposition under specified premises, support rules, and scope**.

Represent proposition candidates as nodes and a support rule requiring a set of premises as an AND-type support set. Several support rules for the same target can be treated as OR-type alternative routes. However, whether a relation is AND or OR may itself require semantic judgment of the source text. Support rules created by a reader or LLM must not be given the same status as logical rules explicitly stated in the source.

Let M be the adopted model and t the target proposition. Let \(\mathcal{S}_M(t)\) be the family of minimal support sets of source premises that reach t in M. **Only when that family is nonempty** is the following used as one method of calculating a Spine candidate.

\[
\operatorname{Spine}_M(t) = \bigcap_{S \in \mathcal{S}_M(t)} S
\]

Also perform removal tests, examining whether every establishment route to the target is lost when each element is removed, and collate the results. Agreement between minimal support sets and removal tests confirms computational consistency within the adopted model; it does not guarantee semantic legitimacy of the adopted support rules.

Do not conflate the following two states.

- Support routes exist, but no premise is common to all routes, so the Spine candidate is the empty set.
- No support route is found under the current search or model, so calculation of the Spine candidate remains **undetermined**.

Do not close the latter as “Spine does not exist” or “the target proposition cannot be derived.” Adding just one erroneous shortcut support edge may make a Spine candidate disappear. That change need not be an improvement in reading; it may instead express sensitivity to misconnection.

This test is an entrance into α research. The overall specification of how α handles closure, contradiction, surplus, and so forth is not completed merely by calculating one Spine candidate.

## 8. From Changes in Spine Candidates to the Resource Problem — What Is Passed to β Research

Even when a new proposition or support route is added, that proposition does not necessarily become a new Spine. Adding an alternative route may make a previously indispensable element no longer indispensable. First fix the target and model, and compare establishment routes and removal tests before and after the addition.

What is passed to β is not the number of Spines. At minimum, distinguish target, support structures before and after change, added propositions and rules, differences in attainable domains, and resource costs of formation, identification, testing, retention, and rechecking. Whether formation of a new Spine changed the resource ceiling itself, or changed the work reachable under a constant ceiling, must be measured as separate questions.

In the limited test, the recurring cost of the old structure was set to \(C_0(n)=n c_0\) and that of the new structure to \(C_1(n)=\kappa+n c_1\). Here \(\kappa\) is the initial cost of formation and validation, \(c\) the recurring cost, and \(B\) a budget on the same scale. The calculated maximum number of repetitions, with insufficient budget treated as zero repetitions, can for example take the form:

\[
N(B;\kappa,c)=\max\!\left(0,\left\lfloor\frac{B-\kappa}{c}\right\rfloor\right)
\]

This equation is neither a physical conservation law for resources nor a measured formula for actual LLM inference load. It is a comparison model under assumed costs on a common scale. A new structure may save resources, or it may reduce work capacity because of initial and maintenance costs. The result also differs according to whether alternative routes can be selected.

The immediate β research question is therefore not proof of the claim that “a new Spine increases resources.” It is **whether we can compare what the formation and adoption of a new support structure makes possible or causes to be lost under specified resource conditions, including before/after states and measurement conditions**. Cases in which the current resource ceiling itself changes require separate observations of resource provision, recovery, externalization, and formative history.

## 9. What Was Actually Confirmed in the Limited Test

The first test of a computational route from sentences used two v5.2.0-rc008 source documents and another research manuscript, handling 30 propositions and conditional clauses, seven candidate support models, and four cost models. Proposition candidates retained source locations; minimal support sets and removal tests were calculated for each support model. The execution passed eight dedicated tests, and was recalculated on the Human side as well.

For the same source text, Spine candidates differed depending on whether it was read as AND-type or OR-type. In the candidate “synchronization requires collation,” proposition 8.1, common to three alternative support routes, became a Spine candidate. Adding an unvalidated shortcut route made the candidate empty. In another reading of three conditions, AND produced three elements while OR produced an empty set. This shows that **if the reading of the support structure is mistaken, accurate computation alone can still misidentify Spine**.

For targets whose support routes could not be extracted, Spine candidates remained undetermined. Propositionization and support settings are AI-edited candidates; collation with the source alone does not mean Human approval of the support rules.

The β-side cost test fixed budget B for comparison. The numbers of operations possible in the old structure, a favorable new mandatory structure for reuse, a high-cost new mandatory structure, and alternative support retaining the old route were as follows.

| Assumed budget B | Old structure | Favorable new mandatory structure | High-cost new mandatory structure | Alternative support |
|---:|---:|---:|---:|---:|
| 10 | 2 | 1 | 0 | 2 |
| 20 | 4 | 6 | 1 | 5 |
| 30 | 6 | 11 | 3 | 8 |
| 50 | 10 | 21 | 6 | 15 |

This table is a calculation with assumed formation and recurring costs, not observations of an actual resource ceiling. The proposition that a new Spine generally increases the resource ceiling does not follow from these results. On the other hand, the **research entrance** for testing Spine candidates from sentences and examining the relation between resource constraints and reachable domains before and after a change operated within the limited model.

## 10. Boundary Conditions Passed Forward

What should be inherited from this formation process is the distinction that the dictionary is a completed usable reference basis while **vocabulary is not made into Spine**. Grammar prevents loss of scope, the dictionary enables comparison of word senses, and the lexical reference graph provides routes of exploration to the source. Recognition of support relations between propositions follows examination of sentence or sentence-group meaning, scope, necessary premises, and rule status.

In the next practical test, compare independently constructed propositionizations and candidate support rules for the same source and target. In particular, check whether the logical scope of the original is preserved, whether unrecorded premises have been adopted without authority, and whether Spine changes caused by adding routes are semantically admissible. Then measure separately the costs of structure formation, sense collation, inference computation, rechecking support rules, and maintenance after changes.

Without this process, do not elevate lexical-graph connections to semantic support or name increases and decreases in Spine candidates as β results. Conversely, do not treat a reproducible computational route as if it never existed merely because the support rules are unsettled.

## 11. The Five Formative Materials and Their Roles

Rather than pressing the five following texts into one document, this note retains them as distinct stages of formation and recovers only the principles required for connecting them. The descriptions below indicate their responsibilities in this note; they do not adopt every claim contained in their manuscripts.

1. **SO Repository Japanese Grammar Book — Corpus-Wide Collation Draft (First Draft):** corpus-wide string collation, candidate grammatical operations, differences in condition, negation, quotation, quantification, time, and connection. Syntactic parsing and proposition extraction remain unfinished.
2. **SO Repository Japanese Term Dictionary — Independent Formation Draft:** 1,365 provisional definitions from independent reading of source texts and 27,901 candidate forms. Retains the formative history of word and concept candidates.
3. **SO Repository Corpus-Wide Dictionary — Three Classes and Provisional Definition Draft:** distinctions among general terms, SO terms, and technical terms, 1,387 definition drafts, and warnings of proximity to specialized fields. Separates classification from determination of usage.
4. **Scientific Ontology Common Reference Dictionary of 1,500 Terms (Editorial Draft):** 1,500 headwords, definition texts, and reference basis. Transfer to the v6 Navigator and similar tools may be possible, but canonical senses have not been adopted item by item.
5. **Limited Test of Spine Extraction from Sentences and Changes in Exploration Resources by Adding Spine:** a limited test constructing candidate support rules from source sentences/propositions, conditional calculation of Spine, β cost models, and undetermined portions. A research test, not a completed αβ specification.

In addition to the five materials, the implementation data include `term_reference_graph.json` and `results/sentence_support_pilot.graphml`. The former records two kinds of lexical reference edges; the latter records proposition and support-rule edges constructed under test conditions. **The two graphs do not mean the same thing by “connection.”** The connection principle of this note retains both graphs and makes them collatable through source locations and interpretation status.

## 12. What Is Fixed Here and What Is Not

What is fixed here consists of **methodological distinctions**: treating the dictionary as a usable reference basis; starting Spine tests from sentences and propositions; preserving lexical reference and logical support as distinct types; relativizing Spine candidates to target, premises, rules, and scope; retaining an undetermined state when no support route is found; and separately measuring resource ceilings and reachable domains when evaluating the effects of structural additions.

What is not fixed is a claim that grammar across the entire corpus has been parsed, approval of all 1,500 senses, automatic derivation of logical support from the lexical graph, general validity of the 30 propositions and seven models, completion of the Spine extractor, establishment of α and β theory, empirical demonstration of a change in actual resource ceilings, or a decision treating unregistered sources as official documents.

Methodological distinctions can be revised by future counterexamples and new measurements. If a support rule, word sense, sentence unit, or cost condition is revised, trace which candidates and calculated results were affected by that change rather than silently overwriting existing results.
