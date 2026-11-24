# Euclid’s *Elements*: The α–β–γ Proposition Navigator — Exploring the Screen and Running Your Own Experiments

The [α–β–γ Proposition Navigator (experimental edition)](../navigator/euclid-13books-alpha-beta-gamma-navigator-terminal-experiment.en.html) provides a way to explore recorded references among the 465 propositions in all thirteen books of Euclid’s *Elements*: select propositions, examine their connections, simulate cuts and retention, and attach hypothetical successors. **This guide describes the experimental HTML with the three-metric rankings and blue highlighting of direct prerequisites.** The [standard Navigator](../navigator/euclid-13books-alpha-beta-gamma-navigator.html) does not have precisely the same display features; check which HTML edition you are using.

**This guide is not an answer key for particular propositions.** Its purpose is to let you choose any proposition, formulate your own question, change the conditions, and read what changes on screen. Definitions of the calculations, the coverage of the recorded references, and the basis for the numbers belong to [*α–β Audit of a Proposition System: Calculations and Interpretation* (Japanese authoritative text)](../01_Sat_Truth/Transcendental_Analysis/命題体系のαβ監査_計算と読み方.ja.md). Here the emphasis is on **navigating the interface, experimenting, and interpreting the results**.

## 1. How the screen works: Find a proposition above; test its systemic effects below

Proposition I.47 is selected when the Navigator first opens. You can move to any other proposition immediately. Knowing what each area does makes it easier to devise experiments.

| Area | What it displays | What you can do |
|---|---|---|
| Upper left | Selected proposition, its English source statement, and a graph of direct references | Read the proposition and follow clickable prerequisite and dependent nodes. |
| Upper right | α references and direct dependents, β values H and X, and a γ prototype | Cross-check the numbers and references; expand details. |
| Bottom of upper screen | “Choose a proposition” and previous/next buttons | Select among 465 propositions or move to an adjacent one. |
| Top of lower screen | γ controls, extension model, x, and four aggregate cards | Change the cut/retention state and hypothetical external conditions. |
| Lower left | Color-coded map of all 465 propositions: direct prerequisites, selection, affected dependents, and others | Compare blue direct inputs, red losses, and the remaining green area; select another proposition. |
| Lower right | “Compare Propositions,” “Lost Propositions,” and “Metric Rankings” | Compare propositions, locate affected propositions, and inspect rankings by X, 1/H, or X/H. |

![Upper screen with I.47 selected: read the reference graph at left together with the audit details at right.](./Navigator_Guide_Images/en/euclid_navigator_graph_colors.png)

Move between the two screens using **“↓ Cut Simulation”** at the upper right and **“↑ Back to Proposition Details”** on the lower screen. Choosing a different proposition below also changes the proposition shown above.

## 2. Click a proposition first: Read colors and directions

In the upper graph, **the left shows immediate supporting references, the center shows the selected proposition, and the right shows propositions that use it directly**. This is the direction of the recorded references, not merely chronological order.

- **Blue-toned boxes:** earlier propositions that contribute recorded proposition references to the selected proposition.
- **Purple-toned boxes:** references to definitions, postulates, and common notions. Click to read their content.
- **Dark central box:** the proposition currently selected.
- **Green-toned boxes:** immediate downstream propositions that directly use the selected one; only one step is shown here.
- **Red dashed edges:** an indication of a cut under γ. **Red does not itself mean “downstream.”**

![The reference graph for I.4 under γ=0. A cut affects the edge style, not the meaning of left and right.](./Navigator_Guide_Images/en/euclid_navigator_proposition.png)

Click a node on either side and it becomes the new central proposition, with its own prerequisites and dependents. Continue doing this and you can move far from the point where you began. **“Show All Adjacent Nodes”** reveals immediate connections that were initially omitted from the graph. The **full upstream chain** in the upper-right audit details lets you look beyond immediate references.

The lists of recorded definitions, postulates, common notions, and earlier theorems on the upper right use a **broader provisional inclusion**. Immediate dependents and cut propagation below instead use **recorded proposition-to-proposition references**. Not every line displayed under the broader inclusion rule is an input to the same α-cut computation.

### Which proposition should you choose?

