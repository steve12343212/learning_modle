# 经验驱动个性化教学对话系统

方法文档见 [METHOD.md](./METHOD.md)。配套框架图：[`assets/framework_zh.svg`](./assets/framework_zh.svg)。

## 技术约定

| 组件 | 实现 |
|------|------|
| Tutor / Sim | 本地开源模型 + LoRA（SFT / DPO）；无权重时可用 stub 跑通流水线 |
| Query | OpenAI 兼容 API + 规则约束；无 key 时用 stub planner |

## 快速开始

```bash
cd experience-driven-tutoring
python -m venv .venv
# Windows: .venv\Scripts\activate
pip install -e ".[dev]"
# 可选训练依赖（需 GPU）: pip install -e ".[train]"

copy .env.example .env   # 填入 QUERY_API_KEY（可选）
python -m src.cli health
pytest -q
```

## 目录

```
src/
  schemas/   # Turn, State z, GateDecision, buffers
  tutor/     # 本地 Tutor 推理 + 安全规则
  sim/       # 本地 Sim 推理 + 行为标签 + 状态 z
  gate/      # d / a / Case1–4
  query/     # API Query planner
  offline/   # rollout + 偏好构建 + 自博弈 job
  online/    # FastAPI + 会话环
configs/default.yaml
scripts/     # 数据、训练、评测、在线模拟
tests/
data/raw/sample_dialogues.json
```

## 分步验收命令

### Step0 骨架
```bash
python -m src.cli health
pytest tests/test_schemas.py -q
```

### Step1 Tutor
```bash
python scripts/prepare_sft_data.py --input data/raw/sample_dialogues.json
python scripts/train_tutor_sft.py --dry-run
python scripts/eval_tutor_step1.py
```

### Step2 Sim
```bash
python scripts/train_sim_sft.py --dry-run
python scripts/eval_sim_step2.py
```

### Step3 门控
```bash
pytest tests/test_gate_cases.py -q
python scripts/eval_gate_replay.py
```

### Step4 在线环
```bash
python scripts/simulate_online_session.py
# 可选 API: python -m src.cli serve
```

### Step5 Query + 自博弈
```bash
python scripts/run_offline_self_play.py              # 应拒绝写入
python scripts/run_offline_self_play.py --calibrated # 应写入偏好
pytest tests/test_offline_gate.py -q
```

### Step6 非对称训练
```bash
python scripts/run_step6_train.py
# 真实 DPO（需校准 + 训练依赖）:
# python scripts/train_tutor_dpo.py --calibrated
```

### Step7 MVP 评测
```bash
python scripts/eval_mvp.py
# 查看 reports/mvp_gate_review.md
```

## 环境变量

| 变量 | 含义 |
|------|------|
| `QUERY_API_KEY` / `OPENAI_API_KEY` | Query 规划器 API |
| `EDT_BASE_MODEL` | 本地基座模型路径或 HF id |
| `EDT_CONFIG` | 配置文件路径（默认 `configs/default.yaml`） |

## 论文简介

见 [`papers/`](./papers/)。
