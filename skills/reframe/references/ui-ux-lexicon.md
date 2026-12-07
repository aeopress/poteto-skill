# UI/UX & Interaction Vocabulary Reference (On-Demand)

Consult this lexicon **only** when `/reframe` Track A handles a UI/UX, frontend
interaction, typography, accessibility, or AI-interaction task. Never dump this
list wholesale; select only terms that directly explain the user's symptom or
codebase, and pair them with exact English canonical terms so models recall
precise specs and implementations.

Sources: Lauren Tan (`@poteto`, 2026-12-02) and Jace (`@JaceSpidoodle`,
2026-12-06, 11 categories / 70 UI & UX terms, adapted to canonical English +
Taiwan Traditional Chinese).

## 1. Interaction Feel & Pointer Precision（操作手感與互動精度）

| Canonical Term | Taiwan ZH-TW | Plain Symptom -> What to Ask an Agent For |
| --- | --- | --- |
| `Touch slop` / `Hit slop` | 觸控容差 | Taps register as drags, or small buttons miss clicks -> add movement threshold before drag starts and expand hit area beyond visible bounds. |
| `Hysteresis` | 滯回機制 | Hover states, breakpoints, or tooltips flicker at the edge -> use separate enter/exit thresholds or delays so state changes do not chatter. |
| `Input buffering` | 輸入緩衝 | Rapid taps or shortcuts during a brief transition get dropped -> queue the user's input window and execute once the state becomes ready. |
| `Gesture disambiguation` | 手勢消歧 | Horizontal swipe fights vertical scroll or pull-to-refresh -> lock gesture axis by initial angle/velocity before committing. |
| `Pointer capture` | 指標捕獲 | Dragging a slider or handle stops when cursor leaves the element -> call `setPointerCapture` so drag events stay bound until release. |
| `Pointer cancel` | 指標取消 | Interrupted drags (OS gesture, alert, palm rejection) leave stuck hover/active states -> handle `pointercancel` to roll back cleanly. |
| `Haptic feedback` | 觸覺回饋 | Confirmations or detents feel flat on mobile -> pair physical thresholds (snap, delete, toggle) with light tactile cues sparingly. |
| `Momentum / Inertial scrolling` | 慣性捲動 | Custom scroll container feels stiff or stops dead on flick -> preserve release velocity with natural deceleration curves. |
| `Scroll snapping` | 捲動吸附 | Carousels or paginated strips stop halfway between cards -> apply CSS `scroll-snap-type` / `scroll-snap-align` without trapping free scroll. |
| `Rubber-banding` / `Overscroll bounce` | 橡皮筋效應 | Boundary of a scrollable area feels harsh or ambiguous -> apply resistive edge tension or deliberate `overscroll-behavior` containment. |
| `Hover intent` | 懸停意圖 | Moving across a toolbar accidentally triggers megamenus/tooltips -> require dwell time or low pointer velocity before opening hover UI. |

*Neighboring game-feel terms (`@poteto`): `Coyote time`（寬限時間：短暫容錯時段，如移出選單邊界後的寬限延遲）、`Hitstop`（擊中停頓）、`Impact frame`（衝擊影格）。Note where the analogy breaks: never add artificial hitstop delays to high-frequency productivity or checkout flows.*

## 2. Responsiveness & Motion（回應速度與動效）

| Canonical Term | Taiwan ZH-TW | Plain Symptom -> What to Ask an Agent For |
| --- | --- | --- |
| `Perceived latency` | 感知延遲 | App feels slower than raw server timing -> respond within 100ms via immediate visual state change, skeleton, or preloading. |
| `Frame pacing` | 幀間隔穩定性 | Animation hits 60fps average yet feels janky -> eliminate uneven frame intervals, main-thread layout thrash, and GC spikes. |
| `Spring animation` / `Spring physics` | 彈簧動畫 | Fixed duration easing feels robotic -> model stiffness/damping/mass so motion scales naturally with distance and velocity. |
| `Interruptible animation` | 可中斷動畫 | Clicking again mid-transition snaps or ignores input -> allow retargeting mid-flight without resetting to start. |
| `Velocity continuity` | 速度連續性 | Dismissing or flinging a sheet jolts between drag and animation -> seed the closing spring with the pointer's release velocity. |
| `Object constancy` | 物件恆常性 | Sorting or filtering makes rows teleport unpredictably -> animate shared-ID elements smoothly so users track what moved. |
| `Spatial continuity` | 空間連續性 | Route or modal changes disorient users -> preserve directional origin and shared-element geometry across views. |
| `Optimistic UI` / `Optimistic updates` | 樂觀更新 | Likes, toggles, or edits freeze waiting for the server -> reflect expected state immediately with explicit rollback on failure. |
| `Progressive rendering` | 漸進式渲染 | Blank screen until the entire payload resolves -> stream above-the-fold shell and incremental chunks in priority order. |

