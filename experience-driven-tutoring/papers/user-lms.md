# Flipping the Dialogue: Training and Evaluating User Language Models

- **链接**：[https://arxiv.org/html/2510.06552v1](https://arxiv.org/html/2510.06552v1)

## 一句话概括

专门训练**用户侧语言模型（User LMs）**来模拟真人用户，评估表明其在多样性、意图分解、对话终止与角色一致性上，优于“让助手模型扮演用户”的做法。

## 核心内容

- 指出用通用 assistant LM 角色扮演用户存在系统性偏差（过于合作、意图不清、不会正常结束等）。
- 提出面向用户模拟的训练与一组细粒度评测（多轮交互与鲁棒性）。
- 在编程/数学等场景中，User LM 模拟能给出更接近真实世界的助手表现估计。

## 与本方法的关系

支撑模拟器初始化 **S1：User-LM SFT**：先把“用户分布”学对，再叠加个体 \(z\) 与在线校准。
