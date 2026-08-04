# Towards Realistic Simulated Students: Aligning Language Models with Student Knowledge and Behavior

- **类型**：博士论文 / 系统性工作汇总（Alexander Scarlatos 等路线）
- **链接**：[PDF](https://people.cs.umass.edu/~ajscarlatos/Dissertation.pdf)

## 一句话概括

围绕“更真实的模拟学生”展开一系列方法：用 IRT 引导的 RL 对齐答题行为（SMART）、对话知识追踪（LLMKT），以及用估计的学习收益作为奖励来训练 Tutor。

## 核心内容（与本方法相关的部分）

- **SMART**：按能力与题目难度构造偏好/奖励，使模拟回答模式更符合真实学生规律。
- **Dialogue KT / LLMKT**：把师生对话视为形成性评估序列，估计知识状态。
- **Tutor training**：用学生模型估计的学习结果作为 RL 奖励，优化教师回复。
- 另含模拟真实性的多维度评估框架，呼应 “Substance or Illusion?” 方向。

## 与本方法的关系

为 Preference Builder 中的**学习结果奖励**、知识状态 \(z\) 的认知分量，以及“不要只用表面好评训 Tutor”提供方法来源。