You do not need to begin with a famous theorem. Read a statement that interests you, follow one of its incoming references, and then follow a downstream connection. Merely noticing **what supports a proposition and what subsequently uses it** gives you a different view of the system.

## 3. Read the lower-screen colors: What does a cut change?

The lower map arranges all 465 propositions by book. Click any cell to make its proposition the new cut target. The map displays **direct prerequisites, affected downstream propositions, and everything else** at the same time. Unlike “full upstream chain,” **blue highlights only directly recorded α proposition prerequisites, one step back**. Indirect ancestors are not all colored blue.

- **Blue:** propositions directly cited by the selected proposition as α prerequisites, not transitive upstream propositions.
- **Yellow:** the currently selected proposition; this identification takes visual priority over red.
- **Red/pink:** the registered downstream propositions that lose their recorded conditions of derivation when γ cuts the selected proposition. The selected proposition itself also counts in the loss total.
- **Green:** propositions that do not fall into the preceding display categories and retain their derivation conditions in this experiment. **Some indirectly upstream propositions may remain green**; green does not prove they belong to an independent branch.

**Blue identifies direct inputs to the selected proposition; red identifies propagation of lost derivation conditions after the cut.** The two colors answer different questions. Open the full upstream chain above to inspect transitive ancestors. Blue covers proposition references only: definitions, postulates, and common notions displayed in purple above are not cells in this 465-proposition map.

![Cutting I.47: four direct α prerequisites are blue, affected downstream propositions are red, and I.47 itself is yellow. Some transitive ancestors remain green.](./Navigator_Guide_Images/en/euclid_navigator_upstream_blue_i47.png)

For I.47, **four direct prerequisites are blue**, and **71 propositions lose recorded derivation conditions, including I.47 itself**. Following the recorded α references back through multiple steps reaches 24 earlier propositions, but **not all 24 appear in blue**. The four blue inputs and the red propagation area represent different relationships.

The lower controls include **“γ=0,” “Prototype value,” and “γ=∞.”** At γ=0 the selected proposition is cut; γ=∞ retains it. **Returning to retention removes the red loss area but does not change the blue direct prerequisites**: prerequisite relationships are not themselves losses caused by a cut. Switch between the two states on the same proposition and observe changes in the colors and aggregate cards. The prototype value and adjustable absence threshold explore a provisional connection model; neither decides the proposition’s truth value.

**Selecting a new proposition resets γ to 0.** If a result changes unexpectedly during comparison, check both the selected proposition and the γ setting.

Open **“Lost Propositions”** to list the affected propositions by number. Clicking one makes it the next proposition to inspect. This can reveal effects in other books that are easy to miss in the colored map.

![The loss list: use proposition numbers to move beyond the red cells visible on the map.](./Navigator_Guide_Images/en/euclid_navigator_lost_list.png)

### The four aggregate cards

From left to right, the cards show propositions retaining their recorded derivation conditions, propositions losing those conditions, total system entropy **ΣH**, and extended system exergy **ΣX**. The first two count propositions; the last two are graph-defined quantities, so they are not interchangeable units.

A **loss of derivation conditions** means that the conditions supplied by the **currently recorded proof references** no longer hold under the stipulated cut. It does **not** mean that the proposition has become mathematically false, or that no alternative proof could exist.

## 4. Change x: Place the same proposition system in a wider evaluation environment

In **“β | External Logical-Space Extension,”** select **C1: Independent sinks at all terminals** and try `x=0 → 1 → 10 → 25`.

**x is not the number of stages in a derivation. It is the number of independent hypothetical successor nodes attached to each original terminal.** The currently recorded proposition graph has 146 terminals. Under C1, `x=25` therefore adds **146 × 25 = 3,650 hypothetical nodes**. The experiment neither discovers those propositions nor supplies new proofs.

Before any cut, total extended X increases as follows under C1:

| C1 condition | Extended ΣX before the cut |
|---:|---:|
| x=0 | 19,220 |
| x=1 | 27,718 |
| x=10 | 104,200 |
| x=25 | 231,670 |

**ΣX is not a proposition count.** It sums distinct pairs of a source proposition and a reachable destination within the stipulated graph. Hence 3,650 added nodes and an increase of 212,450 in ΣX do not have to be equal.

