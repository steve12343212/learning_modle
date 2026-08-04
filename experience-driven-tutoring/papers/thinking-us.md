# Thinking Alignment of Scenario-Oriented User Simulation

- **会议**：ACL 2026 (Long) 相关
- **链接**：[PDF](https://aclanthology.org/2026.acl-long.1989.pdf)

## 一句话概括

认为现有用户模拟多停留在模仿话语，缺少对交互中**认知过程**的对齐；通过构建含用户内心推理的数据（LMSYS-UserThinking）并训练 ThinkingUS，提升情境一致与可控性。

## 核心内容

- 用 scenario setting、user thought、user utterance 表征用户上下文。
- 基于认知框架近似重建用户在对话中与结束时的内在推理。
- 训练 ThinkingUS，并在离线/在线用户模拟设定下验证有效性。

## 与本方法的关系

为 Case 3 的“反思 + 校准”提供更细的模拟器训练方向：对齐的不只是下一句，还包括用户可能的元认知与策略调整过程（实现时可先简化为状态标签，再逐步加深）。