## 3. State & Continuity（狀態管理與體驗連續性）

| Canonical Term | Taiwan ZH-TW | Plain Symptom -> What to Ask an Agent For |
| --- | --- | --- |
| `Scroll anchoring` | 捲動錨定 | Lazy images or banners load above viewport and shove reading position down -> enforce `overflow-anchor` and reserve intrinsic dimensions. |
| `Scroll restoration` | 捲動位置復原 | Pressing Back resets a long list to the top -> persist and restore scroll offset per history entry. |
| `State persistence` | 狀態持久化 | Refreshing loses filters, drafts, or open tabs -> sync durable UI state to URL params, `localStorage`, or IndexedDB. |
| `State restoration` | 狀態復原 | Reopening app or tab drops mid-task context -> rehydrate form drafts, selections, and active pane cleanly on return. |
| `Focus management` | 焦點管理 | Closing a modal loses keyboard focus or traps Tab inside hidden DOM -> trap focus while open and restore focus to the trigger on close. |
| `Resumption lag` | 任務恢復延遲 | Users interrupted mid-task struggle to recall where they left off -> surface clear visual anchors, breadcrumbs, and last-edited state. |

## 4. Frontend Architecture & Reliability（前端架構與可靠性）

| Canonical Term | Taiwan ZH-TW | Plain Symptom -> What to Ask an Agent For |
| --- | --- | --- |
| `Graceful degradation` | 優雅降級 | One failed widget or blocked API crashes the whole view -> isolate error boundaries and fall back to usable core content. |
| `Progressive enhancement` | 漸進增強 | Site is useless before heavy JS boots -> ship working semantic HTML/CSS first, then layer interactive behavior. |
| `Local-first` | 本機優先 | Every edit blocks on network round-trips -> read/write local store immediately and sync changes in the background. |
| `Offline-first` | 離線優先 | Flaky mobile connection drops user work -> design explicit offline storage, sync queue, and conflict resolution from the start. |
| `Idempotency` | 冪等性 | Double-clicking Submit charges or creates duplicates -> bind idempotency keys and disable duplicate in-flight mutations safely. |
| `Race condition` | 競態條件 | Fast typing in search renders an older slow response over the newest query -> cancel stale requests with `AbortController` or sequence tokens. |
| `Eventual consistency` | 最終一致性 | Multi-device or optimistic views briefly diverge from server truth -> show sync status and reconcile cleanly without silent data loss. |
| `Finite state machine (FSM)` | 有限狀態機 | Boolean flag soup (`isLoading && !hasError && isOpen`) spawns impossible UI states -> model explicit states and legal transitions. |

## 5. HCI & Cognition（人機互動與認知）

| Canonical Term | Taiwan ZH-TW | Plain Symptom -> What to Ask an Agent For |
| --- | --- | --- |
| `Direct manipulation` | 直接操縱 | Users edit numbers in a side form to move an item on canvas -> let users drag, resize, or edit the object directly with live feedback. |
| `Natural mapping` | 自然映射 | Controls feel backwards relative to what they move -> align control geometry and direction with spatial effect. |
| `Affordance` | 示能性 | Users cannot tell what is clickable, draggable, or editable -> expose clear visual signifiers matching the supported action. |
| `Gulf of execution` | 執行鴻溝 | Users know what they want to achieve but cannot figure out how to do it in the UI -> shorten path from intent to action with clearer controls. |
| `Gulf of evaluation` | 評估鴻溝 | Users act and cannot tell if it worked or what changed -> surface immediate, unmistakable system state feedback. |
| `Mode error` | 模式錯誤 | Same key or click behaves differently across hidden modes (e.g., edit vs. pan) -> make active mode unmistakable or use quasimodes (hold key). |
| `Cognitive offloading` | 認知卸載 | Users memorize IDs or compare values across screens in their head -> show inline previews, summaries, and comparison state on screen. |
| `Viscosity` | 認知黏滯性 | Changing one earlier choice forces painful manual edits across many screens -> reduce rework resistance with bulk/linked updates. |
| `Premature commitment` | 過早承諾 | Wizard forces irreversible choices before users see downstream impact -> allow late binding, safe defaults, and easy backtracking. |

## 6. Information Architecture & Navigation（資訊架構與導覽）

| Canonical Term | Taiwan ZH-TW | Plain Symptom -> What to Ask an Agent For |
| --- | --- | --- |
| `Information scent` | 資訊氣味 | Users hesitate or pogo-stick between menus -> sharpen labels, counts, and previews so links predict destination content accurately. |
| `Information foraging` | 資訊覓食 | Users abandon search because scanning cost exceeds expected gain -> tighten patch layout, result snippets, and high-yield entry points. |
| `Progressive disclosure` | 漸進式揭露 | Power options overwhelm first-time users -> expose primary path first and reveal advanced settings on demand. |
| `Faceted navigation` | 分面導覽 | Rigid single-tree categories hide items spanning multiple attributes -> provide combinable filter facets with live result counts. |
| `Semantic distance` | 語意距離 | Labels reflect internal database tables instead of user mental models -> rename flows and entities to match the user's task vocabulary. |

