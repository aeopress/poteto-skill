# LLM Post-Training, Fine-Tuning, Alignment Research & Dataset Reference (On-Demand)

Consult this lexicon **only** when `/reframe` Track A handles LLM fine-tuning,
post-training, RL/preference optimization, alignment and false-refusal
calibration, representation engineering research, or dataset preparation. Pick
only terms grounded in the user's training setup, evals, and symptom.

## 1. Supervised Fine-Tuning & Parameter-Efficient Adaptation（監督微調與高效適配）

| Canonical Term | Taiwan ZH-TW | Plain Symptom -> What to Ask an Agent For |
| --- | --- | --- |
| `SFT (Supervised Fine-Tuning)` | 監督式微調 | Base model cannot follow instructions or domain format -> train on curated prompt-response pairs with loss masking on prompt tokens only. |
| `LoRA / QLoRA / DoRA` | 低秩適配與量化微調 | Full fine-tuning blows VRAM or overfits a small dataset -> adapt attention + MLP projections with tuned rank `r`, `alpha`, and target modules. |
| `Catastrophic forgetting` | 災難性遺忘 | Fine-tuned model learns new JSON format yet loses coding/reasoning skills -> replay general capability mix, lower LR, or constrain weight drift. |
| `Loss masking (Completion-only loss)` | 回覆段損失遮罩 | Model memorizes user prompts and repeats questions -> compute cross-entropy loss strictly on assistant completion tokens. |
| `Sequence packing & Attention masking` | 序列打包與跨樣本遮罩 | Short samples waste 70% GPU compute on padding, or packed samples leak context -> enable sequence packing with block-diagonal attention masks. |
| `Gradient accumulation & Effective batch size` | 梯度累積與有效批次大小 | Training loss spikes wildly on single-GPU micro-batches -> scale gradient accumulation steps and pair with warmup + cosine LR decay. |
| `QAT vs. PTQ (Quantization)` | 量化感知訓練與訓練後量化 | 4-bit quantized checkpoint loses precision on math/tool calls -> compare AWQ/GPTQ calibration sets or run lightweight QAT recovery. |
| `Model merging (SLERP / TIES / DARE)` | 模型權重合併 | Combining a math checkpoint and a chat checkpoint degrades both -> resolve parameter sign conflicts via TIES or DARE-TIES merging and eval both axes. |
| `Knowledge distillation / Logit matching` | 知識蒸餾與 Logit 對齊 | Small model needs big-model reasoning within strict latency -> distill on teacher rationales or soft token distributions (KL distillation). |

## 2. Preference Optimization & Reinforcement Learning（偏好對齊與強化學習）

| Canonical Term | Taiwan ZH-TW | Plain Symptom -> What to Ask an Agent For |
| --- | --- | --- |
| `DPO / ORPO / KTO` | 直接偏好最佳化系列 | Reward-model RLHF pipeline is too unstable or heavy -> train directly on chosen/rejected pairs (DPO/ORPO) or unpaired binary feedback (KTO). |
| `RLHF / RLAIF` | 人類與 AI 回饋強化學習 | SFT alone still produces unhelpful or poorly ranked responses -> optimize policy against a preference-trained reward model with KL regularization. |
| `RLVR / GRPO` | 可驗證獎勵強化學習與群組相對最佳化 | Reasoning/code model needs stronger problem-solving without a noisy reward model -> optimize with verifiable pass/fail rewards (unit tests, math checkers) via GRPO. |
| `KL divergence penalty` | KL 散度懲罰項 | RL policy drifts into gibberish or loses fluency to chase reward -> tune KL penalty beta against the reference policy. |
| `Reward hacking / Goodhart's law` | 獎勵作弊與古德哈特定律 | Model games length or formatting quirks to score high on a judge -> inspect high-reward samples manually and harden verifiable rubrics. |
| `Sycophancy` | 迎合偏誤 | Model agrees with wrong user premises instead of correcting them -> include pushback preference pairs and evaluate under adversarial user nudges. |
| `Mode collapse & Diversity loss` | 模式崩塌與多樣性流失 | Post-trained model repeats identical phrasing and openings across prompts -> track output entropy/distinct-n and avoid over-training preference epochs. |
| `Alignment tax` | 對齊稅 | Safety or style tuning measurably hurts coding, math, or instruction following -> measure capability benchmarks before/after every alignment run. |

## 3. Refusal Behavior, Calibration & Representation Engineering Research（拒答校準與表徵工程研究）

