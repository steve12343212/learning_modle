# HumanLM: Simulating Users with State Alignment Beats Response Imitation

- **链接**：[https://arxiv.org/pdf/2603.03303](https://arxiv.org/pdf/2603.03303)

## 一句话概括

主张用户模拟应优先对齐驱动行为的**高层次状态**（如立场、情绪、价值观），而不是只模仿表面回复文本；通过状态对齐奖励做 RL，再据此生成回复。

## 核心内容

- 批评现有 LLM 用户模拟器主要做 utterance imitation，难以捕捉决定结果的潜状态。
- HumanLM：在多个状态维度上生成 latent states，用与真实回复的一致性作为对齐分数，以 RL 最大化该分数。
- 推理时先产生对齐的状态轨迹，再合成回复；实验表明关键信息点更接近真人。

## 与本方法的关系

指导 \(\pi_{\mathrm{sim}}\) 与 \(z\) 的学习目标——Case 2/3 校准时应做**状态对齐**，避免只拟合措辞导致泛化差。
