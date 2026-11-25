# Proposition-System Alpha Beta Audit: Computation and Reading

> Status: Draft
> Language: English commensurated rendering; Japanese text is authoritative.
>
> Japanese authoritative source: [命題体系のα・β監査――計算と読み方](命題体系のαβ監査_計算と読み方.ja.md)

## Chapter 1. Purpose and Object

This audit searches for descriptions within a proposition system that come close to being its Spine.

There are two conditions: the absence of the description must affect downstream propositions, and there must be no proposition that can substitute for its role. A change to the description may not only cause the loss of part of the downstream structure but also allow a different system to arise.

Alpha examines the effects of a cut. Beta computes entropy and exergy to examine the resource-related properties of established propositions. In examining non-substitutability, we take high exergy as a clue and inspect the proposition graph.

This document uses all thirteen books of Euclid's *Elements* to describe what can be examined with the present HTML Navigator. The goal is not to construct the whole of logical space. It is **to find Spine candidates through computation and make visible what those judgments depend on**.

Operating instructions and screenshots belong to a separate practical guide. This document provides the basis for computation and reading.[^basis]

## Chapter 2. Data and Computational Conditions

The input comprises 607 items: 132 definitions, five postulates, five common notions, and 465 propositions. The current HTML permits selection and cutting of the 465 propositions; definitions, postulates, and common notions are displayed as reference content.

Arrows run from the referenced description to the proposition that uses it. Two sets of relations are used in the computations.

| Relation set | Admission scope | Computation |
|---|---|---|
| Recorded proposition references | 1,639 edges between propositions | Propagation of invalidation in alpha; beta exergy |
| Broad admission | 3,810 edges including definitions, postulates, common notions, proof annotations, and concept references that can be treated as equivalent | Beta entropy |

Where more than one interpretation can be adopted for the same issue, broad admission favors recording a wider range of paths rather than underestimating the count by overlooking paths. Duplicate direct paths are removed. Paths that converge after following different routes are counted separately.[^admission]

The proposition graph and premise list in the upper portion include upstream relations from broad admission. The downstream display and invalidation map, on the other hand, use recorded proposition references. **Not all displayed premises are used in deciding the effects of a cut.**[^display]

## Chapter 3. Alpha Audit: Cut and Invalidation

Alpha cuts one proposition and propagates invalidation to the recorded downstream propositions that require it. The present model treats all proposition premises admitted for a proof as necessary. The cut proposition itself is included in the invalidation count.

In the HTML, select an item and set gamma to 0 in the lower portion to observe this cut. Setting gamma to infinity restores the pre-cut state. This gamma operation is a prototype control for switching between cutting and retaining a connection. It does not presuppose an established theory of gamma measurement.

The invalidation map indicates **the extent to which the conditions for the recorded proofs are lost**. It does not indicate the extent to which propositions become false. Whether another proof can be established must be examined by returning to the proposition graph and proof content.

In the current model, all downstream propositions reachable from the cut proposition are invalidated. Thus the alpha invalidation count equals the proposition's recorded exergy X plus one for the proposition itself. This is not agreement between two independent tests; it follows from their common relation set and cut rule.

The extent of invalidation provides a first clue. However, downstream effects and non-substitutability must be checked separately. A model in which an added alternative path recovers invalidated items is distinct from the question of whether that path can actually be traversed.[^alternative]

## Chapter 4. Beta Audit: Paths and Possibilities of Development

### 4.1 Entropy H

H is the number of paths flowing into a proposition from the admitted origins.

An independent origin has value 1. For a description with incoming paths, sum H over the direct input sources. Along an unbranched path the value is inherited; where paths branch and converge again, add them as separate paths even if their origin is the same. Do not add another 1 for the derived proposition itself.

For example, H is 2 for the first postulate P1 when point and straight line are counted as independent origins. An item is treated as an origin according to whether it has incoming relations in the admitted graph, not according to its label as a definition, postulate, common notion, or theorem.

A low H is read as a direction of fewer commitments to admitted paths. H alone, however, does not determine a proposition's importance. Some propositions arise from few origins and support extensive downstream structure; others receive many formative paths and stand at the end of the system.

The *Elements* explicitly specifies the definitions, postulates, and common notions it adopts. We could compute H because those starting points and the admission rules could be fixed. **We did not resolve the aporia of how to select a starting point. Rather, we proceeded with computation in a system whose starting points were given.**

### 4.2 Exergy X and Cut Loss

Recorded X is the number of distinct downstream propositions reachable from the proposition in question. Even when several paths reach the same proposition, count it only once as a destination. H counts routes, whereas X counts destinations.

A proposition's own X is different from the reduction in total X across the system when that proposition is cut. Total X includes the reachability relations from each upstream proposition to its downstream propositions. The total X of all propositions is therefore the number of origin-destination pairs, not the number of propositions.