## 7. Visual Perception & Attention（視覺感知與注意力）

| Canonical Term | Taiwan ZH-TW | Plain Symptom -> What to Ask an Agent For |
| --- | --- | --- |
| `Change blindness` | 變化盲視 | Users miss a subtle update or toast far from where they clicked -> anchor feedback near focus or animate the changed region briefly. |
| `Inattentional blindness` | 無意視盲 | Focused users completely miss banners outside their active task -> place critical notices inline at the decision point. |
| `Attentional capture` | 注意力捕獲 | Flashing badges or motion hijack eyes away from primary content -> reserve motion and high-contrast accents for urgent states only. |
| `Pop-out effect` | 凸顯效應 | Key status or CTA blends into a dense table -> differentiate the primary signal on one distinct pre-attentive channel (color or shape). |
| `Figure-ground organization` | 圖底關係 | Cards, dialogs, and page background blur together -> strengthen elevation, backdrop contrast, and surface separation. |
| `Visual weight` | 視覺重量 | Secondary button steals prominence from the primary action -> balance size, fill, contrast, and density to match action priority. |
| `Visual rhythm` | 視覺節奏 | Page feels scattered or monotonous -> enforce consistent spacing scale and repeating structural cadence. |
| `Perceptual uniformity` | 感知均勻性 | Same-lightness HSL hues look unevenly bright across status badges -> define palettes in `OKLCH` / `CIELAB` for equal perceived contrast. |

## 8. Ergonomics（人體工學）

| Canonical Term | Taiwan ZH-TW | Plain Symptom -> What to Ask an Agent For |
| --- | --- | --- |
| `Fitts's law` | 費茲定律 | Frequent actions take too long to aim at -> enlarge hit targets, place primary controls near cursor/thumb zones, or pin to screen edges. |
| `Steering law` | 導引定律 | Moving cursor diagonally into a nested submenu accidentally closes it -> implement a safe-triangle corridor or generous hover-intent grace. |

## 9. Visual Craft & Typography（視覺工藝與字體排版）

| Canonical Term | Taiwan ZH-TW | Plain Symptom -> What to Ask an Agent For |
| --- | --- | --- |
| `Optical alignment` | 視覺對齊 | Mathematically aligned icons, quotes, or large headlines look slightly off -> nudge shapes by visual mass rather than raw bounding box. |
| `Optical centering` | 視覺置中 | Play triangles or asymmetric icons look off-center inside circular buttons -> offset toward geometric visual center. |
| `Optical sizing` | 視覺尺寸 | Small captions look spindly or display text looks clumsy -> enable variable font `font-optical-sizing: auto` or distinct display/text cuts. |
| `Overshoot` | 字形超調 | Rounded icons or badges next to square ones look smaller at identical pixel height -> extend curved shapes slightly past flat alignment lines. |
| `Baseline alignment` | 基線對齊 | Mixed font sizes or inline badges float unevenly in one row -> align text elements on their typographic baseline, not box top/center. |
| `Tabular numerals (tabular-nums)` | 表格式等寬數字 | Counters, prices, or live timers jitter horizontally as digits change -> set `font-variant-numeric: tabular-nums`. |
| `Kerning` | 字偶間距 | Large display headlines have awkward letter-pair gaps -> tighten tracking/kerning pairs (`font-kerning: normal`) on display typography. |

## 10. Accessibility & Inclusive Design（無障礙與包容性設計）

| Canonical Term | Taiwan ZH-TW | Plain Symptom -> What to Ask an Agent For |
| --- | --- | --- |
| `Dynamic Type` / `Scalable typography` | 動態字級 | Text clips or overlaps when users scale system font size to 200% -> use relative `rem` units, flexible containers, and reflowable layouts. |
| `Situational impairment` | 情境性能力受限 | App fails one-handed on a train, in bright sunlight, or without sound -> support thumb-zone reach, high contrast, and captions/visual cues. |

## 11. AI Interaction Design（AI 互動設計）

| Canonical Term | Taiwan ZH-TW | Plain Symptom -> What to Ask an Agent For |
| --- | --- | --- |
| `Mixed-initiative interaction` | 混合主動性互動 | AI either interrupts constantly or stays passive until micromanaged -> design clear turn-taking and shared workspace handoffs between human and agent. |
| `Adjustable autonomy` | 可調節自主性 | Users want auto-execution for safe edits but approval gates for risky actions -> expose graded autonomy tiers (suggest / draft / confirm / auto). |
| `Trust calibration` | 信任校準 | Users over-trust hallucinated outputs or distrust accurate ones -> surface provenance, confidence cues, verification logs, and clear uncertainty bounds. |