![C1 with x=25: compare the expanded total ΣX with the system remaining after the cut and with the retained/lost map.](./Navigator_Guide_Images/en/euclid_navigator_c1_x25.png)

### What, if anything, stabilizes as the system expands?

Do not stop at the observation that total X becomes larger. For a fixed proposition, compare **how much of the extended system’s pre-cut ΣX remains after that proposition is cut**. One useful quantity is:

`retention rate = extended ΣX after the cut ÷ extended ΣX before the cut × 100`

This is **not a separate metric directly displayed by the interface**. You calculate it from the two displayed ΣX values.

For example, cutting I.47 under C1 gives:

| x | ΣX before the cut | ΣX after the cut | Retention rate |
|---:|---:|---:|---:|
| 0 | 19,220 | 12,618 | 65.65% |
| 10 | 104,200 | 63,868 | 61.29% |
| 25 | 231,670 | 140,743 | 60.75% |

Between `x=10` and `x=25`, the absolute values grow substantially, while **the retention rate in this particular cut experiment changes from 61.29% to 60.75%**. This offers a starting point for investigating whether a ratio settles down under a fixed external-connection rule. Select other propositions and ask whether the same tendency appears or how much it differs.

This **does not imply that all propositions have the same retention rate**. Each cut removes different reachability relationships. A general claim of stabilization at `x=25` would require separately specified conditions and acceptable variation. Here the object of inquiry is the behavior of values **within the chosen hypothetical environment**.

The interface also provides C2 (successors shared across all terminals) and A (direct attachment to the selected proposition). **C1 alone is enough for open-ended initial exploration**. C1 and C2 differ in the number of added hypothetical nodes and in their assumptions about the logical space; the two conditions should not be compared as if they represented environments of equal size.

## 5. Use “Compare Propositions”: Examine several propositions under the same conditions

The lower-right **“Compare Propositions”** tab contains several propositions initially. Select another proposition beside **“+ Add”** to extend the comparison. Click a proposition number at the start of a row to make it the current target, or **×** to remove a row.

![Comparison of I.4, I.47, VI.31, XIII.18, and IX.21 under C1, x=25.](./Navigator_Guide_Images/en/euclid_navigator_compare_c1_x25.png)

**Every row describes what would happen if that row’s proposition were cut separately.** The table is not a list of effects caused solely by cutting whichever proposition happens to be selected at the center of the screen.

| Column | Meaning |
|---|---|
| H | Number of incoming formation paths under the broader provisional inclusion model. |
| Extended X | The proposition’s original X plus reachability to the specified hypothetical successors. |
| Reachable terminals | Number of original terminals, out of 146, reachable from that proposition. |
| Lost | Number of propositions losing recorded derivation conditions if that particular proposition is cut, including itself. |
| ΔΣH | Change in the total system ΣH caused by that cut: after minus before. |
| ΔΣExtended X | Change in the extended total system ΣX caused by that cut: after minus before. |

Try placing a proposition with **large H but only one loss** beside another with **small H but many losses**. The former receives many recorded formation paths; the latter may be used by a much wider downstream region. Large H and large X are not the same kind of “importance.”

**Negative Δ values denote losses under a cut.** Some displays present a “loss” as a positive magnitude, so pay attention to the sign convention. Individual-proposition X and system-level ΔΣX are distinct quantities.

## 6. Use “Metric Rankings”: Change what a rank is meant to evaluate

The lower-right **“Metric Rankings”** tab sorts all 465 propositions using **three different metrics**. These rankings are **not ranks of the total-system loss caused by cutting a proposition**. They compare **pre-cut metric values calculated for individual propositions**.

| Metric | Definition within this calculation | How to interpret it—and what not to infer |
|---|---|---|
| **X — Downstream derivation capacity** | Number of downstream destinations reachable from a proposition under the selected virtual-connection condition. | Pre-cut reachability on the recorded α-reference graph; not measured success at generating new proofs. |
| **1/H — Rootness** | Reciprocal of the provisionally recorded number of formation paths H. | Ranks propositions with smaller H higher. Does not establish mathematical axiomatic status, independence, or absolute foundational priority. |
| **X/H — Theorem-formation efficiency** | Exploratory ratio of the preceding X to H. | Compares downstream reachability against recorded formation paths; neither an empirical measure of proof-search efficiency nor a proof of a theorem’s value. |

