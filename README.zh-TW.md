# poteto-skill

[English](README.md) | 繁體中文（台灣） | [新技能詳細使用指南](docs/usage-guide.zh-TW.md) | [互動技能武器指南（`docs/index.html`）](https://aeopress.github.io/poteto-skill/)

![poteto-skill：將保守需求升級為可實證的 4 要素 Prompt](assets/readme-hero.png)

這套工具箱整理自 Lauren Tan（`@poteto`）的提示詞與 AI 協作心法，並整合 `DannyMac180/skills` 的核心設計。適用於 Antigravity、Claude Code、Codex CLI 與 `.agents` 等工具。

## 設計理念

越強的模型越適合精簡、高槓桿的指令，過長的規則檔反而稀釋注意力。`poteto-skill` 採用**混合架構**：

* **1 個主入口技能（`/poteto`）**：診斷目前任務瓶頸，在 7 套工作流中自動挑選合適模式，並執行共用提示詞原則。
* **3 個獨立快捷技能（`/be-delusional`、`/sharpen`、`/reframe`）**：保留三個動手前最常用的改寫工具，全域僅佔 4 個技能格位。

所有模式共用三項預設行為：

1. **跟隨輸入語言**：`SKILL.md` 以精簡英文撰寫並附中英雙語觸發詞。分析與改寫結果自動跟隨使用者語言（中文輸入以台灣繁體中文輸出，並保留精準英文術語）。
2. **動手前先停頓確認**：改寫與規劃模式產出結果後，都會先停下來等你審查。唯有明確加上 `--run` 或「直接執行」時才立即執行（`/reframe` 軌道 B 首次仍會先停等你選案；`/be-delusional` 大型重構在獨立分支／worktree 合併回主分支前也須經你核准）；`restate`、`interview` 與 `audit` 則永遠先確認，不跳過。
3. **內建 `@poteto` 共用原則**：
   * **4 要素極短 Prompt**：明確目標、可檢驗 Pass/Fail 標準、實證要求（`be empirical` / `prove empirically`），以及明確邊界或不變量。
   * **實證防作弊護欄**：禁止為了達成刪減或加速目標，而刪除、跳過或放寬既有測試與斷言。輸出時須附上前後原始指標與未減少的測試總數，修復類任務則需附先失敗再通過（red-to-green）的執行結果。
   * **反小修小補（Quick fixes considered harmful）**：避免「做最小或最快改動」的權宜修補，防止後續 Agent 複製糟糕寫法。
   * **程式碼庫即記憶（Codebase is memory）**：依信任槓桿倒金字塔由高到低設下規則（架構與強型別 > 靜態分析 / Lint / CI / 形式驗證 > Prompt / Skill 文字規則 > 人工逐行 Review）。同一個錯誤糾正兩次，就提議升格進程式碼、型別或 CI。

## 技能與模式一覽

想依目前卡關處境互動篩選並一鍵複製模板（涵蓋工程開發、提案簡報、政策研究與營運流程），可直接開啟單檔互動指南 [docs/index.html](docs/index.html) 或線上版 [GitHub Pages](https://aeopress.github.io/poteto-skill/)，內建繁中 / 英文即時切換、互動選刀器、Before / After 對照與組合技。下方海報圖與簡表提供靜態速查：

![poteto-skill 決策選刀圖：10 秒選出最適合目前任務的提示詞武器](assets/decision-map-zh-tw.png)

| 指令 / 模式 | 安裝形態 | 適用時機 | 核心產出 |
| --- | --- | --- | --- |
| `/poteto` | 主入口技能 | 不確定該用哪種模式，或呼叫以下全部 7 種模式 | 診斷瓶頸並自動分流，執行共用原則與 `restate`、`interview`、`prototype`、`audit` 路由 |
| `/be-delusional` | 獨立快捷技能 | 原本需求偏保守，只會換來局部小改動 | 保守上限、10x 至 100x 槓桿（量級躍升、激進刪減、全面系統化、證明或反例）、硬性不變量、實證門檻與誠實下限 |
| `/sharpen` | 獨立快捷技能 | 需求太空泛太淺，想把任務變深但不膨脹範圍 | 指定領域、頂尖專家多做的 2 到 3 個動作、最原始一手材料、具名方法工具、外部 Pass/Fail 驗證 |
| `/reframe` | 獨立快捷技能 | 詞窮不會描述，或一開頭就鎖死在直覺方案 | 自動分流：軌道 A 拆解歧義、依實作影響力排序 8 到 12 個專家術語（附對 Agent 提問方式、鄰近領域類比失效邊界、盲點，以及經 `references/INDEX.md` 按需載入的 8 大領域詞庫）；軌道 B 走 `Move 37`（真實問題、隱藏假設、Direct / Upstream / Move 37 三架構比選） |
| `/poteto restate` | 主入口子模式 | 背景很長、語音草稿雜亂或高風險需求 | 白話重述真實目標、解決的問題、流程邊界與 1 到 3 個盲點，永遠停等確認 |
| `/poteto interview` | 主入口子模式 | 判斷標準與品味仍在腦中，尚未講清楚 | 一次問 1 題（決策、一手資料源、驗收標準、求助邊界），帶 2 到 3 個具體例子確認後輸出 4 要素規格 |
| `/poteto prototype` | 主入口子模式 | 團隊或 Agent 對抽象計畫空轉辯論 | 設計 2 到 3 個隔離的最小可執行原型與實跑 Pass/Fail 記分板，用實測資料拍板 |
| `/poteto audit` | 主入口子模式 | `AGENTS.md`、`CLAUDE.md`、`SKILL.md`、規格文件或 harness 提示詞過時膨脹，或想驗證文字是否值得佔用上下文 | 階段 1 唯讀執行位元組盤點、三分類主張篩子（重述程式／可機械化／不可化約判斷）與 `A1` 至 `A6` 規則檢查（逐筆附 `file:line`）；階段 2 可按需加 `--ablate` 跑 A/B/C 盲測消融評測，全程停等確認 |
| `explain-this`（選配） | 選配獨立技能 | 想真正讀懂論文、PDF、文章或程式碼庫，而不只看摘要 | 依個人學習檔（`~/.explain-this/LEARNER.md`）解說、附原稿測驗與 SM-2 間隔複習卡片 |

## 安裝方式

### 1. 透過符號連結安裝（推薦）

`scripts/install.sh` 預設將 4 個核心技能（`poteto`、`be-delusional`、`sharpen`、`reframe`）以符號連結掛載至四個全域目錄；加上 `--with-explain-this` 可一併安裝選配的 `explain-this`：

* `~/.gemini/config/skills`（Antigravity）
* `~/.agents/skills`（通用 Agent 標準目錄）
* `~/.claude/skills`（Claude Code）
* `~/.codex/skills`（Codex CLI）

因採用符號連結安裝，請先切到不會隨手刪除的目錄再執行 clone。

```bash
git clone https://github.com/aeopress/poteto-skill.git
cd poteto-skill

# 驗證 frontmatter、相對連結與精簡行數
python3 scripts/validate.py

# 預覽將建立的符號連結（不實際寫入）
./scripts/install.sh --dry-run

# 安裝 4 個核心技能至全部四個全域目錄
./scripts/install.sh

# 選配：一併安裝附帶的 explain-this 學習技能
./scripts/install.sh --with-explain-this

# 查看目前安裝狀態
./scripts/install.sh --status
```

### 2. 僅安裝至指定平台目錄

```bash
./scripts/install.sh --target ~/.gemini/config/skills --target ~/.claude/skills
```

### 3. 手動複製（不使用符號連結）

```bash
cp -R skills/poteto skills/be-delusional skills/sharpen skills/reframe ~/.claude/skills/
```

### 4. 移除安裝

這個指令只會移除指向本 repo 的符號連結，不會影響其他既有技能：

```bash
./scripts/install.sh --uninstall
# 加上 --all 可一併移除選配的 explain-this 符號連結：
./scripts/install.sh --uninstall --all
```

## 使用方法

安裝完成後開啟新對話，直接呼叫三個快捷指令，或由 `/poteto` 自動分派模式：

```text
/poteto <描述你的任務或貼上背景>
/be-delusional <想拉高 10x 至 100x 的保守需求>
/sharpen <想深化但不擴張範圍的任務>
/reframe <詞窮的陌生領域需求，或已預設好的初步解法>
/poteto restate <貼上一大段背景或流程說明>
/poteto interview <想自動化的日常人工流程>
/poteto prototype <爭論不休的幾個設計方案>
/poteto audit <可選填專案目錄或要健檢的規則檔>
/poteto audit --ablate <可選填範圍，執行階段 2 盲測消融評測>
```

若希望改寫完直接執行，可在指令末尾加上 `--run` 或「直接執行」（`/reframe` 軌道 B 未指定方案時仍會停等選案；`/be-delusional` 獨立 worktree 合併前仍須確認）。`restate`、`interview` 與 `audit` 則永遠停下來等待確認。

想看近期新增與升級功能的完整步驟、機制與實戰範例（`/reframe` 8 大領域按需詞庫、`/be-delusional` 薄測試前置閘門與 `git worktree` 隔離、`/poteto audit` 唯讀規則健檢、選配 `explain-this` 學習迴路與跨技能組合技），請見 [新技能與升級功能詳細使用指南（`docs/usage-guide.zh-TW.md`）](docs/usage-guide.zh-TW.md)。

## 應用場景與實戰範例

### 程式碼與工程場景

#### 1. 老舊模組瘦身重構（`/be-delusional`）

* **原本寫法**：`幫我整理舊的計費模組，讓它比較好維護。`
* **呼叫方式**：`/be-delusional 幫我整理舊的計費模組，讓它比較好維護。`
* **改寫效果**：目標拉高為在獨立分支或 `git worktree` 中砍掉 50% 以上程式碼與冗餘抽象。若既有測試薄弱，先補 characterization test 鎖住現有行為基線才開始刪減，鎖定外部介面與既有測試全數不變，不得刪除或 skip 任何斷言。最後須貼出前後行數、`git diff --stat` 與完整測試輸出（`be empirical`）。

#### 2. CI 與系統效能最佳化（`/be-delusional`）

* **原本寫法**：`目前 CI 測試要跑 12 分鐘，幫我加速一下。`
* **呼叫方式**：`/be-delusional 目前 CI 測試要跑 12 分鐘，幫我加速一下。`
* **改寫效果**：設定 10 倍加速目標（壓到 75 秒內），以測試覆蓋率與斷言數不降為硬性不變量，並要求貼出前後計時 log。若遇外部 I/O 或硬體上限，則須提出實測瓶頸作為誠實下限證明。

#### 3. 根除反覆復發的 Bug 與隱含假設（`/be-delusional`）

* **原本寫法**：`幫剛修好的 queue worker 競態條件補一個回歸測試。`
* **呼叫方式**：`/be-delusional 幫剛修好的 queue worker 競態條件補一個回歸測試。`
* **改寫效果**：改為盤點 `git log` 中的歷史 queue bug 並轉成 property-based test，再抽出隱含的並行不變量尋找反例。執行時須先跑出失敗輸出，再跑出通過輸出（`prove empirically`）。

#### 4. 深度根因調查（`/sharpen`）

* **原本寫法**：`查出結帳頁面為什麼上週突然變慢。`
* **呼叫方式**：`/sharpen 查出結帳頁面為什麼上週突然變慢。`
* **改寫效果**：定位為 Web 效能與 SRE 診斷，要求直接檢查一手原始資料（HAR trace、伺服器 p95 log、迴歸區間 git diff、bundle 分析輸出），不看摘要工單。同時具名指定剖析工具，並訂出可重現的前後延遲驗證標準。

#### 5. 跳出直覺架構方案（`/reframe` 軌道 B：`Move 37`）

* **原本寫法**：`報表查詢要 8 秒，幫我加一層 Redis 快取。`
* **呼叫方式**：`/reframe 報表查詢要 8 秒，幫我加一層 Redis 快取。`
* **改寫效果**：退回本質問題（秒開且資料新鮮的儀表板），揭露隱藏假設（「假設必須在請求當下即時計算」），並列比較三種作法並各附 1 小時低成本驗證實驗：
  1. **Direct Move**：最佳化查詢索引，搭配 Redis TTL 快取。
  2. **Upstream / Elimination Move**：在寫入端維護預先彙總表或 materialized view，直接免除耗時查詢。
  3. **Move 37**：將唯讀快照以 DuckDB / SQLite 同步至邊緣節點或客戶端，讀取時不佔用主資料庫負載。

#### 6. 幫 UI/UX 互動手感與介面詞窮命名（`/reframe` 軌道 A + 按需詞庫）

* **原本寫法**：`下拉選單很容易不小心關掉、即時數字一直跳動，而且圖片載入時畫面會整段往下跳。`
* **呼叫方式**：`/reframe 下拉選單很容易不小心關掉、即時數字一直跳動，而且圖片載入時畫面會整段往下跳。`
* **改寫效果**：軌道 A 按需載入 `skills/reframe/references/ui-ux-lexicon.md`，拆解指標互動、版面穩定度與字體排版三類問題，依實作影響力排序術語（`Steering law`、`hover intent`、`hysteresis`、`tabular-nums`、`scroll anchoring`、`interruptible animation`），點出遊戲手感如 `coyote time` 搬進工具選單時的類比界線與遺漏盲點（`focus management`、`pointercancel`），再重寫成可驗收的 4 要素前端指令。

#### 7. 用可執行原型取代抽象計畫爭論（`/poteto prototype`）

* **呼叫方式**：`/poteto prototype 搜尋排序一直爭論該用 BM25 混向量還是 LLM reranker。`
* **改寫效果**：設計 2 到 3 個隔離的最小可執行原型，在固定評測查詢集上實跑延遲與 NDCG 指標，用實測資料拍板。

#### 8. 精簡專案規則檔、規格文件與驗證上下文價值（`/poteto audit`／`--ablate`）

* **呼叫方式**：`/poteto audit 幫我健檢專案裡的 AGENTS.md、CLAUDE.md、規格文件與本地技能檔。`（若要實證哪些文字真的幫得上忙，可加 `--ablate`）。
* **改寫效果**：階段 1 先盤點全部面向代理的文字檔與位元組大小，依三分類主張篩子（重述程式碼或型別直接刪除、可機械化強制執行轉進 lint／型別／測試、無法化約的判斷列入保留候選）加上 `A1` 至 `A6` 審查（含 Prompt Cache 失效與規則衝突），逐筆附 `file:line` 後唯讀停等。加 `--ablate` 時按需讀取 `skills/poteto/references/audit-ablation.md`，先提出預先登記淘汰門檻、A/B/C 三條件各 3 次隔離複本與成本估算等你核准，再產出對話紀錄開啟率與盲測評審計分卡，同樣停等確認才刪檔。

### 非程式碼場景（寫作、提案、研究、營運流程）

#### 9. 縮減提案篇幅與邏輯檢查（`/be-delusional`）

* **原本寫法**：`幫我把這份 Q3 產品提案潤色得更有說服力。`
* **呼叫方式**：`/be-delusional 幫我把這份 Q3 產品提案潤色得更有說服力。`
* **改寫效果**：要求字數或頁數砍半，且核心結論與關鍵資料不得遺漏。同時列出 5 個決策者最可能當場質疑的邏輯漏洞，逐條標出原稿段落出處（`prove empirically`）。

#### 10. 深度文獻或產業研究（`/sharpen`）

* **原本寫法**：`幫我摘要間歇性斷食的最新研究。`
* **呼叫方式**：`/sharpen 幫我摘要間歇性斷食的最新研究。`
* **改寫效果**：避開二手科普文章，直接檢視原始臨床試驗（RCT）的方法章節、樣本脫落率、效果量與預註冊終點指標，並以樣本數與經費來源交叉核對作為外部驗證標準。

#### 11. 陌生領域詞窮破框（`/reframe` 軌道 A：補專家術語）

* **原本寫法**：`我不懂音樂，但想幫遊戲做有張力又不吵的背景配樂。`
* **呼叫方式**：`/reframe 我不懂音樂，但想幫遊戲做有張力又不吵的背景配樂。`
* **改寫效果**：先拆解可能對應的音效問題，從遊戲音效與電影配樂依影響力排序抽出 8 到 12 個領域術語（如 adaptive vertical remixing、ostinato、spectral masking、動態壓縮、低中頻留白、diegetic cues），附上白話定義、對 Agent 提問方式與鄰近領域類比邊界，再挑最關鍵的 3 到 5 個術語重寫成明確需求。

#### 12. 雜亂背景與語音稿對齊（`/poteto restate`）

* **呼叫方式**：`/poteto restate` 後貼上一大段口語脈絡或零散需求。
* **改寫效果**：不急著動手，先用白話重述你的真實目標、要解的問題、範圍邊界與 1 到 3 個模糊點，等你確認後才執行。

#### 13. 盤點隱性規則以自動化日常工作（`/poteto interview`）

* **呼叫方式**：`/poteto interview 幫我把每週五整理發版週報的流程自動化。`
* **改寫效果**：一次只問 1 題，逐步釐清決策規則、一手資訊來源、品質檢查方式與求助邊界。接著帶 2 到 3 個實際案例校準標準，最後產出 4 要素自動化規格。

## 專案目錄結構

```text
poteto-skill/
├── LICENSE
├── README.md
├── README.zh-TW.md
├── assets/
│   ├── decision-map.png
│   ├── decision-map-zh-tw.png
│   ├── readme-hero.png
│   └── social-preview.png
├── docs/
│   ├── index.html          # 單檔雙語互動選刀器與技能武器指南
│   └── usage-guide.zh-TW.md # 新技能與升級功能詳細使用指南（繁體中文）
├── scripts/
│   ├── install.sh
│   └── validate.py
└── skills/
    ├── poteto/
    │   ├── SKILL.md
    │   └── references/
    │       ├── audit.md
    │       ├── audit-ablation.md
    │       ├── axioms.md
    │       ├── interview.md
    │       ├── prototype-plan.md
    │       └── restate.md
    ├── be-delusional/
    │   └── SKILL.md
    ├── sharpen/
    │   └── SKILL.md
    ├── reframe/
    │   ├── SKILL.md
    │   └── references/
    │       ├── INDEX.md
    │       ├── ui-ux-lexicon.md
    │       ├── swe-systems-lexicon.md
    │       ├── writing-lexicon.md
    │       ├── learning-pkm-lexicon.md
    │       ├── k12-edtech-lexicon.md
    │       ├── genai-media-avatar-lexicon.md
    │       ├── llm-posttrain-data-lexicon.md
    │       └── speech-audio-lexicon.md
    └── explain-this/       # 選配附帶技能（--with-explain-this）
        ├── LICENSE
        ├── SKILL.md
        ├── references/
        └── scripts/
```

## 授權條款

本專案採用 [MIT License](LICENSE)（`Copyright (c) 2026 aeopress`）。選配附帶的 `explain-this` 技能保留其上游原始 MIT 授權聲明於 [skills/explain-this/LICENSE](skills/explain-this/LICENSE)。

## 致謝與來源

* Lauren Tan（`@poteto`）的公開推文、提示詞心法與 Cursor `pstack` `/reframe` 設計。
* `skills/reframe/references/ui-ux-lexicon.md` 的 UI/UX 互動詞彙索引受 Lauren Tan（`@poteto`）與 Jace（`@JaceSpidoodle`）公開貼文啟發。
* `DannyMac180/skills`（MIT License，Copyright (c) 2026 Dan McAteer）：參考其 `be-delusional`、`be-ambitious`（改編自 Felix Rieseberg）、`move-37` 與 `fable-5-2-prompt-audit` 的唯讀審查流程，並選配收錄 `explain-this` 學習技能。
