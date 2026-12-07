# Software Engineering & Systems Vocabulary Reference (On-Demand)

Consult this lexicon **only** when `/reframe` Track A handles software
architecture, backend/distributed systems, concurrency, type modeling,
performance, testing, or refactoring. Pick only terms grounded in the user's
codebase and symptom.

## 1. Concurrency & Distributed Guarantees（並行與分散式保證）

| Canonical Term | Taiwan ZH-TW | Plain Symptom -> What to Ask an Agent For |
| --- | --- | --- |
| `Linearizability` | 線性一致性 | Reads right after a write still return stale data across nodes -> specify strong single-copy ordering and test with concurrent clients. |
| `Liveness` | 活性保證 | System never crashes yet jobs quietly stall forever -> prove every queued request eventually makes progress under bounded retries. |
| `Deadlock freedom` | 無死結保證 | Two workers freeze waiting on each other's locks -> enforce total lock ordering, lock-free structures, or bounded timeouts. |
| `Idempotency` | 冪等性 | Retrying a timed-out webhook bills or writes twice -> key mutations with an idempotency token and deduplicate atomically. |
| `Exactly-once vs. At-least-once` | 恰一次與至少一次語意 | Queue consumer either drops messages or duplicates side effects -> pair at-least-once delivery with idempotent consumers. |
| `Transactional outbox` | 交易外寄箱模式 | DB commits succeed while event-bus publishes fail and drift -> write events to an outbox table inside the same DB transaction. |
| `Backpressure` | 背壓控制 | Fast producer floods slow consumer until memory OOMs -> propagate bounded queue capacity upstream to slow or shed load. |
| `Fencing token` | 圍欄權杖 | Paused worker wakes up after lease expiry and overwrites newer work -> attach monotonically increasing lease tokens rejected by storage. |
| `Split-brain` | 腦裂狀態 | Network partition leaves two nodes thinking they are primary -> require quorum consensus before accepting writes. |
| `Saga / Compensating transaction` | 長交易與補償交易 | Multi-service checkout fails at step 3 leaving partial state -> model explicit forward steps and idempotent rollback compensations. |

## 2. Types, Invariants & API Contracts（型別、不變量與介面契約）

| Canonical Term | Taiwan ZH-TW | Plain Symptom -> What to Ask an Agent For |
| --- | --- | --- |
| `Parse, don't validate` | 解析而非僅檢查 | Same null/format checks repeat across 12 functions -> parse raw input once at the boundary into a strict domain type. |
| `Algebraic data types / Sum types` | 代數資料型別與聯集型別 | Optional fields (`data?`, `error?`, `loading?`) allow impossible combos -> encode mutually exclusive states as discriminated unions. |
| `Make illegal states unrepresentable` | 讓非法狀態無法表達 | Bugs keep sneaking through prose rules or comments -> push domain invariants into types, schemas, and DB constraints. |
| `Design by contract` | 契約式設計 | Callers misunderstand edge behavior and blame the library -> state explicit preconditions, postconditions, and class invariants. |
| `Command-Query Separation (CQS)` | 命令與查詢分離 | Calling a `get*` helper secretly mutates cache or DB state -> separate pure reads from state-changing commands. |
| `Backward compatibility / Schema evolution` | 向後相容與綱要演進 | Deploying a new field breaks older mobile clients -> use expand-and-contract migrations with additive optional fields first. |
| `Semantic versioning / Breaking surface` | 語意化版本與破壞面 | Internal refactor accidentally breaks downstream imports -> lock public exports behind an explicit barrel and API snapshot test. |

## 3. Performance, Latency & Resource Efficiency（效能、延遲與資源效率）

