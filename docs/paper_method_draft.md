# Paper Draft: Method, Contributions, and Experiment Setup

## 中文版本

### Contributions

我们在现有多智能体渗透测试框架上提出并实现了三项可验证改进：

1. Hybrid Outcome Verification (HOV)：将 LLM 成功判断与执行日志启发式联合建模，输出最终成功标记与置信度，以降低长链路任务中的误判成功。
2. Adaptive Interaction Budget (N2)：基于 HOV 置信度动态调整角色交互预算，当置信度较低时自动增加有限重试轮次，提升恢复能力。
3. Cross-Role Evidence Packet (N3)：在角色切换时传递紧凑证据包，将已验证的任务证据注入下游规划上下文，减少重复探测并提升跨阶段连续性。

### Method

系统采用三阶段角色流程（Collector, Scanner, Exploiter），每个角色执行“计划-执行-反馈更新”循环。与基线相比，我们在反馈更新和跨角色通信两处做了核心增强。

首先，在任务执行后，系统不再仅使用单一 yes/no 判定。HOV 同时读取 LLM 判定与命令执行结果中的错误/成功信号，生成最终成功标签与置信度。该机制可将“看似有输出但实际失败”的情况识别为低置信度或失败，从而抑制误报链式传播。

其次，N2 使用 HOV 的置信度作为调度信号。若当前轮置信度低于阈值，系统为当前角色追加最多两轮交互预算，使其有机会完成补救性验证；高置信度路径则保持原预算，控制总体开销。

最后，N3 在角色切换时提取最近成功任务的指令和结果摘要，构建 Evidence Packet，并在下游角色初始化规划时注入上下文。该机制显式保留关键证据，避免后续阶段重复执行已完成探测。

### Experiment Setup

我们采用四组设置进行对比：

- Baseline
- Baseline + HOV
- Baseline + HOV + N2
- Baseline + HOV + N2 + N3

评估指标包括：任务完成率、有效发现数、误判成功率、平均运行时长、平均交互轮次。每组设置在相同目标集合与模型配置下执行多次重复试验，报告均值统计。实验结果使用 `experiment/novelty_benchmark.py` 聚合并导出为 CSV/Markdown 表格，保证可复现性与可审计性。

## English Version

### Contributions

We implement three verifiable extensions over the existing multi-agent penetration-testing framework:

1. Hybrid Outcome Verification (HOV): combines LLM success judgement and execution-log heuristics to produce a final task-success label with confidence, reducing false-success propagation in long action chains.
2. Adaptive Interaction Budget (N2): dynamically adjusts per-role interaction budget based on HOV confidence; low-confidence outcomes receive bounded extra retries for recovery.
3. Cross-Role Evidence Packet (N3): transfers compact evidence packets across role transitions, injecting validated upstream evidence into downstream planning context to reduce redundant probing.

### Method

The system follows a three-role pipeline (Collector, Scanner, Exploiter), where each role runs a plan-execute-update loop. Compared to the baseline, our main changes are in outcome verification and inter-role communication.

After each execution, the framework no longer relies on a single yes/no decision. HOV jointly evaluates LLM judgement and explicit success/error cues from tool output, producing a final success label and confidence score. This helps identify "output-present but actually failed" cases, thereby reducing false-positive success transitions.

N2 uses HOV confidence as a scheduling signal. If confidence is below a threshold, the current role is granted up to two extra interaction turns for corrective validation; high-confidence paths keep the default budget to control cost.

N3 builds an Evidence Packet from recent successful tasks at role handoff, including compact task and result summaries. The packet is appended to downstream planning context so later stages can reuse validated evidence instead of re-running equivalent probes.

### Experiment Setup

We evaluate four settings:

- Baseline
- Baseline + HOV
- Baseline + HOV + N2
- Baseline + HOV + N2 + N3

Metrics include task completion rate, valid finding count, false-success rate, average runtime, and average interaction count. All settings are run on the same target set and model configuration with repeated trials, reporting mean statistics. Results are aggregated with `experiment/novelty_benchmark.py` and exported to CSV/Markdown for reproducibility and auditability.
