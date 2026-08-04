# 经验驱动的个性化教学对话系统：预期实现方案

> 本文档描述一套可落地的系统设计与训练方案：在持续师生交互中同时校准**学生模拟器**与优化**对话系统（Tutor）**，并由**查询生成器**在模拟器校准后进行离线自博弈补训。  
> 配套框架图（中文）：[`assets/framework_zh.svg`](./assets/framework_zh.svg) / [`assets/framework_zh.png`](./assets/framework_zh.png)。  
> 文中引用的每篇论文在 [`papers/`](./papers/) 目录下有单独简介。

---

## 目录

1. [问题动机与设计原则](#1-问题动机与设计原则)
2. [整体结构](#2-整体结构)
3. [符号与核心信号](#3-符号与核心信号)
4. [在线交互流程](#4-在线交互流程)
5. [初始化](#5-初始化)
6. [四种情况的训练手段](#6-四种情况的训练手段)
7. [离线自博弈与查询生成](#7-离线自博弈与查询生成)
8. [工程实现建议（MVP → 完整版）](#8-工程实现建议mvp--完整版)
9. [风险、门控与评估](#9-风险门控与评估)
10. [参考文献索引](#10-参考文献索引)

---

## 1. 问题动机与设计原则

### 1.1 动机

传统个性化教学系统多遵循**数据驱动 / 模仿驱动**范式：在静态师生语料上模仿“优秀教师回答”。该范式难以覆盖长期师生关系、情绪动态与个体偏好漂移，也难以把**学习效果**作为持续优化目标。

本方案转向**经验驱动**：系统不必在部署前“学会一切”，而应具备在持续交互中**校准学生模型、进化教学策略**的能力——即“设计进化规则”，而非只设计固定策略。

### 1.2 设计原则

| 原则 | 含义 | 主要依据 |
|------|------|----------|
| **双模型分离** | Tutor 学教学策略；Simulator 学该生行为与状态 | [SSPA](./papers/sspa.md), [User LMs](./papers/user-lms.md) |
| **状态优于纯文本模仿** | 模拟器应对齐知识/情绪/偏好等潜状态，而非只抄下一句 | [HumanLM](./papers/humanlm.md), [ThinkingUS](./papers/thinking-us.md) |
| **先校准，再自博弈** | Simulator 与真人 divergence 过高时，禁止用模拟轨迹更新 Tutor | [Calibrated Interactive RL](./papers/calibrated-interactive-rl.md) |
| **非对称更新** | 不同门控情形下，主更新对象不同（Tutor / Sim / 二者先后） | 本文 Case 设计 |
| **学习相关奖励** | 偏好信号应反映理解、参与、教学规范，而非表面“好评” | [SSPA](./papers/sspa.md), [Scarlatos 综述性工作](./papers/scarlatos-dissertation.md) |
| **有限主动提问** | 错位严重时用预算化澄清，而不是无界追问 | 主动学习思想 + 本文 Case 3 |

---

## 2. 整体结构

系统由三个可训练/可配置组件构成，外加在线门控与离线经验环。

```
                    ┌─────────────────────────────────────┐
                    │     A. Online Human-in-the-Loop     │
  Student u ─query─► π_tutor ─reply a_t ─► Student
                       │                      │
                       └─► π_sim(z) ─► u_hat   │
                              │               │
                              └──── Comparator ◄┘
                                    d(u,u_hat), attitude a, state consistency
                                          │
                    ┌─────────────────────┴─────────────────────┐
                    │     B. Divergence-Gated Cases (1–4)       │
                    └─────────────────────┬─────────────────────┘
                                          │ (when calibrated)
                    ┌─────────────────────▼─────────────────────┐
                    │ C. Offline Experience Loop                │
                    │ π_query → Tutor↔Sim rollouts → prefs      │
                    │ → update π_tutor / π_sim                  │
                    └───────────────────────────────────────────┘
```

### 2.1 对话系统 $\pi_{\mathrm{tutor}}$

- **输入**：对话历史、当前 query、可选的学习者状态摘要 $\hat{z}$
- **输出**：教学回复 $a_t$（解释、提问、脚手架、情感支持等）
- **优化目标**：在给定学生状态下最大化学习相关结果（理解提升、合理挑战、参与稳定），而非仅模仿教师语料

参考：[SSPA](./papers/sspa.md)；用知识追踪估计学习收益的思路见 [Scarlatos](./papers/scarlatos-dissertation.md)。

### 2.2 学生模拟器 $\pi_{\mathrm{sim}}(z)$

建议采用**两段式**结构（画像 + 条件生成），而非单次提示扮演：

1. **Profile / State Estimator**：从历史交互与做题记录估计 $z$（知识、情绪、偏好、互动风格）
2. **Utterance Generator**：在 $(h, a_t, z)$ 条件下生成模拟学生回复 $\hat{u}$，并可输出下一状态 $\hat{z}'$

依据：纯 prompting 模拟学生真实性不足，SFT / 偏好优化明显更好——见 [Substance or Illusion?](./papers/substance-or-illusion.md)；历史条件画像见 [Who Am I?](./papers/who-am-i.md)；人格与认知画像见 [Personality-aware Simulation](./papers/personality-aware-sim.md)；“何为有效模拟”见 [Valid Student Simulation](./papers/valid-student-simulation.md)。

### 2.3 查询生成系统 $\pi_{\mathrm{query}}$

- **作用**：在模拟器校准后，按当前 $z$ 生成自博弈用 query（课程难度、薄弱点、情绪敏感场景）
- **初期**：约束式 LLM planner（规则 + 提示），不必先训
- **后期**：可用真实 query 分布做模仿，或以“校准后 Tutor 在真人上的提升”为稀疏奖励做轻量优化

参考：自博弈 / 模拟学生偏好对齐框架 [SSPA](./papers/sspa.md)；交互式训策略需对齐模拟器 [Calibrated Interactive RL](./papers/calibrated-interactive-rl.md)。

### 2.4 Comparator & Gate（门控器）

对每一轮真实用户回复，计算：

1. **行为距离** $d(u,\hat{u})$
2. **态度** $a \in \{+,0,-\}$
3. **状态一致性**（可选）：$z$ 与从 $u$ 推断的状态是否冲突

仅当模拟器被视为**已校准**时，才允许用模拟轨迹大规模更新 Tutor（见第 6、9 节）。

---

## 3. 符号与核心信号

| 符号 | 含义 |
|------|------|
| $u$ | 真实学生回复 |
| $\hat{u}$ | 模拟器回复 |
| $a_t$ | Tutor 本轮回复 |
| $z$ | 学习者状态（知识 / 情绪 / 偏好 / 风格） |
| $d(u,\hat{u})$ | 回复接近度（嵌入相似度 + 对话行为一致度等） |
| $a$ | 用户对 $a_t$ 的态度（显式点赞点踩，或从下一轮话语推断） |
| $\tau_d$ | divergence 阈值：$d < \tau_d$ 视为“接近” |
| $k$ | Case 3 主动提问预算（建议 $k\in\{1,2,3\}$） |

### 3.1 $d(u,\hat{u})$ 的推荐实现

不要只用字面字符串匹配。建议加权组合：

1. **语义嵌入相似度**（句向量 cosine）
2. **对话行为一致**：追问 / 肯定 / 抱怨 / 跑题 / 求助 等类别是否一致  
   （行为维度评估思路可参考 [Substance or Illusion?](./papers/substance-or-illusion.md)）
3. **情感极性一致**（可选）

### 3.2 态度 $a$ 的获取

优先级：

1. UI 显式反馈（👍/👎、星级）
2. 短选项：“太难 / 太啰嗦 / 正好 / 想要更多例子”
3. 从下一轮用户话语用分类器推断（低置信度则标为 $0$）

---

## 4. 在线交互流程

对每一轮用户输入 $q$：

1. **Tutor 生成** $a_t = \pi_{\mathrm{tutor}}(h, q, \hat{z})$，展示给学生。
2. **同步模拟** $\hat{u} = \pi_{\mathrm{sim}}(h, a_t, z)$（学生不可见）。
3. **等待真实回复** $u$（及可选反馈）。
4. **比较与门控**：计算 $d$、$a$，进入 Case 1–4。
5. **即时更新**：至少更新对话历史；按 Case 更新 $z$、校准缓冲、是否触发离线任务。
6. **异步训练**：将合格样本写入缓冲；由后台作业执行 SFT / DPO 等（避免阻塞对话）。

该“在线交互 + 对齐模拟器 + 交互式优化”的必要性，见 [Calibrated Interactive RL](./papers/calibrated-interactive-rl.md) 对 **policy-induced shift** 与 **simulator-induced shift** 的分析。

---

## 5. 初始化

初始化遵循“先能用、再进化”：先得到可教的 Tutor 与群体先验 Sim，再在个性化交互中校准。

### 5.1 初始化 $\pi_{\mathrm{tutor}}$

| 阶段 | 做法 | 参考 |
|------|------|------|
| **T0. 基座** | 选用通用指令模型作为起点 | — |
| **T1. SFT** | 在师生教学对话 / 讲解语料上监督微调（学科相关更佳） | 教育对话 SFT 常见实践；模拟学生侧对比见 [Substance or Illusion?](./papers/substance-or-illusion.md) |
| **T2. 教学偏好对齐** | 用专家或规则评委构造偏好对：更清晰、不直接泄最终答案、合理脚手架等；用 **DPO / KTO** 对齐 | [DPO](./papers/dpo.md), [KTO](./papers/kto.md), [IPO](./papers/ipo.md) |
| **T3. （可选）模拟学生预对齐** | 在**群体**模拟学生上做一轮 SSPA 式偏好优化，得到通用教学策略 | [SSPA](./papers/sspa.md) |

上线后的个性化优化交给在线门控 + 离线自博弈，而不是要求 T1–T3 覆盖所有学生。

### 5.2 初始化 $\pi_{\mathrm{sim}}$

| 阶段 | 做法 | 参考 |
|------|------|------|
| **S0. 不要依赖零样本扮演** | Prompting 模拟学生在真实性上往往不足 | [Substance or Illusion?](./papers/substance-or-illusion.md), [Valid Student Simulation](./papers/valid-student-simulation.md) |
| **S1. User-LM SFT** | 在真实多轮对话的**用户侧**上训练“下一句用户话”生成 | [User LMs](./papers/user-lms.md) |
| **S2. 历史画像** | Profile generator 总结学习历史；模拟器条件于 profile | [Who Am I?](./papers/who-am-i.md) |
| **S3. 状态对齐（推荐）** | 对情绪、立场、知识等维度做对齐，而不仅模仿表面措辞 | [HumanLM](./papers/humanlm.md)；认知过程对齐见 [ThinkingUS](./papers/thinking-us.md) |
| **S4. 个体冷启动 $z_0$** | 短问卷 + 前 $N$ 轮真实对话估计初始状态；可含人格/风格先验 | [Personality-aware Simulation](./papers/personality-aware-sim.md) |

**能力校准（可选加强）**：若有题目对错数据，可用 IRT / SMART 类方法让模拟回答模式与能力—难度一致，见 [Scarlatos](./papers/scarlatos-dissertation.md)。

### 5.3 初始化 $\pi_{\mathrm{query}}$

| 阶段 | 做法 | 参考 |
|------|------|------|
| **Q0. 约束规划器** | 规则约束：知识点覆盖、难度上下限、单次自博弈轮数、安全拒答 | 工程默认 |
| **Q1. 条件于 $z$** | 优先采样：高不确定知识点、近期负面情绪触发点、偏好冲突场景 | 与 SSPA 中“learner-conditioned”思想一致 [SSPA](./papers/sspa.md) |
| **Q2. （可选）再训练** | 用真实用户 query 分布做 imitation；或以下游真人指标为奖励 | 仅在 Q0–Q1 不足时 |

### 5.4 记忆与缓冲初始化

- **对话历史** $h$：空
- **校准缓冲** $\mathcal{B}_{\mathrm{cal}}$：存放 $(h, a_t, u, \hat{u}, a, z)$ 供 Sim 更新
- **偏好缓冲** $\mathcal{B}_{\mathrm{pref}}$：存放 Tutor 偏好对
- **反思记忆** $\mathcal{M}$：结构化条目 `{topic, hypothesis, evidence, correction, expiry}`（Case 3 使用）

---

## 6. 四种情况的训练手段

记：$d$ 低 $\Leftrightarrow d < \tau_d$；$d$ 高 $\Leftrightarrow d \ge \tau_d$。

### 总表

| Case | 条件 | 诊断 | 主更新对象 | 是否允许自博弈训 Tutor |
|------|------|------|------------|------------------------|
| **1** | $d$ 低，$a=-$ | Sim 准，Tutor 差 | **Tutor** | ✅ 是 |
| **2** | $d$ 高，$a=+$ | 用户满意，Sim 漂 | **Sim（轻量）** | ❌ 否（或极小学习率巩固） |
| **3** | $d$ 高，$a=-$ | Sim–User 错位且策略差 | **先 Sim，再 Tutor** | ⏳ 仅校准后 |
| **4** | $d$ 低，$a=+$ | 对齐且满意 | 轻量巩固 / 跳过 | 通常否 |

> **关键修正（相对最初设想）**：当 $d$ 高且 $a=+$ 时，**不要**用当前偏掉的模拟器去大规模偏好训练 Tutor，否则会强化错误学生模型下的策略。正反馈应主要服务 **Sim 校准**（以及可选的真实偏好对 Tutor 的轻量更新）。

---

### 6.1 Case 1：$d$ 低，$a=-$  
**Sim 忠实，当前回复不佳 → 训练 Tutor**

#### 即时动作

1. 将 $(h, a_t^{\mathrm{bad}})$ 标为负例；若有用户改写建议或更优回复，收入正例。
2. 用真实 $u$ 更新 $z$（状态跟踪一步）。
3. 触发离线任务：**冻结（或慢更新）$\pi_{\mathrm{sim}}$**，开启自博弈补训 Tutor。

#### 训练手段

1. **构造偏好对**  
   - 在线：同一上下文下，采样多个 Tutor 候选 $\{a^{(i)}\}$，用规则评委 / 学习结果估计排序；或  
   - 离线：$\pi_{\mathrm{query}}$ 生成 query，$\pi_{\mathrm{tutor}}$ 与 $\pi_{\mathrm{sim}}$ 多轮交互，用学习相关奖励打分，形成 $(a_w, a_l)$。
2. **优化算法**：优先 **DPO**；若只有“好/坏”标量反馈可用 **KTO**；若担心 DPO 过拟合确定性偏好可用 **IPO**。  
   见 [DPO](./papers/dpo.md), [KTO](./papers/kto.md), [IPO](./papers/ipo.md)。
3. **奖励应学习者中心**：理解/知识提升、参与度、productive struggle、教学规范——与 [SSPA](./papers/sspa.md) 一致；知识状态估计可参考 LLMKT 思路 [Scarlatos](./papers/scarlatos-dissertation.md)。
4. **数据混合**：自博弈轨迹与真实负反馈轨迹混批，缓解分布漂移 [Calibrated Interactive RL](./papers/calibrated-interactive-rl.md)。

#### 参考论文（本步）

- [SSPA](./papers/sspa.md) — 模拟学生偏好对齐 Tutor  
- [DPO](./papers/dpo.md) / [KTO](./papers/kto.md) / [IPO](./papers/ipo.md) — 偏好优化工具  
- [Scarlatos](./papers/scarlatos-dissertation.md) — 学习结果作为奖励  
- [Calibrated Interactive RL](./papers/calibrated-interactive-rl.md) — 交互式训练与混批

---

### 6.2 Case 2：$d$ 高，$a=+$  
**用户满意，但模拟器偏离 → 校准 Sim，勿大改 Tutor**

#### 即时动作

1. 将真实 $u$ 作为监督目标：$(h, a_t) \rightarrow u$。
2. 更新 $z$：以真实回复为证据修正画像（偏好、风格、情绪）。
3. **关闭**“用 Sim 大规模训 Tutor”的门控，直到 $d$ 回落到阈值附近。
4. （可选）若有显式“喜欢这种讲法”标签，可写一条**真实偏好**轻量更新 Tutor（小步、低频率），但主任务仍是校准 Sim。

#### 训练手段

1. **SFT**：对 $\pi_{\mathrm{sim}}$ 做下一句用户话模仿：最大化 $\log \pi_{\mathrm{sim}}(u \mid h, a_t, z)$。  
   依据：[User LMs](./papers/user-lms.md), [Substance or Illusion?](./papers/substance-or-illusion.md)。
2. **偏好式校正（可选）**：构造 $u \succ \hat{u}$ 的 DPO 对，抑制旧模拟行为。  
   见 [DPO](./papers/dpo.md)。
3. **状态对齐**：若维护情绪/立场/知识头，用真实回复反推状态并做对齐奖励。  
   见 [HumanLM](./papers/humanlm.md)。
4. **Profile 更新**：用历史条件画像目标优化 profile generator。  
   见 [Who Am I?](./papers/who-am-i.md)。

#### 参考论文（本步）

- [User LMs](./papers/user-lms.md)  
- [Substance or Illusion?](./papers/substance-or-illusion.md)  
- [HumanLM](./papers/humanlm.md)  
- [Who Am I?](./papers/who-am-i.md)  
- [Calibrated Interactive RL](./papers/calibrated-interactive-rl.md) — 为何必须先降 simulator shift

---

### 6.3 Case 3：$d$ 高，$a=-$  
**Sim–User 错位，且用户不满意 → 先对齐 Sim，再训 Tutor**

这是最初设想中“尚未想清”的部分，建议固定为**校准协议**。

#### Phase I — 离线诊断（不问用户）

对历史 $h$、本轮 $(a_t, u, \hat{u})$ 与反馈做结构化反思，写入 $\mathcal{M}$：

```text
hypothesis: 知识估计过高 | 偏好（简洁/详细）错 | 情绪低估焦虑 | 节奏过快 ...
evidence:   用户原话摘要 / 行为标签
correction: 对 z 的建议修改
expiry:     验证后保留或丢弃
```

注意：反思是**假设生成**，必须由后续真实信号验证，避免错误记忆固化。

#### Phase II — 有限主动提问（预算 $k$）

提出低负担、可验证问题，例如：

- “刚才最不舒服的是：太难 / 太绕 / 例子不够 / 态度问题？”
- “更希望：直接提示 / 一步步引导 / 先看例子再做？”

将答案写入 $\mathcal{B}_{\mathrm{cal}}$ 与 $z$ 更新。

#### Phase III — 训练模拟器

与 Case 2 相同工具箱，但样本权重更高（错位严重）：

1. SFT on real $u$  
2. $u \succ \hat{u}$ 偏好优化  
3. 状态对齐 + profile RL（可选）  
   参考：[Who Am I?](./papers/who-am-i.md), [HumanLM](./papers/humanlm.md), [ThinkingUS](./papers/thinking-us.md)

#### Phase IV — 门控重开后训练 Tutor

当滑动窗口上 $d < \tau_d$（或校准分数达标）后：

1. 允许 Case 1 式自博弈  
2. 把 Case 3 中真实负反馈一并纳入 Tutor 偏好数据  
3. 仍保持 real/sim 混批 [Calibrated Interactive RL](./papers/calibrated-interactive-rl.md)

#### 参考论文（本步）

- [Calibrated Interactive RL](./papers/calibrated-interactive-rl.md)  
- [HumanLM](./papers/humanlm.md)  
- [ThinkingUS](./papers/thinking-us.md)  
- [Who Am I?](./papers/who-am-i.md)  
- [Valid Student Simulation](./papers/valid-student-simulation.md) — 校准目标应对照哪些维度

---

### 6.4 Case 4：$d$ 低，$a=+$  
**对齐且满意 → 跳过或轻量巩固**

#### 即时动作

1. 用 $u$ 轻微更新 $z$（正向轨迹也是状态证据）。
2. 可选：把 $(h, a_t)$ 标为弱正例，极低频率 KTO/DPO 巩固。  
3. **不触发**大规模自博弈，避免过拟合当前局部偏好。

#### 参考

- [KTO](./papers/kto.md)（适合稀疏散装的 desirable 信号）  
- 过更新风险：经验上由门控与学习率约束（工程原则）

---

## 7. 离线自博弈与查询生成

当门控允许（主要为 Case 1，或 Case 3 校准完成后）：

### 7.1 流水线

1. $\pi_{\mathrm{query}}(z)$ 生成一批 query（或短课程脚本）  
2. $\pi_{\mathrm{tutor}}$ 与 $\pi_{\mathrm{sim}}(z)$ 多轮 rollout，得到轨迹 $\tau$  
3. **Preference Builder** 对轨迹/回复打分：  
   - 学习结果（做题、知识追踪）  
   - 参与 / 情绪稳定性  
   - 教学规范（是否泄题、是否脚手架）  
4. 构造偏好对，**DPO/KTO/IPO** 更新 $\pi_{\mathrm{tutor}}$  
5. $\pi_{\mathrm{sim}}$ 主要用真实用户缓冲更新；仅在需要时用“更逼真”的辅助目标

整体范式对齐 [SSPA](./papers/sspa.md)；交互式 on-policy 的必要性见 [Calibrated Interactive RL](./papers/calibrated-interactive-rl.md)。

### 7.2 $\pi_{\mathrm{query}}$ 控制目标

加权优化：

1. **覆盖**：$z$ 中不确定度高的知识点 / 偏好维度  
2. **可迁移**：与真实用户 query 分布不要偏离过远（用真实 query 回放正则）  
3. **安全与教学**：难度上限、防挫败、敏感内容过滤  

初期规则规划即可；证明 Tutor 真有提升后再考虑训练 query 生成器。

---

## 8. 工程实现建议（MVP → 完整版）

### 8.1 MVP（建议先做 4–6 周验证）

1. Tutor：SFT + 规则/专家 DPO  
2. Sim：User-LM SFT + per-user $z$（提示或浅层适配，先不做大 RL）  
3. Query：规则 curriculum  
4. 在线：计算 $d$ 与 $a$，实现 Case 门控与缓冲  
5. 离线：夜间用**已校准** Sim 给 Tutor 做一轮 DPO  
6. Case 3：最多 2 个澄清问题 + 结构化 memory  

**必须先验证的两件事：**

- Sim 对真实下一句 / 行为标签的预测是否随交互变准  
- 用 Sim 训完的 Tutor，在**真实用户**上是否变好  

若第二项不成立，停止加大自博弈，先查奖励与 Sim 质量——这与 [Substance or Illusion?](./papers/substance-or-illusion.md)、[Valid Student Simulation](./papers/valid-student-simulation.md) 的警示一致。

### 8.2 完整版增强

- Profile RL + 状态对齐（[Who Am I?](./papers/who-am-i.md), [HumanLM](./papers/humanlm.md)）  
- 学习结果奖励（LLMKT 等，[Scarlatos](./papers/scarlatos-dissertation.md)）  
- Thinking-style user simulation（[ThinkingUS](./papers/thinking-us.md)）  
- 人格/风格条件生成（[Personality-aware Simulation](./papers/personality-aware-sim.md)）  
- Query 生成器轻量 RL  

---

## 9. 风险、门控与评估

### 9.1 主要风险

| 风险 | 表现 | 缓解 |
|------|------|------|
| Simulator-induced shift | 自博弈越训越偏 | 校准门控；real/sim 混批 [Calibrated Interactive RL](./papers/calibrated-interactive-rl.md) |
| Policy-induced shift | Tutor 改变后历史分布漂移 | 交互式 on-policy 轨迹，而非纯静态离线日志 |
| 谄媚模拟器 | Sim 学会“讨好当前 Tutor” | Sim 目标是拟合真人，不是最大化 Tutor 奖励 |
| 奖励黑客 | 追求表面好评 | 学习结果 + 教学规范多目标 |
| 隐私与伦理 | 学生对话与情绪数据 | 最小化采集、本地/加密、知情同意 |

### 9.2 建议评估指标

**模拟器**：语言学 / 行为 / 认知维度相对真人参考回复的一致性——见 [Substance or Illusion?](./papers/substance-or-illusion.md)；有效性讨论见 [Valid Student Simulation](./papers/valid-student-simulation.md)。

**Tutor**：真实用户上的学习增益、参与度、满意度、安全违规率；模拟器上的消融仅作辅助，不能替代真人评测。

**门控**：校准前后 $d$ 分布、Case 触发频率、自博弈被拒绝比例。

---

## 10. 参考文献索引

以下每篇均有单独简介，见 `papers/` 目录。

| 文档 | 论文 | 在本方法中的角色 |
|------|------|------------------|
| [sspa.md](./papers/sspa.md) | Beyond Human Preferences: Simulated-Student Preference Alignment for AI Tutors | 模拟学生偏好对齐 Tutor 的总体范式 |
| [substance-or-illusion.md](./papers/substance-or-illusion.md) | Simulated Students in Tutoring Dialogues: Substance or Illusion? | 论证需训练模拟器；提供评估维度 |
| [who-am-i.md](./papers/who-am-i.md) | Who Am I? History-Aware Profiles for Student Simulation | 历史画像 + 条件模拟 |
| [personality-aware-sim.md](./papers/personality-aware-sim.md) | Personality-aware Student Simulation for Conversational ITS | 认知+人格画像条件生成 |
| [valid-student-simulation.md](./papers/valid-student-simulation.md) | Towards Valid Student Simulation with LLMs | “有效模拟”的概念边界 |
| [scarlatos-dissertation.md](./papers/scarlatos-dissertation.md) | Towards Realistic Simulated Students（Scarlatos） | SMART、LLMKT、用学习结果训 Tutor |
| [calibrated-interactive-rl.md](./papers/calibrated-interactive-rl.md) | Calibrated Interactive RL with Aligned Simulator | 分布漂移理论与校准+交互式 RL |
| [humanlm.md](./papers/humanlm.md) | HumanLM: State Alignment Beats Response Imitation | 状态对齐优于纯回复模仿 |
| [user-lms.md](./papers/user-lms.md) | Flipping the Dialogue: User Language Models | 专用 User LM 做模拟器基座 |
| [thinking-us.md](./papers/thinking-us.md) | Thinking Alignment of Scenario-Oriented User Simulation | 用户思维过程对齐 |
| [dpo.md](./papers/dpo.md) | Direct Preference Optimization | Tutor/Sim 偏好优化默认算法 |
| [kto.md](./papers/kto.md) | KTO: Kahneman-Tversky Optimization | 二元好/坏反馈下的对齐 |
| [ipo.md](./papers/ipo.md) | IPO (ΨPO identity mapping) | DPO 的稳健替代之一 |

---

## 附录：与框架图的对应关系

| 图分区 | 本文章节 |
|--------|----------|
| ① 三大核心模块 | §2 |
| ② A. 在线师生交互 | §2, §4 |
| ③ C. 离线经验环 | §7 |
| ④ B. 四种 Case 门控与训练 | §6 |
| Initialization（文中另述） | §5 |

框架图文件：

- [`assets/framework_zh.svg`](./assets/framework_zh.svg)（中文，矢量）
- [`assets/framework_zh.png`](./assets/framework_zh.png)（中文，预览图）
