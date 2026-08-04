# Beyond Human Preferences: Simulated-Student Preference Alignment for AI Tutors (SSPA)

- **类型**：Position / 框架论文（ACL ARR 2026 投稿相关）
- **链接**：[OpenReview](https://openreview.net/forum?id=4V37XNFaib) · [PDF](https://openreview.net/pdf?id=4V37XNFaib)

## 一句话概括

主张用**多样化模拟学生**交互产生偏好信号，来对齐 AI Tutor，以缓解真人偏好数据稀缺，并把优化目标从“表面回答质量”转向“理解、参与、productive struggle”等学习者中心结果。

## 核心内容

- 批评现有 Tutor 对齐过度依赖昂贵且受限的人类偏好，且容易优化表面流畅度。
- 提出 **SSPA** 框架三阶段：  
  1）设计 Tutor、带 learner profile 的模拟学生、教学评委；  
  2）多轮师生模拟，评估轨迹并构造偏好数据；  
  3）用 DPO / IPO / KTO 等优化 Tutor 策略。
- 将对齐重定义为 **learner-conditioned optimization**：不同学习者画像下偏好分布系统性不同。

## 与本方法的关系

对应本系统的**离线自博弈 + 偏好构建 + Tutor 更新**主干；本方法在此基础上增加了**真实用户门控**与 **Sim 在线校准**，避免未校准模拟器直接驱动 Tutor。