The controls above the table let you select **Metric**, **Attachment model**, and **Rows**. The attachment model switches between C1 (independent nodes at every terminal) and C2 (shared nodes). Rows can show the **Top 25**, **Top 50**, or **All 465** propositions. **x is not a separate setting within this ranking tab; it follows the `x=0,1,10,25` controls at the top of the lower screen.** Click any proposition number to select it. **“Jump to selection”** switches to all 465 rows and scrolls to the selected proposition’s rank.

| Column | Meaning |
|---|---|
| Rank | Descending order of the selected metric’s value under the specified model and x. Ties share the same rank. |
| Prop. | Click the proposition number to change the selected proposition. |
| Score | The value of the selected metric: X, 1/H, or X/H. |
| H | Formation-path count under the broader provisional inclusion; no virtual nodes are added to H. |
| X(C1) | Original individual X + x × number of original terminals reachable from the proposition. |
| X(C2) | Original individual X + x, with virtual successor nodes shared across all terminals. |

![Metric rankings for downstream derivation capacity X under C1, x=25, with I.47 selected. This is not a ranking of cut-induced losses.](./Navigator_Guide_Images/en/euclid_navigator_ranking_c1.png)

**Take I.47 under C1 as an example.** At `x=0`, its individual X is 70 and it ranks **97th**. At `x=25`, X(C1) grows to 895, yet its rank becomes **103rd**. The value can increase while its relative position falls because the reachable destinations of other propositions expand under the same conditions. This 103rd place is **not a ranking of the extended ΣX loss that would occur if I.47 were cut**.

Next, choose **“1/H — Rootness.”** Since hypothetical nodes are not added to H, **the 1/H ranking does not change when C1, C2, or x is changed**. For I.47, H is 2,773 and the 1/H rank is **251st**. This asks a different question from how widely a proposition is used downstream.

![The 1/H ranking under C1, x=25. It differs from the X ranking but remains the same across C1/C2 and x conditions.](./Navigator_Guide_Images/en/euclid_navigator_ranking_root_c1_x25.png)

Then select **“X/H — Theorem-formation efficiency”** and move between C1 and C2. For example, I.4 under C1, `x=25`, has X/H = **2,931 ÷ 3 = 977 (6th place)**; under C2, `x=25`, it has **331 ÷ 3 ≈ 110.33 (4th place)**. This difference follows from the different structures of the hypothetical successors. It is not evidence that one logical-space model is intrinsically “better.” **Any relationship between X/H and the provisional γ connection formula also remains unverified.**

![The X/H ranking under C2, x=25. The ratio combines provisional H and hypothetical reachability; it does not establish mathematical theorem quality.](./Navigator_Guide_Images/en/euclid_navigator_ranking_ratio_c2_x25.png)

A proposition can move between high and low positions depending on which quantity you rank. **To examine losses caused by a cut, use ΔΣExtended X in the comparison table; do not confuse it with the individual X, 1/H, or X/H rankings.**

## 7. Practicum: Cut I.4 and compare it with I.47, IX.21, and VI.31

The point is not to guess a particular rank. Instead, distinguish **α dependency, β formation and use, and γ cut conditions**, and ask how to separate a **Spine candidate** from a **theorem worth retaining for other reasons**. Start with C1, `x=0`, and `γ=0`, so that no hypothetical successors contribute to the evaluation.

### Experiment 1: Cut I.4; observe what is lost and what remains

Select **I.4 (triangle congruence by two sides and the included angle, SAS)** and open the lower map. I.4 has **H=3, recorded X=306, and 307 losses when cut**. Its own cell is yellow; a wide downstream region turns red.

Unexpectedly, **I.4 has no blue earlier “propositions.”** No incoming proposition-to-proposition edge for I.4 is recorded in α. Yet H=3 in β because the broader inclusion model records formation paths that also involve concepts and other references. **Zero preceding α propositions does not mean that I.4 has no premises or was proved from nothing.** The two counts are drawn from different bodies of recorded material.

