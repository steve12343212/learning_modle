# Direct Preference Optimization (DPO)

- **文献**：Rafailov et al., *Direct Preference Optimization: Your Language Model is Secretly a Reward Model*, NeurIPS 2023
- **链接**：[arXiv:2305.18290](https://arxiv.org/abs/2305.18290)

## 一句话概括

在偏好对 \((y_w, y_l)\) 上，把 RLHF 的奖励建模与策略优化收成**单一分类损失**，无需显式奖励模型与 PPO 采样循环。

## 核心内容

- 由最优策略与奖励的闭式关系出发，直接优化策略 \(\pi_\theta\) 相对参考策略的偏好似然。
- 实现简单、稳定，广泛用于摘要、对话对齐等。
- 成为后续 IPO、KTO、SimPO 等变体的基线方法。

## 与本方法的关系

**默认推荐**用于：Case 1/3 中 Tutor 的偏好更新，以及 Case 2/3 中 \(u \succ \hat{u}\) 的模拟器校正。
