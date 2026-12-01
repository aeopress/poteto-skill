# poteto-skill

整理自 Lauren Tan（`@poteto`）的提示詞與 AI 協作心法，並融合 `skills.DannyMac180` 中的 `be-delusional`、`be-ambitious`（更名並深化為 `sharpen`）與 `move-37`（融合進 `reframe`），打造跨 Antigravity、Claude Code、Codex CLI 與 `.agents` 通用的輕量提示詞工具箱。

## 設計原則

* **混合架構**：1 個主入口 `/poteto` 負責路由 6 套武器與自動判讀，另拆出 3 個最高頻快捷技能 `/be-delusional`、`/sharpen`、`/reframe`，全域只佔 4 個技能格位。
* **越強的模型指令越短**：精簡英文撰寫 `SKILL.md` 本文並附中英雙語觸發詞；分析與改寫結果跟隨使用者輸入語言（中文輸入採用台灣繁體中文，保留精準英文術語）。
* **預設先停頓再動手**：所有改寫與規劃模式產出結果後皆停下來等待確認；僅在使用者明確附加 `--run` 或「直接執行」時才立即開工，且 `restate` 與 `interview` 永遠先確認不跳過。
* **內建三項共用原則**：每份改寫後的 prompt 皆對齊「4 要素極短 Prompt」（明確目標、可檢驗 Pass/Fail 標準、`be empirical` 實跑證據與測試完整性防作弊、約束邊界）、拒絕創可貼式小修小補（Quick fixes considered harmful），並提醒將重複糾正的規則固化進型別、Lint、CI 或架構（Codebase is memory）。

## 技能與模式一覽

| 指令 / 模式 | 安裝形態 | 解決什麼問題 | 核心動作 |
| --- | --- | --- | --- |
| `/poteto` | 主入口（獨立技能） | 不確定該用哪套武器，或呼叫以下全部 6 種模式 | 診斷瓶頸並自動選模，提供共用原則與 `restate`、`interview`、`prototype` 路由 |
| `/be-delusional` | 獨立快捷技能 | 原本的請求太保守，只會換來小修小補 | 拆解保守上限、10x 至 100x 量級槓桿、硬性不變量、驗證門檻與誠實下限 |
| `/sharpen` | 獨立快捷技能 | 任務太空泛、太淺，想變「深」但不要「攤大」 | 指定領域、專家多做的動作、最原始一手材料、具體方法工具、外部 Pass/Fail 驗證 |
| `/reframe` | 獨立快捷技能 | 詞窮不知道怎麼描述，或一開頭就鎖死在直覺方案 | 自動分流：詞窮補 8 到 12 個專家術語與鄰近學科重寫，或走 `Move 37` 提出三種結構解法 |
| `/poteto restate` | 主入口子模式 | 背景很長或需求易誤解，想動手前先對齊 | 用白話重述真實目標、解決的問題與流程邊界，點出 1 到 3 個盲點並停等確認 |
| `/poteto interview` | 主入口子模式 | 規則與驗收品味還在腦中，尚未講清楚 | 一次只問 1 題挖出決策、資料源、驗收與求助邊界，再用 2 到 3 個例子驗證 |
| `/poteto prototype` | 主入口子模式 | 團隊或 Agent 對抽象計畫空轉辯論 | 設計 2 到 3 個最小隔離可執行原型與實跑 Pass/Fail 記分板，用數據拍板 |

## 常用範例

```text
/be-delusional 目前 CI 測試要跑 12 分鐘，幫我加速一下。
/be-delusional 把這份提案字數砍掉一半但核心結論與資料零遺漏，並找出 5 個最致命邏輯漏洞標出原稿出處。
/sharpen 查出結帳頁面為什麼上週突然變慢。
/reframe 我不懂遊戲配樂，但想要有張力又不吵的背景音樂。
/reframe 報表查詢要 8 秒，幫我加一層 Redis 快取。
/poteto restate （貼上一大段背景或流程說明）
/poteto interview 幫我把每週五整理發版週報的流程自動化。
/poteto prototype 搜尋排序不確定該用 BM25 混向量還是純 reranker。
```

## 全域安裝與維護

預設透過符號連結安裝至四個全域技能目錄：

* `~/.gemini/config/skills`（Antigravity）
* `~/.agents/skills`（通用 Agent 規格）
* `~/.claude/skills`（Claude Code）
* `~/.codex/skills`（Codex CLI）

```bash
# 檢查所有技能的格式、連結與精簡度
python3 scripts/validate.py

# 安裝 4 個技能至四個全域目錄
./scripts/install.sh

# 查看目前安裝狀態
./scripts/install.sh --status

# 預覽安裝而不實際改動
./scripts/install.sh --dry-run

# 移除全域符號連結
./scripts/install.sh --uninstall
```

## 致謝與來源

* Lauren Tan（`@poteto`）的公開推文與提示詞分享
* `DannyMac180/skills`（MIT License）中的 `be-delusional`、`be-ambitious` 與 `move-37` 結構設計