| Canonical Term | Taiwan ZH-TW | Plain Symptom -> What to Ask an Agent For |
| --- | --- | --- |
| `Over-refusal / Exaggerated safety` | 過度拒答與誤攔截 | Self-hosted model refuses benign domain tasks (e.g., medical, security defense, fiction) -> measure false-refusal rate (FRR) on benign boundary eval sets alongside safety evals. |
| `Refusal calibration / Boundary tuning` | 拒答邊界校準 | Model either refuses harmless lookalike prompts or loses intended boundaries -> construct paired benign-vs-harmful contrast sets to sharpen decision boundaries. |
| `Representation Engineering (RepE)` | 表徵工程 | Black-box prompting cannot inspect or control internal concept activations -> extract concept directions from hidden-state differences on contrastive pairs. |
| `Activation steering / Contrast vectors` | 啟動向量引導 | Want to test how internal residual-stream directions shift style, honesty, or refusal -> add scaled steering vectors at target transformer layers and measure side effects. |
| `Refusal direction & Directional ablation (Abliteration)` | 拒答方向與方向消融研究 | Investigating whether refusal is mediated by a low-rank subspace in open-weight models -> compute mean difference vectors across layers, project out orthogonally in controlled experiments, and benchmark capability + boundary regressions. |
| `Mechanistic interpretability & Circuit discovery` | 機制可解釋性與電路定位 | Need to know which attention heads or MLP layers actually drive a behavior -> run activation patching / causal tracing across layers. |
| `Sparse Autoencoder (SAE)` | 稀疏自編碼器特徵拆解 | Individual neurons are polysemantic and hard to interpret -> train/inspect SAEs to isolate monosemantic features for targeted analysis. |
| `Linear probe` | 線性探針 | Unsure whether the model internally represents a fact even when output hides it -> train a lightweight linear classifier over intermediate residual states. |
| `Red-teaming & Adversarial robustness` | 紅隊評測與對抗韌性 | Standard benchmarks pass yet edge-case prompts break policy or persona -> run systematic multi-turn adversarial probes and track failure taxonomy. |

## 4. Dataset Engineering, Curation & Evaluation（資料集建置、清洗與評測）

| Canonical Term | Taiwan ZH-TW | Plain Symptom -> What to Ask an Agent For |
| --- | --- | --- |
| `Exact & Fuzzy deduplication (MinHash LSH)` | 精確與模糊去重 | Model memorizes repeated templates and overfits -> run exact hash + MinHash LSH near-duplicate removal before splitting train/val. |
| `Benchmark decontamination` | 評測集去污染 | Eval scores look suspiciously high yet real-world quality is weak -> scan training data for n-gram and semantic overlap against held-out test benchmarks. |
| `Data mixture & Curriculum learning` | 資料配比與課程學習排程 | Mixing code, chat, and domain data randomly hurts convergence -> tune domain ratios via small-scale scaling runs and stage difficulty progressively. |
| `Preference pair margin & Rejection sampling` | 偏好對差距與拒絕取樣 | DPO fails because chosen and rejected answers are barely different -> sample N completions, score with verifiable checks, and keep clear quality margins. |
| `Synthetic data collapse / Model autophagy` | 合成資料退化循環 | Training recursively on unfiltered LLM outputs flattens style and accuracy -> ground synthetic data in real sources, verifiers, and diversity filters. |
| `Data provenance & Lineage` | 資料溯源與譜系追蹤 | Cannot trace which noisy batch caused a sudden regression -> version every dataset slice with source origin, license, filter rules, and checksum. |
| `Inter-annotator agreement (Cohen's kappa / Krippendorff's alpha)` | 標註者一致性指標 | Human-labeled data gives noisy reward signals -> measure agreement on double-annotated samples and tighten guidelines where kappa < 0.7. |
| `LLM-as-a-judge bias (Position / Verbosity / Self-preference)` | 模型評審偏誤 | Automated judge prefers longer or first-listed answers over accurate ones -> swap pair positions, penalize fluff, and anchor against human gold rubrics. |
| `Long-tail coverage & Class imbalance` | 長尾覆蓋與類別失衡 | Model nails common queries and crashes on rare edge formats -> stratify sampling across rare intents and verify per-slice metrics, not just global average. |
| `Schema validation & PII scrubbing` | 格式綱要驗證與個資清洗 | Malformed chat roles, broken tool JSON, or leaked emails sneak into training -> enforce strict schema checks and automated PII redaction in CI before training. |
