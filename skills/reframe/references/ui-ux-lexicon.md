# UI/UX & Interaction Vocabulary Reference (High-Leverage Core)

Curated from Lauren Tan (`@poteto`, 2026-12-02) and Jace (`@JaceSpidoodle`,
2026-12-06), pruned via ablation to high-leverage boundary terms models rarely
recall unprompted.

## 1. Pointer Precision & Interaction Feel（指標精度與操作手感）

| Canonical Term | Taiwan ZH-TW | Plain Symptom -> What to Ask an Agent For |
| --- | --- | --- |
| `Hysteresis` | 滯回機制 | Hover states, breakpoints, or tooltips flicker at the edge -> use separate enter/exit thresholds or delays so state changes do not chatter. |
| `Input buffering` | 輸入緩衝 | Rapid taps or shortcuts during a brief transition get dropped -> queue the user's input window and execute once the state becomes ready. |
| `Gesture disambiguation` | 手勢消歧 | Horizontal swipe fights vertical scroll or pull-to-refresh -> lock gesture axis by initial angle/velocity before committing. |
| `Pointer capture` | 指標捕獲 | Dragging a slider or handle stops when cursor leaves the element -> call `setPointerCapture` so drag events stay bound until release. |
| `Pointer cancel` | 指標取消 | Interrupted drags (OS gesture, alert, palm rejection) leave stuck hover/active states -> handle `pointercancel` to roll back cleanly. |
| `Hover intent` | 懸停意圖 | Moving across a toolbar accidentally triggers megamenus/tooltips -> require dwell time or low pointer velocity before opening hover UI. |

*Neighboring game-feel terms (`@poteto`): `Coyote time`（寬限時間：短暫容錯時段，如移出選單邊界後的寬限延遲）、`Hitstop`（擊中停頓）、`Impact frame`（衝擊影格）。Note where the analogy breaks: never add artificial hitstop delays to high-frequency productivity or checkout flows.*

## 2. Motion & Continuity（動效與體驗連續性）

| Canonical Term | Taiwan ZH-TW | Plain Symptom -> What to Ask an Agent For |
| --- | --- | --- |
| `Frame pacing` | 幀間隔穩定性 | Animation hits 60fps average yet feels janky -> eliminate uneven frame intervals, main-thread layout thrash, and GC spikes. |
| `Interruptible animation` | 可中斷動畫 | Clicking again mid-transition snaps or ignores input -> allow retargeting mid-flight without resetting to start. |
| `Velocity continuity` | 速度連續性 | Dismissing or flinging a sheet jolts between drag and animation -> seed the closing spring with the pointer's release velocity. |
| `Object constancy` | 物件恆常性 | Sorting or filtering makes rows teleport unpredictably -> animate shared-ID elements smoothly so users track what moved. |
| `Spatial continuity` | 空間連續性 | Route or modal changes disorient users -> preserve directional origin and shared-element geometry across views. |
| `Scroll anchoring` | 捲動錨定 | Lazy images or banners load above viewport and shove reading position down -> enforce `overflow-anchor` and reserve intrinsic dimensions. |
| `Focus management` | 焦點管理 | Closing a modal loses keyboard focus or traps Tab inside hidden DOM -> trap focus while open and restore focus to the trigger on close. |
| `Resumption lag` | 任務恢復延遲 | Users interrupted mid-task struggle to recall where they left off -> surface clear visual anchors, breadcrumbs, and last-edited state. |

## 3. HCI Cognition & Information Architecture（認知負荷與資訊氣味）