In the current unextended system, the total H of the 465 propositions is 26,011,867, and total X is 19,220. After a cut, the totals are recomputed over the propositions remaining under alpha.[^cut-h]

Below, "loss" is expressed as the positive difference obtained by subtracting the post-cut value from the pre-cut value. The difference delta in the HTML comparison table uses the reverse subtraction, post-cut minus pre-cut, and therefore displays decreases as negative values.

### 4.3 C1 and C2: Varying External Conditions

Recorded X alone does not allow us to test evaluation of the system in a broader exploration environment. We therefore take all 146 terminals in the original graph as connection ports and introduce two hypothetical extensions. These settings do not estimate the entirety of an unknown logical space or its actual connection structure. They are initial small test conditions for setting up a sufficiently broad logical space for evaluation and comparing how a system exploring it works.

In **C1**, each terminal is assigned x independent hypothetical successors. In **C2**, all terminals connect to a common set of x hypothetical successors. A shared C2 successor remains available if its connection from any terminal survives. Ports are not reassigned to propositions that become terminals as a result of a cut.

x is the number of hypothetical successors, not the number of stages. These successors need not be assigned actual proposition content or H. Treat them as settings for manipulating external connection conditions, not as representations of the geometry or a finite outer boundary of actual logical space.

| x | Total X after C1 extension | Total X after C2 extension |
|---:|---:|---:|
| 0 | 19,220 | 19,220 |
| 1 | 27,718 | 19,685 |
| 10 | 104,200 | 23,870 |
| 25 | 231,670 | 30,845 |

The total number of added nodes is 146x in C1 and x in C2. Both the extent of the exterior and the manner of sharing change at once. This is therefore not a comparison of relative performance under the same node budget.

In this experiment we could calculate how cuts and connections appear in X under the given evaluation environment. **What we wish to know is not the shape of an unknown logical space, but how well the system works as an engine for exploring that space.** C1 and C2 are elementary experiments in constructing such evaluation conditions.

There is no need to enumerate the entire exterior. A subsequent experiment can provide a sufficiently large logical space for evaluation and compare reach achieved, computation time, memory, and the number of re-derivations under the same test conditions. The current C1 and C2 measurements, however, chiefly concern structural X and cut loss, not the runtime performance of the explorer itself. H and X are counts defined for this research, not thermodynamic quantities.

### 4.4 A Candidate Indicator for Selecting Propositions to Retain

H counts admitted paths into a proposition; X counts distinct downstream propositions reachable from it. We can therefore try $X/H$ as a ratio for finding candidate propositions that reach a wide range of developments from few formative paths. This is an idea for allocating exploration resources: whether to retain and reuse foundational propositions and theorems or to re-derive them each time.

H, however, is neither actual derivation cost nor storage cost, and X is neither frequency of use nor actual usefulness. H and X also use different admitted relation sets. At present, $X/H$ is a candidate structural indicator, not a measured comparison of retention versus re-derivation. Retaining an origin with high X may also allow its errors to affect a wide range of propositions. Subsequent explorer experiments must collate this indicator against storage and update costs, runtime usage counts, and recovery after a cut.

## Chapter 5. Evaluation and Collation of Spine Candidates

First set extension x=0 and compare propositions with different characteristics.

| Proposition | H | Recorded X | Alpha invalidation count, including itself |
|---|---:|---:|---:|
| I.4 | 3 | 306 | 307 |
| I.47 | 2,773 | 70 | 71 |
| VI.31 | 25,087 | 0 | 1 |
| IX.21 | 2 | 6 | 7 |
| XIII.18 | 601,945 | 0 | 1 |

I.4 supports extensive downstream structure from few admitted paths. I.47 receives formative paths and in turn connects downstream. VI.31 and XIII.18 have many formative paths but no recorded downstream use. X=0 must not lead directly to a judgment of no retention value or no possible development.

Cutting I.47 invalidates 71 propositions; total H becomes 12,111,511 and total X becomes 12,618. Its individual X is 70, whereas total X loss is 6,602. This difference can be understood by separating the proposition's own destinations from the reachability relations lost from various locations in the system.

Next place the same propositions under different external conditions. Cut losses at x=25 are as follows.

| Cut target | C1 total X loss | C2 total X loss |
|---|---:|---:|
| VI.31 | 1,403 | 78 |
| IX.21 | 289 | 189 |

In C1, VI.31 produces the greater loss; in C2, IX.21 does. Neither the original proposition texts nor the alpha cut targets have changed. This is an example of evaluation rankings changing with external conditions. **Reversal of the ranking is not itself the purpose of the research.** What matters is that we can vary the conditions and compare numerically how the same computation system responds.

When reading a Spine candidate, consult X and cut loss as well as the invalidation map, and return to the connection conditions and proposition graph that produced the evaluation. Use high X as a clue for candidate selection and check whether propositions or paths can substitute for that role. C1 and C2 are different test conditions, not competing theories of an unknown external structure.