| Canonical Term | Taiwan ZH-TW | Plain Symptom -> What to Ask an Agent For |
| --- | --- | --- |
| `Tail latency (p95 / p99)` | 尾端延遲 | Average latency looks fine while power users wait 8 seconds -> profile p99 outliers, lock contention, and GC pauses. |
| `N+1 query problem` | N+1 查詢問題 | Rendering 50 rows fires 51 DB round-trips -> batch-fetch via `JOIN`, `IN`, or DataLoader. |
| `Cache stampede / Thundering herd` | 快取雪崩與驚群效應 | Popular cache key expires and 500 requests hammer the DB simultaneously -> add single-flight coalescing, jittered TTL, or stale-while-revalidate. |
| `Coordinated omission` | 協調遺漏誤差 | Load test reports fake-fast latency because generator pauses when server slows -> run open-loop arrival-rate benchmarks. |
| `Mechanical sympathy` | 硬體親和性 | CPU-heavy loop stays slow despite O(n) big-O -> optimize cache-line locality, contiguous arrays, and avoid pointer chasing. |
| `Allocation pressure / GC churn` | 記憶體配置壓力 | Throughput drops periodically due to stop-the-world GC -> reuse buffers, stream chunks, and eliminate hot-loop temporary objects. |
| `Zero-copy streaming` | 零拷貝串流 | File proxy buffers entire 2 GB payload in RAM -> pipe streams directly without full in-memory copies. |
| `Amortized complexity` | 均攤複雜度 | Single resize or compaction spike looks scary out of context -> evaluate worst-case vs. amortized cost under real burst rates. |

## 4. Testing, Verification & Bug Eradication（測試、驗證與根除缺陷）

| Canonical Term | Taiwan ZH-TW | Plain Symptom -> What to Ask an Agent For |
| --- | --- | --- |
| `Vacuously true` | 空真陷阱 | Test passes with 0 assertions because loop or mock never ran -> assert non-empty inputs, explicit assertion counts, and red-to-green failures. |
| `Property-based testing` | 屬性測試 | Example unit tests miss edge inputs like negative zero or Unicode -> generate randomized inputs asserting universal invariants with shrinking. |
| `Characterization test / Golden test` | 特徵鎖定測試 | Legacy module has thin tests and refactoring feels terrifying -> capture current input/output behavior before touching implementation. |
| `Metamorphic testing` | 蛻變測試 | No ground-truth oracle exists for search or ranking output -> test invariants across transformed inputs (e.g., permutation or scaling). |
| `Mutation testing` | 變異測試 | Code coverage hits 95% yet bugs slip straight to production -> inject code mutations to measure whether tests actually fail on broken logic. |
| `Fault injection / Chaos testing` | 故障注入測試 | Retry logic looks right in code review but fails during outages -> inject deterministic timeouts, 429s, crashes, and packet drops in tests. |
| `Hermetic / Deterministic tests` | 封閉式確定性測試 | CI flakes randomly due to clock time, network, or shared DB state -> inject fake clocks, isolated fixtures, and fixed seeds. |
| `Differential testing` | 差分測試 | Rewriting a complex parser or billing engine risks subtle drift -> run old and new implementations side-by-side over production replays and diff outputs. |

## 5. Architecture, Refactoring & Observability（架構演進、重構與可觀測性）

| Canonical Term | Taiwan ZH-TW | Plain Symptom -> What to Ask an Agent For |
| --- | --- | --- |
| `Strangler fig pattern` | 絞殺榕漸進替換 | Big-bang rewrite of a monolith stalls for months -> route one vertical slice at a time to the new module behind a facade. |
| `Seams & Dependency inversion` | 接合點與依賴反轉 | Code cannot be unit-tested because it hard-codes global HTTP/DB clients -> introduce thin ports/interfaces at I/O boundaries. |
| `Coupling & Cohesion` | 耦合度與內聚度 | Changing one feature requires editing 9 unrelated files -> co-locate code that changes together and narrow cross-module interfaces. |
| `Cyclomatic / Cognitive complexity` | 循環與認知複雜度 | Function has 6 nested `if` levels nobody dares touch -> flatten with early returns, lookup tables, or explicit state transitions. |
| `Structured logging & Correlation ID` | 結構化日誌與關聯編號 | Debugging a failed request across 4 services means grepping raw text -> emit JSON logs keyed by one propagated trace/request ID. |
| `SLI / SLO / Error budget` | 服務指標與錯誤預算 | Team argues endlessly about how reliable a service needs to be -> define measurable user-facing SLIs and alert on burn rate. |
| `Circuit breaker & Bulkhead` | 斷路器與艙壁隔離 | One slow downstream vendor exhausts all worker threads -> isolate thread/connection pools per dependency and trip open on sustained failures. |
| `Feature flag / Dark launch` | 功能旗標與暗發佈 | Deploying code ties release risk directly to traffic exposure -> decouple deploy from release and verify on shadow or 1% traffic first. |
