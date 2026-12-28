# Roadmap / ロードマップ

> Status: Roadmap
> Scope: research dynamics / publication stages / future validation
> Language: ja+en
> Public profile: P0-P2
> Authority: Public research-stage map; not a completion schedule

## 日本語正本

## 0. このロードマップの読み方

このロードマップは、存在境界論を完成へ向かう直線的な工程として示すものではない。

存在境界論の研究は、根拠を探るために記述の深部へ降り、その結果として、公開可能な表層記述、比較可能性、実装可能性を増やしていく運動を持つ。

深部へ進むことは、表層から離れることを意味しない。

境界、履歴、認識、通信、倫理の成立条件を掘り下げることで、組織、AI、制度、社会設計、平和といった表層領域を、より高い解像度で記述できるようになる。

本ロードマップでは、この運動を**研究動態**と呼ぶ。

> 研究動態とは、認識の成立条件へ根を伸ばすことで、記述、比較、実装、再照合が可能な表層を拡大する運動である。

各Stageは、前段階を完成済みとして閉じるものでも、後段階によって棄却するものでもない。

Stage AからCには公開上の基礎が成立しているが、完成しているわけではない。新しい文書、反例、応用結果、通約残差、外部批判は、必要に応じて前段階へ返送され、その定義、境界、構成を更新する。

---

## 0.1 v5系の開始線

> **事象は境界で起きている。**
> **主観でも客観でもなく、それらが混ざり合うところで。**

v5系では、この短い運用線を、理論内部の説明から別領域の実装・汎用化へ持ち出す。

v5.0はv5系の完成版ではない。言語、文学、同意、会計、制度、AI、インターフェイスなどへ研究路を開き、そこで得られた反例、誤作動、批判、接続可能性、未知残差を研究へ返すための開幕版である。

v5.xは、この代謝を継続する生きた系列として運用する。単なる研究追加や実装追加ではなく、v5系の基礎的な記述面、概念所有、中核不変項、または説明本拠地そのものを一段組み替える必要が生じた場合に、v6系への移行を検討する。

v5.0で明示的に公開側へ導入するものには、次が含まれる。

- [`Scientific Ontology Operational Outline`](./00_Overview/Scientific_Ontology_Operational_Outline.ja.md)
- [`Language, Meaning, and Communication Phase Studies`](./05_Research_Notes/Language_Meaning_and_Communication_Phase_Studies/README.md) の九研究ノートとLiving Canonical運用
- [`Consent Boundary and Sentence/Bit Asymmetry`](./05_Research_Notes/Cross_Domain_Ontological_Notes/Consent_Boundary_and_Sentence_Bit_Asymmetry.ja.md)
- [`Literature as Worldmaking`](./05_Research_Notes/Literary_Ontological_Notes/Literature_as_Worldmaking.ja.md)
- [`DSSI: Observation, Judgment, Sovereignty, and Responsibility Return`](./05_Research_Notes/Social_Boundary_Notes/DSSI_Observation_Judgment_Sovereignty_and_Responsibility_Return.ja.md)

v5.0時点でDSSIとして含めたのは研究ノートと実装境界であり、アプリケーション本体ではなかった。その後、DSSI Core A系列では外部実装として `ConnectBits v0.5.0 Public Preview` が公開された。SO Repositoryへ製品コードは同梱せず、研究面から成果物への返路を保持する。

---

## 1. 研究動態の基本運動

```text
高深度・高圧縮な根
AMP Core / ITS / HFC
        ↓
観測成立条件と境界への接近
Boundary Realism
Boundary Epistemological Critique
        ↓
認識方向の生成
Entropy-Attributed Difference
Cognitive Axis Formation
        ↓
異なる認識形式の運用
Optional Axiom Modules
Core Invariant / Operational Drift
        ↓
目的と研究循環
Truth Management
Boundary PDCA / Boundary CA
        ↓
通信・組織への実装
Cognitive Dynamics
Ports / Responsibility Boundaries
        ↓
倫理・社会仕様
AI Adoption
Specification for Peace
        ↓
実装結果・残差・異議
        ↓
上流文書への返送と再照合
```

この運動は、AMP Core、ITS、HFCのような高深度・高圧縮の記述を、そのまま公開上の最終説明として前景化するものではない。

v4.2.0以降、公開研究は、反証可能性や観測条件を容易に設定できない解像度から、接触、差分、境界、履歴、残差、返路へ記述位置を移してきた。

v4.3.0では、その境界への移動を引き継ぎ、境界認識の批判、生成、運用を接続し、さらに通信、組織、倫理、社会仕様へ展開した。

---

## 2. 現在地

