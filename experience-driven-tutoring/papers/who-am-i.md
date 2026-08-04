# Who Am I? History-Aware Profiles for Student Simulation in Tutoring Dialogues

- **预印本**：arXiv:2605.30051
- **链接**：[https://arxiv.org/abs/2605.30051](https://doi.org/10.48550/arxiv.2605.30051)

## 一句话概括

提出**历史条件学生模拟**：先从学生学习历史生成 profile，再条件生成对话轮次；两组件可用强化学习训练，使画像服务于更忠实的模拟。

## 核心内容

- 批评多数工作只做“对话内”模拟，缺少对过往问答/对话所蕴含知识与行为的 grounding。
- 框架：Profile Generator + Simulator；用 RL 优化 profile，使其提升下一句/行为预测忠实度。
- 在真实数学学习平台收集的“对话 + 题目作答”数据上验证：历史、画像与 RL 训练均重要。

## 与本方法的关系

对应 \(\pi_{\mathrm{sim}}\) 的推荐结构——**Learner State / Profile \(z\) + 条件生成**；并指导 Case 2/3 中对画像模块的更新方式。