![With I.4 selected, there are no recorded direct α proposition prerequisites, but the red downstream region is extensive. Parts of Book IX remain green.](./Navigator_Guide_Images/en/euclid_navigator_practicum_i4_cut.png)

Red extends beyond Book I into books such as VI and XIII. By contrast, **IX.21 (the sum of even numbers) and its downstream branch remain outside the effects of the I.4 cut**, so they stay green. It would therefore be wrong to conclude that cutting I.4 invalidates every proposition in the *Elements*. The colors represent recorded references only; they do not independently establish unrecorded dependencies or alternative proofs.

### Experiment 2: Move γ; distinguish a cut from mathematical falsehood

With **I.4 still selected**, set γ to `∞`. The red region disappears and the loss count returns to zero. Switch back to `0`, and the same 307 propositions lose their recorded conditions. **No geometrical counterexample has been discovered.** You have merely introduced or removed the hypothetical condition that this proposition cannot be used as a reference.

Choosing **“Prototype value”** activates a threshold test based on a provisional expression involving lexical and grammatical patterns and H. This is not a measurement of semantic truth or the strength of a natural-law connection. Nor does the prototype yet include a mechanism for other propositions to supply γ and restore a cut connection. **Changing γ tests a cut rule; it is not a verdict of mathematical falsity.**

### Experiment 3: Move to I.47 and IX.21; compare blue, red, and green

Select **I.47**. The lower map now shows **four blue direct prerequisites**, including I.4. The full upstream chain on the upper right reaches 24 earlier propositions when transitive references are included. Cutting I.47 produces 71 losses, fewer than the 307 losses when I.4 is cut. **The extent to which a proposition is supported upstream and the extent to which it supports others downstream are different quantities.**

Next choose **IX.21**. The current α graph records no earlier proposition reference for it, so it has zero blue inputs and seven losses when cut. Its branch lay outside the red region produced by cutting I.4. This gives you a different branch on which to repeat the experiment. **“Few losses” does not mean “unnecessary”; “many losses” does not mean “the sole possible foundation.”** The map shows the scope of support recorded for each proposition.

### Experiment 4: Compare α and β; distinguish Spine candidates from reasons to retain theorems

Add **I.4, I.47, IX.21, VI.31, and XIII.18** to the comparison table, initially under C1, `x=0`.

| Proposition | α: losses | β: H | β: recorded X | First question to ask |
|---|---:|---:|---:|---|
| I.4 | 307 | 3 | 306 | A potential support for a large downstream region. Can a valid alternative proof replace it? |
| I.47 | 71 | 2,773 | 70 | A theorem receiving many formation paths. How much is it used, and is it independent? |
| IX.21 | 7 | 2 | 6 | Which region does this branch support independently of the I.4 branch? |
| VI.31 | 1 | 25,087 | 0 | Many formation paths but no recorded downstream use. How should its retention value be assessed? |
| XIII.18 | 1 | 601,945 | 0 | Should a terminal achievement be discarded merely because no further use is currently recorded? |

Because I.4 is involved in many recorded downstream results, **it is reasonable to prioritize it for examination as a Spine candidate**. But deciding whether it belongs to an indispensable Spine also requires checking whether a mathematically valid alternative supporting path exists. The Navigator cannot automatically verify alternative proofs, so **it identifies candidates rather than settling indispensability**.

VI.31 and XIII.18, by contrast, have no recorded downstream dependents in the current graph. Their X is 0, and cutting either removes only itself. Nevertheless, **large H means that many recorded formation paths converge upon that proposition**. If the theorem’s proof, mathematical content, or future uses matter, it may be **worth retaining even if it is not conspicuous as a Spine candidate**. H alone does not establish any mathematical duty to preserve it or prove its intrinsic value.

Keeping C1, switch to `x=25`. **VI.31’s individual extended X becomes 25; I.4’s becomes 2,931**. Attaching hypothetical successors to an original terminal such as VI.31 lets you explore the consequences of assuming future uses even where recorded X was 0. **This is an evaluation environment you constructed, not the discovery of new mathematical theorems derived from VI.31.**

To compare losses under the same condition, inspect `ΔΣExtended X` in the comparison table. At C1, `x=25`, for example, I.4 gives **−211,734** and VI.31 gives **−1,403**. This is not a final ranking of theorems that must be retained. **Reachability lost when one proposition is cut and the mathematical or future significance of retaining a theorem are distinct decisions.**

