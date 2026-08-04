# Towards Valid Student Simulation with Large Language Models

- **链接**：[https://arxiv.org/html/2601.05473v1](https://arxiv.org/html/2601.05473v1)

## 一句话概括

澄清 LLM 学生模拟的任务定义：目标不是“尽量答对”，而是在明确的**认知边界**内复现学习者的错误、不完美推理与情感驱动行为，并讨论“有效性（validity）”标准。

## 核心内容

- 区分 **student simulation**（生成类学习者行为）与 **student modeling**（推断状态但不一定扮演交互）。
- 强调模拟学生必须有意识地受限于：当前可及概念、误解结构、情感与非最优路径等。
- 提醒：不同用途（评测 ITS、生成训练数据、复现错误分布）下的模拟器不可随意互换。

## 与本方法的关系

为模拟器目标函数与评估提供概念锚点——校准应对齐“该生会如何学/错/情绪反应”，而不是把模拟器训成另一个助手。
