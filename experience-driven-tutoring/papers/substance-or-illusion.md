# Simulated Students in Tutoring Dialogues: Substance or Illusion?

- **会议**：ACL 2026 (Long)
- **链接**：[ACL Anthology](https://aclanthology.org/2026.acl-long.1960/) · [PDF](https://aclanthology.org/2026.acl-long.1960.pdf)

## 一句话概括

系统定义教学对话中的学生模拟任务，提出跨语言/行为/认知的评估维度，并实证表明：**简单 prompting 模拟学生往往不真实**，SFT 与偏好优化更好但仍有限。

## 核心内容

- 指出大量 LLM 辅导研究用模拟学生做训练与评测，却很少验证模拟质量。
- 从学习科学出发，围绕对话行为、正确性、错误模式、知识获取、语言使用、对教师回应等维度设计参考式自动指标。
- 在真实数学辅导对话数据上对比 prompting、SFT、多目标 RL 等：prompting 整体偏弱；训练方法提升明显但远未解决。

## 与本方法的关系

直接支撑初始化原则：**不要把零样本角色扮演当最终模拟器**；并为 Case 2/3 的模拟器训练与评估提供指标参考。
