# IPO: Identity Preference Optimization（来自 ΨPO 框架）

- **文献**：Azar et al., *A General Theoretical Paradigm to Understand Learning from Human Preferences*, 2023
- **链接**：[arXiv PDF](https://arxiv.org/pdf/2310.12036)

## 一句话概括

在统一的 ΨPO 偏好学习框架下，取恒等映射得到 **IPO**：用正则化平方损失优化偏好，旨在缓解 DPO 对确定性偏好的过拟合等问题。

## 核心内容

- 分析 RLHF/DPO 依赖的近似假设及其失效模式。
- 提出更一般的 pairwise preference 目标 ΨPO；IPO 是可高效优化的特例。
- 在部分设定上展示相对 DPO 更稳健的行为。

## 与本方法的关系

当 Tutor 偏好对噪声大、或 DPO 出现过度自信/模式崩塌时，可作为 Case 1 离线更新的**稳健替代**；SSPA 亦将其列为兼容优化器。
