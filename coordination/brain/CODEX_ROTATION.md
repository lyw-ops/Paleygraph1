# Codex 主脑自动接班

用户已授权 Paley 每当已登记的 Codex 主脑上下文达到 50% 时，自动开一个新聊天接手研究。主脑注册表取自本机 MacOps 的 Paley 项目配置。

MacOps 每 120 秒采样并保存到线主脑的 ID，同时通过 Codex 的消息队列提醒这一代接班；上下文压缩后，已记录的越线仍然有效。当前主脑在每次派工前和结束本次工作前检查 `python3 -B scripts/brain_watchdog.py codex`。如果上下文到线，先把最新验收、未收尾的任务和真实 worker ID 写到本目录 HANDOFF.md，随即运行 `python3 -B scripts/brain_rotation.py reserve` 并按下节办理。新聊天接管后由它独占派工权。之前已启动的 worker 和未审草稿可由接班者从实际记录接续。

独立的 Codex 项目自动化“Paley 主脑自动接班”每 10 分钟检查一次，即使前任聊天已经结束也能办理。例行检查使用低推理模型，会使用少量 Codex 额度。上下文到线与账户额度分开检查；账户窗口到限时新主脑可以完成交接，派工仍走原有额度门禁。

## 创建接班聊天

1. 在 Paley checkout 运行 `python3 -B scripts/brain_rotation.py reserve`。返回 idle 表示本代未到线，wait 表示已有办理者。create 与 reconcile 包含同一代唯一的 title、ticket 和前任 ID。文件锁保护预约。创建一半中断时，10 分钟后允许恢复同一预约。
2. 优先使用预约里已保存的 successor ID。否则用 Codex 的 list_threads 按完整 title 在本机 Paley 聊天中查询，注意返回结果的分页和 host。已经有接班聊天时核实其工作目录与接班消息中的 ticket，同一预约只启动一次。已被用户明确取消或归档的聊天尊重用户决定。
3. 若已确认没有接班聊天，用 list_projects 找到本地 Paley 项目，在当前 checkout 用 create_thread 创建新聊天，传入原样 title。把下面消息里的 TICKET 替换为返回的值。创建返回后在本地执行 `python3 -B scripts/brain_rotation.py receipt TICKET THREAD_ID`。返回排队等待的 clientThreadId 时，先等待实际 threadId。若工具调用结果未知，等下一次 reconcile 查询，避免立即重试创建。
4. 用 wait_threads 检查接班进度，核对注册表里的 currentRootSessionId。已有聊天在登记之前异常结束时，给该聊天补发接班消息。新主脑成功登记后原预约失效。若用户主动叫停，遵从最新指令。

### 接班消息

你是 Paley 的新 Codex 科研主脑。用户授权你在前任上下文达到 50% 时自动接班并继续派工，请从现有本地 Paley checkout 执行 `python3 -B scripts/brain_rotation.py claim TICKET`。读 AGENTS.md、docs/WORKFLOW.md、coordination/brain/BRAIN_PROMPT.md、coordination/brain/HANDOFF.md，以及最新验收、协调记录和在途清单。独立核对前任正在进行的研究、审计和计算，接续已有任务，避免重复启动。采样尚未识别新主脑时刷新 MacOps 或等一轮采样，再跑额度检查。选一个有区分力的下一步，经当前协调检查、导出与派工前依赖快照后实际派给 GPT 或 Claude，在记录里保存真实 ID，跟进审计与收尾。原路线出现反例或重复旧界时立即换线。难题交给 GPT 或 Claude Fable，例行工作交给 Opus 或 Sonnet，Claude 使用 Paleygraph1 项目。本代到线时按本文件继续自动交班，不用等用户手动开聊天。