| Canonical Term | Taiwan ZH-TW | Plain Symptom -> What to Ask an Agent For |
| --- | --- | --- |
| `Gulf of execution` | 執行鴻溝 | Users know what they want to achieve but cannot figure out how to do it in the UI -> shorten path from intent to action with clearer controls. |
| `Gulf of evaluation` | 評估鴻溝 | Users act and cannot tell if it worked or what changed -> surface immediate, unmistakable system state feedback. |
| `Mode error` | 模式錯誤 | Same key or click behaves differently across hidden modes (e.g., edit vs. pan) -> make active mode unmistakable or use quasimodes (hold key). |
| `Cognitive offloading` | 認知卸載 | Users memorize IDs or compare values across screens in their head -> show inline previews, summaries, and comparison state on screen. |
| `Viscosity` | 認知黏滯性 | Changing one earlier choice forces painful manual edits across many screens -> reduce rework resistance with bulk/linked updates. |
| `Premature commitment` | 過早承諾 | Wizard forces irreversible choices before users see downstream impact -> allow late binding, safe defaults, and easy backtracking. |
| `Information scent` | 資訊氣味 | Users hesitate or pogo-stick between menus -> sharpen labels, counts, and previews so links predict destination content accurately. |
| `Information foraging` | 資訊覓食 | Users abandon search because scanning cost exceeds expected gain -> tighten patch layout, result snippets, and high-yield entry points. |
| `Semantic distance` | 語意距離 | Labels reflect internal database tables instead of user mental models -> rename flows and entities to match the user's task vocabulary. |

## 4. Visual Perception & Ergonomics（視覺感知與人體工學）

| Canonical Term | Taiwan ZH-TW | Plain Symptom -> What to Ask an Agent For |
| --- | --- | --- |
| `Change blindness` | 變化盲視 | Users miss a subtle update or toast far from where they clicked -> anchor feedback near focus or animate the changed region briefly. |
| `Inattentional blindness` | 無意視盲 | Focused users completely miss banners outside their active task -> place critical notices inline at the decision point. |
| `Attentional capture` | 注意力捕獲 | Flashing badges or motion hijack eyes away from primary content -> reserve motion and high-contrast accents for urgent states only. |
| `Pop-out effect` | 凸顯效應 | Key status or CTA blends into a dense table -> differentiate the primary signal on one distinct pre-attentive channel (color or shape). |
| `Perceptual uniformity` | 感知均勻性 | Same-lightness HSL hues look unevenly bright across status badges -> define palettes in `OKLCH` / `CIELAB` for equal perceived contrast. |
| `Steering law` | 導引定律 | Moving cursor diagonally into a nested submenu accidentally closes it -> implement a safe-triangle corridor or generous hover-intent grace. |

## 5. Typography Craft, Accessibility & AI UI（字體工藝、無障礙與 AI 互動）

| Canonical Term | Taiwan ZH-TW | Plain Symptom -> What to Ask an Agent For |
| --- | --- | --- |
| `Optical alignment` | 視覺對齊 | Mathematically aligned icons, quotes, or large headlines look slightly off -> nudge shapes by visual mass rather than raw bounding box. |
| `Optical centering` | 視覺置中 | Play triangles or asymmetric icons look off-center inside circular buttons -> offset toward geometric visual center. |
| `Optical sizing` | 視覺尺寸 | Small captions look spindly or display text looks clumsy -> enable variable font `font-optical-sizing: auto` or distinct display/text cuts. |
| `Overshoot` | 字形超調 | Rounded icons or badges next to square ones look smaller at identical pixel height -> extend curved shapes slightly past flat alignment lines. |
| `Baseline alignment` | 基線對齊 | Mixed font sizes or inline badges float unevenly in one row -> align text elements on their typographic baseline, not box top/center. |
| `Tabular numerals (tabular-nums)` | 表格式等寬數字 | Counters, prices, or live timers jitter horizontally as digits change -> set `font-variant-numeric: tabular-nums`. |
| `Dynamic Type` / `Scalable typography` | 動態字級 | Text clips or overlaps when users scale system font size to 200% -> use relative `rem` units, flexible containers, and reflowable layouts. |
| `Situational impairment` | 情境性能力受限 | App fails one-handed on a train, in bright sunlight, or without sound -> support thumb-zone reach, high contrast, and captions/visual cues. |
| `Mixed-initiative interaction` | 混合主動性互動 | AI either interrupts constantly or stays passive until micromanaged -> design clear turn-taking and shared workspace handoffs between human and agent. |
| `Adjustable autonomy` | 可調節自主性 | Users want auto-execution for safe edits but approval gates for risky actions -> expose graded autonomy tiers (suggest / draft / confirm / auto). |
| `Trust calibration` | 信任校準 | Users over-trust hallucinated outputs or distrust accurate ones -> surface provenance, confidence cues, verification logs, and clear uncertainty bounds. |