### What the practicum establishes—and what remains for further examination

α identifies the extent of recorded downstream dependence, β describes formation paths and destinations, and γ lets you vary the counterfactual condition that a reference is unavailable. This distinguishes **candidates for priority Spine review** from **terminal theorems whose retention merits separate consideration**. Neither the indispensability of the former nor the mathematical value of retaining the latter follows conclusively from counting H and X.

Now ask new questions: “What happens with a proposition other than I.4?” “Can identical loss counts conceal different sets of direct prerequisites?” “Which rankings stabilize as x increases, and which do not?” The next section takes you beyond these examples.

## 8. Formulate your own questions

You need not keep following the examples. Choose a question and explore.

1. **“Do propositions with few prerequisites have little downstream impact?”** Inspect incoming references above and compare losses and X below. Look for a counterexample.
2. **“How much can the effects of a cut differ within one book?”** Click different cells in the same book’s row and watch the red area change.
3. **“What happens to retention rates and metric rankings as x increases?”** Keep C1 fixed and select `0 → 1 → 10 → 25`. Consider ΣX, your calculated retention rate, and the X and X/H rankings separately; check that 1/H remains unchanged.
4. **“Why keep a proposition with no recorded dependents?”** Select a proposition with X=0 and inspect H, downstream references, reachable original terminals, and cut losses under C1.
5. **“Does the graph value a proposition that I consider important?”** Compare the importance you infer from the text of the *Elements* with loss counts, H, X, and the 1/H and X/H rankings. If they disagree, ask which quantity the interface is actually measuring.

To avoid confusing experimental settings, you can maintain a simple note with `proposition / γ / attachment model / x / direct prerequisites and full upstream / losses / ΣH / ΣX before and after cut / retention rate / selected ranking metric and rank / open question`. **This is a suggestion for your own records, not a claim that the interface saves a research notebook.**

![Cutting VI.31 produces a different map from cutting I.47. Test unfamiliar propositions rather than returning only to famous examples.](./Navigator_Guide_Images/en/euclid_navigator_small_cut_vi31.png)

## 9. Limits on what the results establish

What these freely chosen experiments show, first of all, are **results inside the recorded proposition graph and the chosen hypothetical connection conditions**.

- **Losses under α:** loss of the derivation conditions supplied by recorded proof references. Not proof of mathematical falsehood or the impossibility of an alternative derivation.
- **H (entropy):** a path count defined over the broader provisional inclusion. It provides a way to investigate the formation, branching, and convergence of paths through an entropy-oriented lens. Quantitative correspondences to established entropy concepts, cognitive load, or computational resources remain questions for further research.
- **Individual X:** the number of recorded downstream destinations reachable from a proposition. It does not include every conceivable future development.
- **Extended ΣX and retention rate:** evaluations under a specified hypothetical environment such as C1. The retention rate is calculated from the displayed values. These do not constitute the discovery of the structure of an actually infinite logical space.
- **The three-metric rankings:** X ranks pre-cut individual reachability; 1/H ranks the reciprocal of provisional formation-path counts; X/H ranks their ratio. **None of these is a ranking of cut-induced losses.**
- **γ:** controls a provisional model of disconnection, retention, and intermediate values. It is not an established measurement method for meaning or self-evidence.

Increasing x under C1 and watching the scale, variation, and possible stabilization of graph-defined quantities can be informative. **But the screen alone does not test the actual processing performance of a search engine or verify alternative proofs absent from the recorded graph.** Measuring performance requires a separate experiment specifying a search method, resources, tasks, and processing time.

There is no need to stop after your first proposition. **Click through direct blue prerequisites, red affected descendants, and green retained areas; follow transitive ancestors separately; cut, retain, change x, compare propositions, distinguish Spine review from theorem retention, and question the metrics and conditions behind every ranking.** That is what the Navigator is for.

*Screenshots and stated values were checked against the supplied α–β–γ Navigator experimental HTML edition recorded on 2026-11-23. The images were captured from that HTML running in a browser. The standard Navigator and future editions may differ in display or calculation conditions; re-check against the actual interface and its calculation-source documents.*
