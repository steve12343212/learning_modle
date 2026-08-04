# From Static Context to Calibrated Interactive RL: Mitigating Distribution Shift in Multi-turn Dialogue with Aligned Simulator

- **链接**：[https://arxiv.org/html/2605.26403](https://arxiv.org/html/2605.26403)

## 一句话概括

理论分析多轮对话优化中的上下文分布漂移，指出 **Static Context RL** 与 **未对齐模拟器上的 Interactive RL** 都有根本局限；提出 **Calibrated Interactive RL**：先对齐用户模拟器，再在交互轨迹上优化策略。

## 核心内容

- 漂移来源：  
  1）**policy-induced shift**（训练历史非自身 rollout）；  
  2）**simulator-induced shift**（模拟用户 ≠ 真人）。
- 漂移随轮数近似平方级放大，严重损害多轮质量。
- 方法：用真实多轮交互 SFT 校准模拟器，再做交互式 RL，使策略学会纠错与适应。

## 与本方法的关系

直接支撑本方案的**门控原则**：Sim 未校准禁止大规模训 Tutor；并解释为何需要 on-policy 自博弈与 real/sim 混批。