The current HTML supports comparison of candidates and tracing references. It does not discover or verify alternative proofs. The parallel postulate itself is also not among the currently selectable cut targets. When collating removal or replacement of the parallel postulate, distinguish invalidation of an existing proof, alternative derivation of the same conclusion, and transition to a different system.[^collation]

## Chapter 6. What Has Been Reached and What to Visualize Next

The result of this work is to make the impact and resource-related properties of Spine candidates manipulable and re-checkable in HTML. We could treat the starting conditions of computation separately from the settings of the logical space used for evaluation.

For the starting conditions we used the explicit foundations of the *Elements*. For the range of development, rather than attempting to prescribe actual logical space in its entirety, we set up the C1 and C2 test environments. Even without knowing the shape of the whole, we can verify what can be computed in the chosen environment. The next task is not to infer the structure of unknown logical space but to expand the evaluation environment and examine the explorer's performance and resource allocation.

For gamma, implementation has reached the display of a provisional value based on the lexical and grammatical relations of one proposition and H, with operations 0 and infinity allowing the user to observe cutting and retention. Methods for measuring negentropy and impedance have not yet been established.[^gamma]

Nevertheless, the prospect remains that retaining beta provisionally while establishing gamma computation may allow further examination of proposition formation and connection. What gamma can assist with in systems whose origins are unclear is part of that task.

The next objects of visualization should be cuts to definitions, postulates, and common notions, as well as multiple proof paths supporting the same conclusion. Beyond this lies a display tracing how changes in propositions and definitions alter support relations and claim scope. Further experiments must compare proposition retention, re-derivation, and exploration costs in test environments of varying sizes and connection conditions. These are candidates for additional implementation and experimentation, not features of the present HTML.

**Can SO be made into a compact system with substantive claim scope? How can its structure and changes be visualized?**

We leave this question, including the properties of metaphysical propositions, to the v6 research line. In v5.2.0 we retain the computations and readings established here and hand the unresolved issues onward without treating them as resolved.

---

[^basis]: This document examines the distributed HTML and calculation materials for the C1/C2 version whose application and push were reported in conversation under `fcbe435`. The references are `navigator/euclid-13books-alpha-beta-gamma-navigator.html`, `scripts/euclid_terminal_future_experiment.py`, and the CSV files and manifest under `tools/euclid_13_beta_audit/`. The attached bytes were re-read for this Japanese source, with 15 beta tests, 13 HTML contract tests, and 40 browser conditions checked. This is collation of computation specifications with their display, not review of all mathematical proofs. There is a policy to place the Navigator and operating guide in `06_Visual_Materials`, but the move and production of the practical guide are outside the scope of this document.

[^admission]: Corrections to definition numbering in the source, admission of concept references, and removal of duplicate direct paths follow the input ledger and calculation scripts. Definitions I of Book X are grouped for counting while individual concepts retain separate identities. The policy selects larger values among the admission candidates; it is not a rigorous upper bound over all interpretations. Explicit starting points in the *Elements* do not imply their philosophical uniqueness or exhaustive recording of implicit premises.

[^display]: The current HTML uses `betaParents` for upstream display and `alphaChildren` for downstream display and invalidation. The diagram distinguishes supplementary concept references, but the admission scopes of the relations are not identical. Do not read the on-screen "alpha" premise list directly as the complete premises for invalidation decisions.

[^alternative]: See *Can That Other Path Really Be Traversed? Forty-Eight Propositions of Euclid's Elements and the Spine of Proof*, the section "Is the alternative path really a path?" It distinguishes a change of Spine candidates through hypothetically added support paths from establishment of an independent alternative mathematical proof. This document inherits that distinction.

[^cut-h]: Post-cut H is recomputed by summing the surviving broadly admitted relations after excluding propositions invalidated by alpha. The current procedure assigns 1 as an origin if a remaining node loses its inputs. The change in total H is therefore the output of that recounting rule, not recovery of the lost proofs. Since no H is assigned to hypothetical successors, switching between C1 and C2 does not itself change total H.

[^collation]: Cuts to the parallel postulate and collation with historical alternative systems are future work. This document does not adopt preliminary postulate-cut counts as established results. Mathematical non-substitutability is not inferred from absence of an alternative in the recorded graph.

[^gamma]: The current prototype forms a coupling measure C from the lexical arrangement and function words of the English proposition text and candidate cycles on the graph, and sets `Nγ = C / (1 + ln(1 + Hβ))` and `Z = 1 / Nγ`. At Nγ=0, Z=∞; at Nγ=∞, Z=0. This is a binary connection that performs an alpha cut at or below the initial threshold of 0.01; continuous propagation according to finite Nγ and activation by other propositions have not been implemented. The inverse relation with H is an assumption built into the formula, not a relation discovered by experiment.