v4.3.0までにStage Cの公開基礎が形成され、v5.0.0でStage Dが開いた。**v5.1.0は2026-09-18に公開され、v5.1.1は2026-10-26に公開された。** 直前の公開版は **v5.2.0（2026-11-28公開）**、版固有Zenodo DOIは **10.5281/zenodo.24562272** である。対象版は **v5.2.1**、割当済み版固有DOIは [10.5281/zenodo.25707431](https://doi.org/10.5281/zenodo.25707431)。公開状態・公開日は[Release Notes](RELEASE_NOTES.md)に委ねる。

- **v5.0.0**：Operational Outline、言語・意味・通信位相研究、文学、同意境界、DSSI研究面を公開し、返りを受けるStage Dを開始した。
- **v5.1.0**：SO再帰的哲学研究、historical attestation、判断透明性、公開／非公開source境界、文書contractとNavigator、`正しさ・個性・無・切断`、04–07の機能境界、07の外部曝露面を整合し、修正・scope制限・未解決残差を返路付きで保持する自己監査の足場を成立させた。
- **v5.1.1**：v5.1.0の主題「境界に触れたあと、何を持ち帰り、何を直し、何を未解決として残すか」を据え置き、サブテーマとして「正しさを、形而上からの演繹と形而下からの工学で挟み込む」を置く。著者の研究姿勢と能動的Returnを公開メタ記述へ分離し、「正しさ」で審理と監査、位相と再審理条件を分ける。05では`Metaphysical_Approach`へ生成形而上学・形成源・歴史計算・物理近接研究・Engineering Research on Correctnessを再配置し、日英対の『応用形而上学体系 概説』をnon-canonicalなv6 transition previewとして置き、英語通約を拡張する。Repository側ではchecker観測面を分離した決定論的machine-audit laneを実験導入する。
- **v5.2.0**：01に生成と分析の二経路を明示し、生成記録・解説・概説・二つの形成史・命題体系のαβ監査・両経路の接触面を日英で整備する。EU制度比較を05の独立研究として置き、差分の受領と構造変更を区別する。manifestの所有方式を維持し、ヘッダーのない文書はv6への先行移行とする。
- **v5.2.1**：Overviewへ三監査入門と数と自然第四版を日英で追加し、三監査の方法論と数学的基礎研究を先行公開する。
- **Axis-invariant correctness criterion** / 軸内容不変の正しさ判定規則：v5.1.0最終監査で露出したworking hypothesisは引き続き未確定である。v5.1.1の位相付き審理・監査分離は、この仮説を自動的に証明も棄却もしない。
- **v5.x**：研究・実装・外部照合を順次追加し、各応用から返る残差によって上流概念を再照合する。

v5.1.1で重要なのは、**正しさを形而上からの演繹と形而下からの工学の両側から照合すること**である。AMP・ITS・Gödel系形成資料の再検討は、現在の正本を証明する上位権限へ戻すためではなく、完全性と不完全性、無・切断、論理形成、自己参照が「正しさ」に何を要請するかを演繹側から検討するために行う。有限資源下の探索、審理、監査、実装は、その要請を形而下側で操作・検査可能な条件へ降ろす工学側を担う。両者を同一視せず、形成源・正本・研究仮説・監査理論・実装結果の権限を混同しない。`Metaphysical_Approach`はv6正本を先取りして確定する場所ではなく、何を将来の正本候補へ返せるかを検討する研究面である。

同様に、machine auditは理論の正しさを機械的に判定する仕組みではない。既存checkerのissueをpublic format、repository structure、semantic review、operational integrityへ分け、監査対象として宣言した面だけをAuditFinding候補へ変換する。**Finding != Verdict** を固定し、正本文書・概念owner・意味判断への自動writebackは行わない。detectorがunsupportedである領域は、そのまま未対応として残す。このmachine-audit laneはRepository全体のα／β監査に先行する下層実装であり、α／β監査そのものではない。**Repository全体へのα／β監査はv5.1.1公開時点では未実施である。**

v5.1.1は2026-10-26に公開され、版固有Zenodo DOIは **10.5281/zenodo.23658812** である。manifest / read-model同期は成立しており、v5.1.1では **public 183文書・日英62 pair families** を公開値として扱った。v5.1.0の **157文書・49 pair families** は直前版の履歴値として保持する。

### v5.2.0の到達点とv6への返路

- **分析**：[命題体系のαβ監査](01_Sat_Truth/Transcendental_Analysis/命題体系のαβ監査_計算と読み方.ja.md)では『原論』全13巻の607項目を入力とし、465命題について記録参照の切断・失効、採録経路H、到達先Xを操作できるようにした。C1/C2は仮想的外部接続条件であって探索器の実性能測定ではない。別証明の探索とRepository全体へのαβ監査は別課題である。γと保持／再導出費用は未検証の研究対象として残す。
- **生成**：[応用形而上学体系](01_Sat_Truth/Transcendent_Source/応用形而上学体系_生成記録稿.md)は公理Ⅰを空白に保ち、公理Ⅱから分化・関係・構造・観測を考える。定理列の公開は全定理の形式的導出・実証や四大表公理との同一性を意味しない。形成史の採否と現行の主張審査を区別する。
- **接触**：[分析と生成のあいだ](01_Sat_Truth/分析と生成のあいだ_存在境界と体系の展開.ja.md)で、成立した体系から遡る方法と生成の側から降りる方法を対置する。今後は探索可能な範囲、説明の成立、判断の変更を区別し、自然知能・人工知能の形成、通信、習慣と再形成の研究へ接続する。
- **社会**：[EU制度比較](05_Research_Notes/Social_Boundary_Notes/通信から構造変更へ――EU制度設計との比較通約とロック解体費用.md)で、通信の受領、認識、再審理、構造変更、資源回収の接合を比較対象とする。早期失効検出・局所解除・ロック解体費用低減は検証仮説であり、制度の実効性や政策の優越を実証したものではない。

v5.2.0の公開目録は203文書・日英74組を記録した。v6では概念所有・説明本拠地・基礎記述の再照合に加え、文書データをmanifestに集約する。今回は既存ヘッダーを保存し、未設定の文書を先行移行として扱う。v6の理論的採否、構造再編、個別実装の完成時期はこの版で確定しない。

### v5.2.1――次の研究を形成するための先行公開

v5.2.0の分析・生成・制度比較の成果を保持し、体系全体を横断する二書をOverviewに置く。

- [三監査入門](00_Overview/三監査入門.ja.md)：α・β・γの定性的運用、文書登録の循環とδ、資源配分の見合わせと排除の区別、接触による機能生成・喪失、評価による個性の圧縮を研究する。β・γを通じたαの再抽出と計量化の成立条件は後続研究とする。
- [数と自然――関係の発掘史](00_Overview/数と自然_関係の発掘史.ja.md)（第四版）：関係の成立・分化・操作・法と術・通約を、幾何・算術の二経路とその接触から研究する。三監査の数学的な足場であると同時に独立した基礎研究であり、将来は異なる研究領域が固有性を保って接触できる記述言語の発掘へ返す。

両書を日英で収録し、生成カタログは207文書・日英76組となる。数学的な対応から自然的形成を証明したとはしない。既存のαβ計算・探索的γ試作・定義所有を維持し、一般的な三監査の定式化、自然知能・人工知能との照合、科学的知見との接触は後続研究へ返す。v6の新たな体系編成や公開境界はこの版で確定しない。Overviewへの配置も現行体系における横断的な読解入口であり、v6の恒久分類を先取りしない。

v5系の開始線は、次である。

> **事象は境界で起きている。主観でも客観でもなく、それらが混ざり合うところで。**

これは主観と客観を曖昧に混同する宣言ではない。外部条件と内部履歴が接触し、差分、意味、判断、作用、返りが生じる境界を、運用上の中心記述面として扱うという宣言である。

DSSIについては、SO内では観測・判断・主権・責任返還を扱う研究面と実装境界を保持する。その後、DSSI Core A系列の`ConnectBits v0.5.0 Public Preview`がSO外部で公開された。SOはその返路を保持するが、製品コードをRepositoryへ取り込まず、実装成功を理論の証明として扱わない。

## 3. Stage A — Public Foundation / 公開基盤

### この段階の問い

> 理論を弱めず、公開可能性、通約可能性、批判可能性をどう確保するか。

### 公開上の基礎が成立したもの

- 日本語正本と英語通約
- 公開層とPublic profile
- Claim strength、Evidence strength、Uncertainty
- 非主張境界
- 用語衝突管理
- 概念所有と概念系譜
- 引用、リリース、アーカイブ
- 公開形式レジストリ
- 文書関係の機械可読管理
- 公開チェッカー

### 未完成性と返路

Stage Aは、公開形式が固定されたことを意味しない。

新しい通約残差、用語衝突、概念所有の移動、公開上の誤読、checkerの過剰検出または検出漏れは、Policy、Glossary、Term Collision Registry、manifest、形式レジストリへ返送される。

主要文書：

- [`Publication_and_Commensuration_Policy.md`](90_Repository_Governance/Publication_and_Commensuration_Policy.md)
- [`GLOSSARY.md`](./GLOSSARY.md)
- [`TERM_COLLISION_REGISTRY.ja.md`](./90_Repository_Governance/Terminology/TERM_COLLISION_REGISTRY.ja.md)
- [`TERM_COLLISION_REGISTRY.en.md`](90_Repository_Governance/Terminology/TERM_COLLISION_REGISTRY.en.md)
- [`00_Overview/Claim_Strength_and_Publication_Layer_Table.ja.md`](./00_Overview/Claim_Strength_and_Publication_Layer_Table.ja.md)
- [`tools/Public_Format_Registry.yml`](./tools/Public_Format_Registry.yml)
- [`tools/docs_manifest.yml`](./tools/docs_manifest.yml)

---

## 4. Stage B — Boundary, History, and Meaning Foundations / 境界・履歴・意味の基礎

### この段階の問い

> 存在を直接所有せず、何を公開上の実在、観測、意味、倫理として扱えるか。

### 公開上の基礎が成立したもの

- 存在の四大表公理
- 境界と接触
- 履歴と履歴場
- 意味ループ
- 返りと後続条件
- 残差と残渣
- 仮閉鎖と偽閉鎖
- 履歴場通信
- 履歴場トポロジー
- 内在時間
- 論理-深度軸
- 境界倫理

### 未完成性と返路

Stage Bの概念は、体系の固定された最終語彙ではない。

物理近接語彙、社会応用、AI応用、文学的読解、組織実装で生じた差分は、境界、履歴、意味、返りの定義を再照合するために上流へ戻される。

主要文書：

- [`01_Sat_Truth/Four_Axioms_of_Existence.md`](./01_Sat_Truth/Four_Axioms_of_Existence.md)
- [`01_Sat_Truth/Meaning_Generation_Model.md`](./01_Sat_Truth/Meaning_Generation_Model.md)
- [`02_Raj_Beauty/HFC_Introduction.md`](./02_Raj_Beauty/HFC_Introduction.md)
- [`02_Raj_Beauty/History_Field_Topology.md`](./02_Raj_Beauty/History_Field_Topology.md)
- [`03_Tam_Goodness/Boundary_Ethics_Model.md`](./03_Tam_Goodness/Boundary_Ethics_Model.md)

---

## 5. Stage C — Boundary Cognition and Research Dynamics / 境界認識と研究動態

Stage Cは、v4.2.0からv4.3.0にかけて公開上の基礎構造が成立した段階である。

これは、境界認識の理論が完成したことを意味しない。

認識批判、認識生成、認識運用、倫理実装を一つの返路付き研究動態として記述できるようになったことを意味する。

### C1. 境界認識批判

#### この段階の問い

> 認識は何を前提とし、何を捨象し、どの残差を見えなくするか。

#### 成立したもの

- 境界実在性
- 境界認識批判
- 観測成立条件への問い
- 残差、残渣、仮閉鎖、偽閉鎖
- 反証可能性や観測条件を置きやすい境界への記述移動
- 物理近接語彙の公開境界

#### 主要文書

- [`01_Sat_Truth/Boundary_Realism_Principle.md`](./01_Sat_Truth/Boundary_Realism_Principle.md)
- [`01_Sat_Truth/Boundary_Epistemological_Critique.ja.md`](./01_Sat_Truth/Boundary_Epistemological_Critique.ja.md)
- [`01_Sat_Truth/Boundary_Epistemological_Critique.en.md`](./01_Sat_Truth/Boundary_Epistemological_Critique.en.md)
- [`01_Sat_Truth/Boundary_Epistemological_Critique_Annotations.ja.md`](./01_Sat_Truth/Boundary_Epistemological_Critique_Annotations.ja.md)
- [`00_Overview/Physics_Correspondence_Policy.ja.md`](./00_Overview/Physics_Correspondence_Policy.ja.md)

### C2. 境界認識生成

#### この段階の問い

> 境界で接触した差分から、なぜ特定の認識方向が形成されるのか。

#### 成立したもの

- エントロピー属性つき差分
- 注意と抽象化の動態
- 認識軸の生成
- 認識軸の安定と変形
- 価値化と背景化
- 履歴と処理負荷による認識方向の形成

#### 主要文書

- [`02_Raj_Beauty/Entropy_Attributed_Difference_and_Cognitive_Axis_Formation.ja.md`](./02_Raj_Beauty/Entropy_Attributed_Difference_and_Cognitive_Axis_Formation.ja.md)
- [`02_Raj_Beauty/Entropy_Attributed_Difference_and_Cognitive_Axis_Formation.en.md`](./02_Raj_Beauty/Entropy_Attributed_Difference_and_Cognitive_Axis_Formation.en.md)

### C3. 境界認識運用

#### この段階の問い

> 異なる認識形式を、同一化も切断もせず、どう比較、通約、保留、接続するか。

#### 成立したもの

- 選択公理モジュール
- 中核不変項
- 運用ドリフト
- 条件付き接続
- 通約残差
- 異なる世界観間の比較可能性
- 同一化しない接続と保留

#### 主要文書

- [`03_Tam_Goodness/Optional_Axiom_Modules_as_Cognitive_Bridge.ja.md`](./03_Tam_Goodness/Optional_Axiom_Modules_as_Cognitive_Bridge.ja.md)
- [`03_Tam_Goodness/Optional_Axiom_Modules_as_Cognitive_Bridge.en.md`](./03_Tam_Goodness/Optional_Axiom_Modules_as_Cognitive_Bridge.en.md)

### C4. 研究動態と倫理駆動の実装展開

#### この段階の問い

> 認識の解像度上昇を、どう目的、通信、組織、AI、社会仕様へ降ろすか。

#### 成立したもの

- 第一義と目的共有
- Truth Management
- Boundary PDCA / Boundary CA
- シームレスな認識と操作的離散化
- 存在相の圧縮
- ポート選択と境界外交
- 組織境界と責任境界
- 停止条件、再開条件、異議、返路
- AI導入の社会境界設計
- 平和のプロトコル化・仕様化

v4.3.0では、倫理は理論の外部に置かれた応用ではない。

壊さずに接触し、切断せずに停止し、異なる認識を同一化せずに運用する必要が、認識、通信、組織の記述解像度を引き上げた。

この意味で、v4.3.0の研究動態は倫理によって駆動された。

#### 主要文書

- [`00_Overview/Truth_Management_and_Boundary_PDCA.ja.md`](./00_Overview/Truth_Management_and_Boundary_PDCA.ja.md)
- [`00_Overview/Truth_Management_and_Boundary_PDCA.en.md`](./00_Overview/Truth_Management_and_Boundary_PDCA.en.md)
- [`05_Research_Notes/Cognitive_Dynamics_Communication_Studies/Cognitive_Dynamics_Communication_Model.ja.md`](./05_Research_Notes/Cognitive_Dynamics_Communication_Studies/Cognitive_Dynamics_Communication_Model.ja.md)
- [`05_Research_Notes/Cognitive_Dynamics_Communication_Studies/Compression_of_Existence_Phases.ja.md`](./05_Research_Notes/Cognitive_Dynamics_Communication_Studies/Compression_of_Existence_Phases.ja.md)
- [`05_Research_Notes/Cognitive_Dynamics_Communication_Studies/Boundary_Diplomacy_and_Port_Allocation.ja.md`](./05_Research_Notes/Cognitive_Dynamics_Communication_Studies/Boundary_Diplomacy_and_Port_Allocation.ja.md)
- [`05_Research_Notes/Cognitive_Dynamics_Communication_Studies/Organizational_Boundary_and_Port_Model.ja.md`](./05_Research_Notes/Cognitive_Dynamics_Communication_Studies/Organizational_Boundary_and_Port_Model.ja.md)
- [`04_Applications/Social_Boundary_Design/Specification_for_Peace.ja.md`](./04_Applications/Social_Boundary_Design/Specification_for_Peace.ja.md)

### Stage Cの未完成性と返路

Stage Cには、少なくとも次が残されている。

- 認識軸の観測単位
- 認識軸の変形を失敗または更新と判断する条件
- 通約不能性と通約残差の記録方法
- Boundary CAが目的修正へ戻れない場合の扱い
- ポート選択が新たな排除や残渣を生む条件
- 平和仕様が権力差によって形骸化する条件
- 応用文書から01・02・03へ返す具体的プロトコル

これらはStage Dへの入口であると同時に、Stage AからCを再改訂する返路でもある。

---

## 6. Stage D — Boundary Events, Operational Generalization, and Return / 境界事件・運用汎化・返り

### この段階の問い

> **境界で起きる事件を、豊かにしつつ致命化させないために、理論をどこへ持ち出し、何を観測し、何を返すか。**

Stage Dはv5系の主な作業面である。

概念を証明済みの完成品として配布するのではない。別領域へ持ち出し、その概念が何を見えるようにし、何を落とし、どの失敗や残差を生むかを記録する。そして、その返りが上流概念を修正できる状態を維持する。

### D0. 運用核と責任分界

[`Scientific Ontology Operational Outline`](./00_Overview/Scientific_Ontology_Operational_Outline.ja.md) は、v5系における高水準の運用入口を担う。

中心となる問いは、外部だけでも自己だけでも説明せず、実際の作用と返りから責任分界を引き直すことである。

- 何が境界へ入ったか。
- 自分は何を受け取ったか。
- どこまで作用できたか。
- 何が返ったか。
- 可動域は広がったか、縮んだか。
- ここから先を誰の責任として扱うべきか。
- 間違っていた場合の返路は残っているか。

### D1. 横断基盤――言語・意味・通信位相

言語・意味・通信位相研究は、認識と記述、返りと会計、AIとインターフェイスを横断する高代謝の研究線として運用する。

主な対象は次である。

- 全体圧の逐次的除圧としての発話
- 意味圧を切り出す多層的な文法枠
- 照合運動と返路による言語的意味
- 内包・外延・偽外延
- 日本語と英語の言語枠差
- 文法枠間照合としての通約
- AIの言語生成と文法枠
- 圧縮経験、クオリア、文学
- 意味ネットワーク・トポロジーと通約帯域

この研究線はLiving Canonicalとして更新履歴を持つ。公開後の批判、AI比較、文学、制度、DSSI、SOLiteなどから返る案は常設の照合対象とするが、自動的には正本へ統合しない。

### D2. 境界横断の実装・接触面

v5系では、少なくとも次の境界へ研究を持ち出す。

- 文学と世界制作
- 同意境界とセンテンス／ビット非対称
- AI命題処理と意味閉鎖
- DSSIにおける観測・判断・主権・責任返還
- ネゲントロピー経済・会計
- 組織境界、制度、教育、調整、規制
- インターフェイスによる観測境界の返却

DSSIのアプリケーション本体はSO Repositoryへ同梱しない。DSSI Core A系列の`ConnectBits v0.5.0 Public Preview`は外部成果物として公開されており、SO側は研究ノートと実装境界からその成果物への返路を保持する。実装結果は、観測限界、プライバシー、解除可能性、表示の粘性、責任返還などを再照合する入力にはなるが、SO理論の実証証拠へ自動昇格しない。

### D2.1 04–07の機能境界

Stage Dでは、04–07を成熟度や主張強度の順序として扱わない。01–03の元型に対して、何をする文書かによって機能を分ける。

- `05_Research_Notes`：共有文法の内側から01–03を批判・拡張し、仮説・対応・未解決残差を育てる。
- `04_Applications`：01–03と必要に応じて05を、心理、経済、政治、AI、制度、設計などへスピンアウトし、実践から残差を返す。
- `06_Visual_Materials`：01–05を別の知覚形式へレンダリングし、圧縮によって保持・損失した条件をsourceへ返す。
- `07_Creative_Offshoots`：とくに01–03を共有文法の外へ曝露し、理解不能、通約失敗、前提衝突、反論、反証候補、適用限界を区別して受け取る。

この区別は、現在の全ファイル配置がすでに完全であるという宣言ではない。v5.1では役割境界を固定し、大規模な04 / 05 / 06 / 07再配置は独立した配置監査へ送る。

07で生じた異議や残差は、それだけで01–03を書き換えない。共有文法内の研究命題へ変換できるものは05へ、実装・制度上の残差は04へ、表現変換の問題は06へ、定義そのものを変更し得るものは該当する正本所有文書へ返す。

### D3. 反証・失敗・観測条件

実装と汎用化は、適用範囲を広げるだけでは足りない。概念が成立しない条件と、適用によって悪化する条件も記録する。

- 各概念が成立しない条件
- 認識軸モデルが説明できない事例
- 通約が失敗したと判断する条件
- 言語化が残差を破壊する条件
- ポートモデルが負荷、排除、責任不在を増やす事例
- DSSIが観測支援ではなく判断代行へ崩れる条件
- AIが関連性を根拠として借用する偽外延
- 平和仕様が強制的同期または単なる封鎖へ変質する条件

観測と記録の候補には、境界接触ログ、認識軸変化、残差と残渣、Open Marker、再開条件、責任境界、委譲履歴、返路、上流文書への修正要求を含む。

### D4. 代謝型正本と返り

v5系では、公開そのものを外部との接触として扱う。

```text
研究ノート
↓
公開・通約・実装
↓
批判・誤読・反例・有用性・失敗・未知残差
↓
返り受付と照合
↓
採用 / 部分採用 / 保留 / 却下
↓
正本文書の更新または非変更理由の保存
```

更新されること自体を欠陥とは扱わない。

何が変わったか、なぜ変わったか、どの文書へ波及したか、以前の定義へ戻れるか分からなくなることを欠陥として扱う。

---

## 7. Stage E — Empirical and Cross-Domain Collation / 実証・分野横断照合

### この段階の問い

> 外部研究、実装結果、反例、批判を、体系を閉じずにどう受け取るか。

主要な方向：

- 既存学問との対応比較
- 実証研究との照合
- ケーススタディ
- 社会実装からの返り
- 定量化可能領域と非定量領域の分離
- 外部批判、失敗、反証の保存
- 公開概念と正本文書の更新

Stage Eへ進む条件は、概念が実装可能になったことだけではない。

失敗、反証、異議、外部データを正本へ返す経路が成立していることを必要とする。

---

## 8. バージョンと研究段階の対応

| Version | 主な研究段階 | 中心的成果 |
|---|---|---|
| v2.x | Stage A-B | 公開構造、境界・履歴・意味の基礎 |
| v3.x | Stage B | 応用層、Research Notes、AI人格、意味帰還 |
| v4.0-v4.1 | Stage B-C | 公開体系整理、履歴場、論理-深度、AI導入 |
| v4.2.0 | Stage C1 | 境界実在性、境界認識批判、物理対応方針、主張強度管理 |
| v4.3.0 | Stage C2-C4 | 認識生成、認識運用、研究動態、組織・倫理・平和仕様 |
| v5.0.0 | Stage D opening | Operational Outline、言語・意味・通信位相研究、文学、同意境界、DSSI研究面を公開し、代謝型の外部照合を開始 |
| v5.1.0 | Stage D / reflexive audit and external exposure | SO再帰的哲学研究、historical attestation、判断透明性、公開／非公開source境界、文書contract・Navigator、`正しさ・個性・無・切断`、04–07の機能境界、Creative Offshootsの外部曝露面を整合し、自己監査と境界運用の公開足場を成立 |
| v5.1.1 | Stage D / metaphysical research and audit convergence | 著者研究姿勢と能動的Return、審理／監査分離、位相付き正しさ、Metaphysical Approachへの研究線再配置、英語通約拡張、Finding != Verdictを固定した実験的Repository machine auditをPublic Editionとして固定 |
| v5.2.0 | Stage D / analysis and generation | 生成記録・形成史・原論αβ計算・二経路の接触・EU制度比較・日英通約・manifest集約の先行移行 |
| v5.2.1 | Stage D / foundational research and audit methodology | 三監査の定性的運用・数と自然第四版・日英の横断的研究資産 |
| v5.x | Stage D-E | 実装・汎用化・外部照合・反証条件・アプリケーション・会計・AI比較を順次追加 |
| v6 candidate | Structural transition | v5系の基礎記述面、概念所有、中核不変項、説明本拠地そのものの再編が必要になった場合に検討 |

この表は、各版を一つのStageへ固定するものではない。

後続版は前段階を更新しうる。各Stageも、反例、応用、通約、公開上の問題によって継続的に再照合される。

---

## 9. 継続的に保持する未解決点

存在境界論は、次の問いを完了扱いしない。

- 境界をどこに置くか
- 個体または組織をどの単位として扱うか
- 履歴をどこまで保持すべきか
- 認識軸をどの観測単位で扱えるか
- 深度と時計時間をどのように区別・接続するか
- 通約不能な差分をどの形式で保持するか
- 倫理的停止と破壊的切断をどう区別するか
- 責任の委任と責任の消去をどう区別するか
- 反証可能性を確保しながら、測定不能な問いをどう切り捨てずに扱うか
- 公開体系と非公開中核の境界をどう更新するか

これらは、体系の欠陥として隠すものではない。

次の研究、批判、応用、再照合を受け取るためのOpen Markerとして保持する。

---

# English Commensurated Version

> The Japanese line **「事象は境界で起きている。主観でも客観でもなく、それらが混ざり合うところで。」** is the human-authoritative v5 opening line. Its final English commensuration remains intentionally open.

## 0. How to Read This Roadmap

This roadmap does not present Scientific Ontology as a linear project moving toward final completion.

The research movement of Scientific Ontology descends toward deeper conditions in search of grounds and, by doing so, expands the surface on which concepts can be publicly described, compared, implemented, and re-collated.

Moving deeper does not mean abandoning surface-level reality.

By examining the conditions under which boundaries, history, cognition, communication, and ethics arise, the project gains a higher-resolution language for organizations, AI, institutions, social design, and peace.

This roadmap calls that movement **research dynamics**.

> Research dynamics is the movement through which deeper inquiry into the conditions of cognition expands the surface available for description, comparison, implementation, and re-collation.

Each Stage establishes a public basis without closing the preceding stages as complete.

Stages A through C have reached publicly usable forms, but they remain open to revision. New documents, counterexamples, applications, commensuration residuals, and external criticism may return upstream and revise their definitions, boundaries, and structure.

---

## 1. Basic Research Movement

```text
High-depth and highly compressed roots
AMP Core / ITS / HFC
        ↓
Movement toward observational conditions and boundaries
Boundary Realism
Boundary Epistemological Critique
        ↓
Formation of cognitive direction
Entropy-Attributed Difference
Cognitive Axis Formation
        ↓
Operation across distinct cognitive forms
Optional Axiom Modules
Core Invariant / Operational Drift
        ↓
Purpose and research circulation
Truth Management
Boundary PDCA / Boundary CA
        ↓
Implementation in communication and organizations
Cognitive Dynamics
Ports / Responsibility Boundaries
        ↓
Ethical and social specifications
AI Adoption
Specification for Peace
        ↓
Implementation results, residuals, and objections
        ↓
Return to upstream documents and re-collation
```

Since v4.2.0, public research has moved away from presenting AMP Core, ITS, or HFC at their most compressed explanatory resolution and toward contact, difference, boundary, history, residuals, and return paths, where observational and falsification conditions can be stated more clearly.

v4.3.0 continues that movement by connecting critique, formation, and operation of boundary cognition and extending them into communication, organizations, ethics, and social specifications.

---

## 2. Current Position

v4.3.0 established the public basis of Stage C, and v5.0.0 opened Stage D. **v5.1.0 was published on 2026-09-18, and v5.1.1 was published on 2026-10-26.** The previous published edition is **v5.2.0 (2026-11-28)**, with version-specific Zenodo DOI **10.5281/zenodo.24562272**. This edition is **v5.2.1**, with assigned version-specific DOI [10.5281/zenodo.25707431](https://doi.org/10.5281/zenodo.25707431). Publication state and date are recorded in [Release Notes](RELEASE_NOTES.md).

- **v5.0.0:** opened Stage D through the Operational Outline, Language/Meaning/Communication Phase Studies, literature, consent boundary, and the DSSI research surface.
- **v5.1.0:** aligned SO Reflexive Philosophical Research, historical attestation, judgment transparency, public/private source boundaries, document contracts and Navigator, *Correctness, Individuality, Absence, and Cut*, the functional boundary of 04–07, and the external-exposure role of 07; it established a public foothold for preserving correction, scope restriction, and unresolved residuals with return paths.
- **v5.1.1:** retains the v5.1.0 question of what to bring back, revise, and leave unresolved after boundary contact, and adds a subtheme: approach correctness from both sides, through deduction from metaphysics and engineering under concrete finite conditions. It separates authorial stance and active Return as a public meta statement; distinguishes adjudication from audit and adds topology-aware re-adjudication conditions to the correctness model; consolidates formation sources, generative metaphysics, historical computation, physics-adjacent research, and Engineering Research on Correctness under `Metaphysical_Approach`; exposes the paired Applied Metaphysics System Overview only as a non-canonical v6 transition preview; expands English commensuration; and introduces an experimental deterministic repository machine-audit lane.
- **v5.2.0:** makes the generative and analytical routes in layer 01 explicit through the generative record, commentary, overview, formation histories, proposition-system alpha/beta audit, and their contact surface in Japanese and English. The EU institutional comparison is an independent research note in layer 05. Headerless documents are early adopters of manifest-owned metadata on the way to v6.
- **v5.2.1:** adds the bilingual Three Audits introduction and fourth edition of Number and Nature to Overview as cross-cutting methodological and foundational research.
- **Axis-invariant correctness criterion:** the working hypothesis surfaced during the v5.1.0 final audit remains unresolved. The topology/adjudication/audit work in v5.1.1 neither proves nor refutes it automatically.
- **v5.x:** continues to add research, implementation, external collation, and returns into upstream concepts.

The key movement in v5.1.1 is to **approach correctness from both the metaphysical and engineering directions**. AMP/ITS/Gödel formation materials are re-examined not as superior evidence for current public owners, but as formation provenance for asking what completeness, incompleteness, Absence, Cut, logical formation, and self-reference require of correctness. Finite-resource inquiry, adjudication, audit, and implementation provide the engineering direction by turning those requirements into operational and inspectable conditions. These directions are collated without collapsing the authority of formation sources, canonical owners, research hypotheses, audit theory, or implementation results. `Metaphysical_Approach` is a Research Notes surface for testing what may later return to canonical reconstruction; it does not pre-establish a v6 canon.

The machine-audit lane is likewise not a machine truth judge. It classifies existing checker observations into public format, repository structure, semantic review, and operational integrity, then maps only declared audit-eligible surfaces into candidate findings. **Finding != Verdict** is fixed as a boundary, there is no automatic canonical writeback, and unsupported detectors remain explicitly unsupported. This lane is a lower-layer implementation preceding broader Repository-wide alpha/beta audit execution; it is not itself the alpha/beta audit, and **no Repository-wide alpha/beta audit had been executed as of the v5.1.1 release**.

v5.1.1 was published on **2026-10-26** with version-specific Zenodo DOI **10.5281/zenodo.23658812**. The manifest/read-model pipeline regenerates cleanly and the published v5.1.1 edition contained **183 public documents / 62 Japanese-English pair families**. The v5.1.0 values of **157 / 49** remain historical facts for the previous release.

The v5 series anchor remains:

> **Events happen at boundaries. Neither simply subjective nor simply objective, but where different modes of description come into contact.**

The DSSI application is not bundled into the SO repository. The DSSI Core A lineage has an externally released `ConnectBits v0.5.0 Public Preview`, and SO keeps a return path from its research note and implementation boundary to that artifact. Implementation results may return as evidence about observation limits, privacy, reversibility, display viscosity, and responsibility return, but they do not automatically become empirical proof of SO.

### v5.2.0: achievements and return paths toward v6

- **Analysis:** the [proposition-system alpha/beta audit](01_Sat_Truth/Transcendental_Analysis/Proposition_System_Alpha_Beta_Audit_Computation_and_Reading.en.md) uses 607 items from all thirteen books of the *Elements*, with cut/invalidation operations on 465 propositions, admitted-path count H, and distinct reachable destinations X. C1/C2 are hypothetical external-connection conditions, not measured explorer performance. Alternative proofs and repository-wide alpha/beta audit remain separate tasks; gamma and retention versus re-derivation costs remain research questions.
- **Generation:** the [Applied Metaphysics System](01_Sat_Truth/Transcendent_Source/Applied_Metaphysics_System_Generative_Record.en.md) leaves Axiom I blank and follows differentiation, relations, structures, and observation from Axiom II. Publication of the theorem sequence does not establish formal derivation or empirical validation of all theorems, or identity with the Four Axioms of Existence. Formation-history decisions remain distinct from current claim review.
- **Contact:** [Between Analysis and Generation](01_Sat_Truth/Between_Analysis_and_Generation.en.md) juxtaposes tracing support backward and following generation forward. Subsequent work connects finite inquiry, the establishment of explanations, and changes in judgment to the formation, communication, habits, and re-formation of natural and artificial intelligence.
- **Society:** the [EU institutional comparison](05_Research_Notes/Social_Boundary_Notes/From_Communication_to_Structural_Change_EU_Institutions_and_Lock_Dismantling_Costs.en.md) examines interfaces among reception, recognition, review, structural change, and resource recovery. Early invalidation detection, local release, and reduction of lock-dismantling costs are hypotheses to test, not proof of institutional effectiveness or policy superiority.

The v5.2.0 public inventory recorded 203 documents and 74 Japanese-English pair families. For v6, review of concept ownership, explanatory bases, and foundational descriptions is accompanied by consolidation of document metadata into the manifest. Existing headers are retained in this edition; headerless documents constitute early migration. Neither theoretical re-foundation nor implementation completion dates are settled here.

### v5.2.1: foundational research for the next research cycle

Retain the analytical, generative, and institutional-comparison research of v5.2.0 and place two cross-cutting works in Overview.

- [Introduction to the Three Audits](00_Overview/Introduction_to_the_Three_Audits.en.md): qualitative use of α, β, and γ; the document-registration cycle and δ; the distinction between withholding resources and eliminating a structure; functions gained or lost through contact; and compression of individuality by evaluation. Re-extracting α through β and γ and establishing conditions for quantification remain research tasks.
- [Number and Nature — A History of Unearthing Relations](00_Overview/Number_and_Nature.en.md) (fourth edition): research on the establishment and differentiation of relations, operations, law and technique, and commensuration through the two routes of geometry and arithmetic and their contact. It is both a mathematical foothold for the Three Audits and an independent foundational work. Future research may use it to unearth a language through which different research domains can meet without losing their distinctive structures.

Both works are included in Japanese and English, bringing the generated catalog to 207 documents and 76 Japanese-English pair families. Mathematical correspondence does not establish natural formation. The existing alpha/beta computation, exploratory gamma prototype, and definition ownership are retained. General formalization of the Three Audits, collation with natural and artificial intelligence, and contact with scientific knowledge remain further research. The new v6 architecture and its public boundary are not settled in this edition; Overview is a cross-cutting reading entrance in the present structure, not a permanent v6 classification.

## 3. Stage A — Public Foundation

### Guiding question

> How can the project preserve theoretical force while remaining publicly communicable, commensurable, and open to criticism?

### Public basis established

- Japanese authoritative texts and English commensurations
- publication layers and Public profiles
- Claim strength, Evidence strength, and Uncertainty
- non-claim boundaries
- terminology-collision management
- concept ownership and conceptual lineage
- citation, release, and archival practices
- public-format registry
- machine-readable document relations
- public checker

### Incompleteness and return paths

Stage A does not fix the publication architecture permanently. New commensuration residuals, terminology collisions, ownership changes, public misreadings, and checker failures return to the Policy, Glossary, Term Collision Registry, manifest, and format registry.

---

## 4. Stage B — Boundary, History, and Meaning Foundations

### Guiding question

> Without claiming final possession of existence, what can be treated publicly as reality, observation, meaning, and ethics?

### Public basis established

- Four Axioms of Existence
- boundary and contact
- history and history-fields
- meaning loops
- return and downstream conditions
- residuals and residues
- provisional and false closure
- History-Field Communication
- History-Field Topology
- intrinsic time
- logical-depth axis
- boundary ethics

### Incompleteness and return paths

Stage B does not establish a final vocabulary. Differences generated in physics-adjacent research, AI, social applications, literary readings, and organizational implementation return upstream for re-collation.

---

## 5. Stage C — Boundary Cognition and Research Dynamics

Stage C reached a publicly articulated basis across v4.2.0 and v4.3.0. This does not mean that the theory of boundary cognition is complete. It means that critique, formation, operation, and ethical implementation can now be described as one research movement with explicit return paths.

### C1. Critique of Boundary Cognition

**Question:** What does cognition presuppose, what does it abstract away, and which residuals does it make invisible?

Established elements include Boundary Realism, Boundary Epistemological Critique, observational-condition inquiry, residual and closure vocabulary, movement toward boundary-level description, and public controls for physics-adjacent terms.

### C2. Formation of Boundary Cognition

**Question:** How does contact with difference form a particular direction of cognition?

Established elements include entropy-attributed difference, attention and abstraction dynamics, cognitive-axis formation, stabilization and transformation, valuation and backgrounding, and history-dependent processing load.

### C3. Operation of Boundary Cognition

**Question:** How can distinct cognitive forms be compared, commensurated, suspended, and connected without forced identity or severance?

Established elements include Optional Axiom Modules, Core Invariants, Operational Drift, conditional connection, commensuration residuals, and comparability across worldviews.

### C4. Research Dynamics and Ethically Driven Implementation

**Question:** How can increased cognitive resolution be carried into purpose, communication, organizations, AI, and social specifications?

Established elements include First Purpose, Truth Management, Boundary PDCA / Boundary CA, seamless cognition and operational discretization, compression of existence phases, port allocation, boundary diplomacy, organizational and responsibility boundaries, stop and reopening conditions, AI adoption as social-boundary design, and peace as protocol and specification.

In v4.3.0, ethics is not an application external to theory. The need to make contact without destruction, stop without total severance, and operate across different cognitive forms without forced identity raised the descriptive resolution of cognition, communication, and organization.

In this sense, the research dynamics of v4.3.0 was ethically driven.

### Incompleteness and return paths

Stage C still lacks stable observational units for cognitive axes, explicit failure conditions for commensuration and Boundary CA, operational records for port-generated exclusion and residue, and tested protocols for returning application findings to Layers 01, 02, and 03.

---

## 6. Stage D — Boundary Events, Operational Generalization, and Return

### Guiding question

> Where can the framework be carried, what does that contact expose, and how can failure or residuals return upstream without being erased?

Stage D is the primary working surface of the v5 series.

Its purpose is not to distribute completed concepts. Concepts are moved into other domains so that their useful visibility, blind spots, failure conditions, and downstream costs can be observed.

Primary directions include:

- the Scientific Ontology Operational Outline as a high-level operational orientation;
- Language, Meaning, and Communication Phase Studies as a living-canonical cross-cutting research line;
- literary worldmaking and compressed experience;
- consent boundaries and sentence/bit asymmetry;
- AI proposition processing, false extension, and closure;
- DSSI research on observation, judgment, sovereignty, and responsibility return;
- accounting, institutional design, education, regulation, and adjustment;
- explicit falsification, failure, observation, and return conditions.

Public updates should preserve revision history and intake decisions. Returns from readers, applications, AI experiments, literature, institutions, or SOLite may be considered continuously, but none are automatically imported into the canonical research line.

The DSSI application is not bundled into the SO repository. The DSSI Core A lineage has an externally released `ConnectBits v0.5.0 Public Preview`, and SO keeps a return path from its research note and implementation boundary to that artifact. Implementation results may return as evidence about observation limits, privacy, reversibility, display viscosity, and responsibility return, but they do not automatically become empirical proof of SO.

### Functional Boundaries of 04–07

Stage D does not treat Layers 04–07 as an ordering of maturity or claim strength. They are distinguished by what a document does in relation to the 01–03 archetype.

- `05_Research_Notes`: critique and extension of 01–03 from within the shared grammar, retaining hypotheses, correspondences, and unresolved residuals for further research.
- `04_Applications`: spinout of 01–03, and where useful 05, into psychology, economics, politics, AI, institutions, design, and related practice, with residuals returning from use.
- `06_Visual_Materials`: rendering of 01–05 into another perceptual form, returning what the compression preserved or lost to source texts.
- `07_Creative_Offshoots`: exposure of especially 01–03 outside the shared grammar, distinguishing incomprehension, failed commensuration, premise conflict, objections, candidate refutations, and limits of application.

This distinction does not claim that every current file is already placed perfectly. v5.1 fixes the role boundary; large-scale migration among 04 / 05 / 06 / 07 is deferred to a separate placement audit.

Residuals from 07 do not rewrite 01–03 by themselves. Those that can be reformulated as research propositions within the shared grammar return to 05; implementation or institutional residuals return to 04; rendering problems return to 06; and issues capable of changing a definition return to the relevant concept owner.

---

## 7. Stage E — Empirical and Cross-Domain Collation

### Guiding question

> How can external research, implementation results, counterexamples, and criticism be received without closing the framework against them?

Directions include comparison with established disciplines, empirical collation, case studies, returns from social implementation, separation of quantifiable and non-quantifiable regions, preservation of failures and objections, and revision of public concept-owner documents.

Stage E requires not only implementable concepts but functioning routes through which failure, falsification, objections, and external data can return to authoritative texts.

---

## 8. Versions and Research Stages

| Version | Primary stage | Central contribution |
|---|---|---|
| v2.x | Stage A-B | Public structure and foundations of boundary, history, and meaning |
| v3.x | Stage B | Applications, Research Notes, AI personality, and meaning return |
| v4.0-v4.1 | Stage B-C | Public-system refinement, history-fields, logical depth, and AI adoption |
| v4.2.0 | Stage C1 | Boundary Realism, Boundary Epistemological Critique, Physics Correspondence Policy, and claim-strength governance |
| v4.3.0 | Stage C2-C4 | Cognitive formation, cognitive operation, research dynamics, and organizational, ethical, and peace specifications |
| v5.0.0 | Stage D opening | Operational Outline, Language/Meaning/Communication Phase Studies, literature, consent boundary, DSSI research, and living-canonical return structures |
| v5.1.0 | Stage D / reflexive audit and external exposure | Aligns SO Reflexive Philosophical Research, historical attestation, judgment transparency, public/private source boundaries, document contracts and Navigator, *Correctness, Individuality, Absence, and Cut*, the 04–07 functional boundary, and the external-exposure role of Creative Offshoots; establishes the public foothold for self-audit and boundary operation |
| v5.1.1 | Stage D / metaphysical research and audit convergence | Fixes authorial stance and active Return, adjudication/audit separation, topology-aware correctness, the Metaphysical Approach research reorganization, expanded English commensuration, and an experimental Repository machine-audit lane with Finding != Verdict in the Public Edition |
| v5.2.0 | Stage D / analysis and generation | Generative record and formation histories, Euclid alpha/beta computation, contact between the two routes, EU institutional comparison, English commensuration, and early manifest migration |
| v5.2.1 | Stage D / foundational research and audit methodology | Qualitative Three Audits and Number and Nature, fourth edition, in bilingual Overview documents |
| v5.x | Stage D-E | Implementation, generalization, external collation, falsification conditions, applications, accounting, and AI comparison |
| v6 candidate | Structural transition | Considered when the explanatory base, core invariants, or concept-ownership structure itself requires reorganization |

This table does not lock each version into one Stage. Later releases may revise earlier stages, and every Stage remains open to re-collation through counterexamples, application, commensuration, and public review.

---

## 9. Open Questions Retained Across Stages

Scientific Ontology does not treat the following questions as complete:

- where boundaries should be drawn;
- what counts as an individual or organizational unit;
- how much history should be retained;
- what observational unit can represent a cognitive axis;
- how logical depth relates to clock time;
- how non-commensurable differences should be retained;
- how ethical stopping differs from destructive severance;
- how delegation differs from erasure of responsibility;
- how falsifiability can be increased without discarding questions that resist measurement; and
- how the boundary between the public system and the private core should be revised.

These are retained as Open Markers for future research, criticism, application, and re-collation.
