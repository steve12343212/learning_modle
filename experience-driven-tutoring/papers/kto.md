# KTO: Model Alignment as Prospect Theoretic Optimization

- **文献**：Ethayarajh et al., 2024（Kahneman-Tversky Optimization）
- **常见链接**：检索 “KTO Ethayarajh arXiv” 或相关会议版本

## 一句话概括

在只有**二元 desirable / undesirable** 反馈（而非成对偏好）时，仍可对齐模型；灵感来自前景理论对得失不对称的刻画。

## 核心内容

- 许多真实产品日志只有点赞/点踩，难以构造高质量 pair。
- KTO 直接利用单条反馈更新策略，降低对配对数据的依赖。
- 常与 DPO 并列，作为偏好/反馈对齐工具箱的一部分（SSPA 亦将其列为兼容方法）。

## 与本方法的关系

适合 Case 4 的弱正例巩固，以及在线只有 👍/👎、缺少对比回复时的 Tutor/数据标注路径。
