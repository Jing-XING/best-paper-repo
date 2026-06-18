# 三篇论文期刊投递计划表（2026）

更新日期：2026-05-13  
目标：会议未中或主动转期刊时使用；当前按用户指定路线：P1/P2 首投 IEEE TNSM，P3 首投 EAAI。  
口径：期刊为滚动投稿，一般没有摘要截止/全文截止；周期信号只能作为估计，不保证单篇稿件周期。

## 总体策略

| 优先级 | 论文 | 首投期刊 | 备选顺序 | 核心策略 |
|---:|---|---|---|---|
| 1 | P1 确定性/队列感知路由 | IEEE Transactions on Network and Service Management | Computer Communications -> Computer Networks -> Ad Hoc Networks | 把路由问题写成服务保障、SLA、网络管理和时延违约控制问题 |
| 2 | P2 数字孪生边缘调度 | IEEE Transactions on Network and Service Management | Future Generation Computer Systems -> Journal of Network and Computer Applications -> Cluster Computing | 把数字孪生写成网络服务管理闭环，突出异常恢复、重部署和 SLA 保障 |
| 3 | P3 多模态意图/OOD 鲁棒性 | Engineering Applications of Artificial Intelligence | Expert Systems with Applications -> Pattern Recognition Letters -> IEEE TMM -> Information Fusion | 写成工程 AI 应用中的多模态鲁棒性评测，不写成强 KG-OOD 方法 |

## P1 期刊投递计划

| 项目 | 内容 |
|---|---|
| 当前题目 | 面向确定性与时延约束网络的队列感知鲁棒路由方法 |
| 首投期刊 | IEEE Transactions on Network and Service Management |
| 简称 | IEEE TNSM |
| 定位写法 | delay-constrained network service management / SLA-aware robust routing / queue-aware service assurance |
| 必须压住的 claim | 队列感知路由能降低时延违约概率，并在服务保障和网络管理视角下维持可接受控制开销 |
| 主要风险 | 如果只像普通路由算法，可能被认为不够 network/service management；需要把 SLA、服务保障、运维管理指标写清楚 |
| 备选顺序 | Computer Communications -> Computer Networks -> Ad Hoc Networks |

## P2 期刊投递计划

| 项目 | 内容 |
|---|---|
| 当前题目 | 数字孪生驱动的边缘网络异常感知、服务重部署与异构任务协同调度框架 |
| 首投期刊 | IEEE Transactions on Network and Service Management |
| 简称 | IEEE TNSM |
| 定位写法 | digital-twin-assisted network service management / anomaly-aware service redeployment / SLA-aware edge orchestration |
| 必须压住的 claim | 数字孪生状态镜像、异常感知、服务重部署和异构任务调度构成网络服务管理闭环，并改善恢复时间、SLA violation 和调度收益 |
| 主要风险 | 容易被认为是模块堆叠；必须突出统一管理闭环、可验证指标和场景边界 |
| 备选顺序 | Future Generation Computer Systems -> Journal of Network and Computer Applications -> Cluster Computing |

## P3 期刊投递计划

| 项目 | 内容 |
|---|---|
| 当前题目 | 多模态意图识别在 OOD 与模态扰动下的鲁棒性边界：任务图增强的分类收益与检测权衡 |
| 首投期刊 | Engineering Applications of Artificial Intelligence |
| 简称 | EAAI |
| 定位写法 | engineering-oriented multimodal AI robustness evaluation / OOD-aware intent recognition / modality perturbation analysis |
| 必须压住的 claim | 多模态意图识别在 OOD、缺失模态、噪声模态、scorer 选择和 task-graph smoothing 下存在分类收益与检测性能 trade-off |
| 主要风险 | 不要声称任务图是强 OOD 提升方法；EAAI 更偏工程应用，需要把场景价值和可复现实验协议写清楚 |
| 备选顺序 | Expert Systems with Applications -> Pattern Recognition Letters -> IEEE Transactions on Multimedia -> Information Fusion |

## 期刊总表

| 论文 | 推荐层级 | 期刊 | 适配理由 | 速度/周期信号 | 主要风险 |
|---|---|---|---|---|---|
| P1 | 首投 | IEEE Transactions on Network and Service Management | 如果稿件改成网络管理、服务保障、自愈和 SLA 保障，更贴 TNSM | IEEE 页面显示常规投稿持续开放 | 门槛更高，普通路由算法稿容易被认为不够 network/service management |
| P1 | 备选 | Computer Communications | 覆盖网络协议、服务、建模、仿真、算法和边缘/云网络，适合路由与 QoS 类稿件 | 官网显示 first decision 约 2 天，decision after review 约 81 天，acceptance 约 174 天 | 需要把“确定性网络/时延约束”写成清晰网络问题，避免像普通 DRL 路由 |
| P1 | 备选 | Computer Networks | 计算机与电信网络综合刊，适合完整网络协议、架构、路由机制 | 官网显示 first decision 约 8 天，decision after review 约 78 天，acceptance 约 157 天 | 门槛略高于 Computer Communications，需要实验和 baseline 更完整 |
| P1 | 场景备选 | Ad Hoc Networks | 如果 P1 能落到无线、自组织、移动、传感或边缘网络路由，可考虑 | 官网显示 first decision 约 4 天，decision after review 约 51 天，acceptance 约 124 天 | 只有场景贴合 ad hoc/sensor/mobile 时才建议投 |
| P2 | 首投 | IEEE Transactions on Network and Service Management | 数字孪生、自愈、服务重部署、SLA 保障与 network/service management 高度相关 | IEEE 页面显示常规投稿持续开放 | 要求管理闭环和实际系统/实验更强，命中率不如应用型期刊 |
| P2 | 备选 | Future Generation Computer Systems | 覆盖分布式系统、云/IoT、大数据基础设施、资源管理和调度，适合 P2 的边缘闭环系统叙事 | 官网显示 IF 6.1、CiteScore 17.1；速度需以后续 Journal Insights 为准 | 需要弱化“大而全数字孪生框架”，突出资源调度和系统闭环证据 |
| P2 | 备选 | Journal of Network and Computer Applications | 覆盖网络与应用、云计算、IoT、移动计算，适合边缘网络应用型系统 | 官网显示 first decision 约 12 天，decision after review 约 103 天，acceptance 约 222 天 | 如果算法贡献弱，需要强调应用场景、系统收益和 trace replay |
| P2 | 备选 | Cluster Computing | 覆盖分布式计算、云/网格/数据中心、高性能网络与软件工具 | Springer scope 明确支持云、分布式系统和应用 | 需要把论文改成云边/集群调度系统，而不是纯网络管理框架 |
| P3 | 首投 | Engineering Applications of Artificial Intelligence | 覆盖 AI 工程应用，适合把多模态意图识别/OOD 鲁棒性写成应用智能系统评测 | 官网显示 rolling submission；具体审稿周期需以后续 Journal Insights 为准 | 需要突出工程应用价值，不能只像 NLP benchmark |
| P3 | 备选 | Expert Systems with Applications | 覆盖智能系统设计、测试、实现和应用，适合应用型多模态/OOD 分析 | 官网显示 first decision 约 7 天，decision after review 约 101 天，acceptance 约 187 天 | 需要写成 intelligent system/application，而不是纯 NLP benchmark |
| P3 | 备选 | Pattern Recognition Letters | 明确定位“快速发表 concise articles”，适合把 P3 写成多模态识别鲁棒性边界的短实证论文 | 官网显示 first decision 约 20 天，decision after review 约 116 天，acceptance 约 249 天 | 不适合过长系统论文；需要把贡献压成清晰的 pattern recognition / robustness study |
| P3 | 冲刺 | IEEE Transactions on Multimedia | 多媒体技术与应用范围内，适合多模态融合与鲁棒性 | IEEE 页面显示 scope 覆盖 multimedia technology and applications | 需要强多媒体贡献和更硬 baseline；当前 P3 不宜声称强 KG-OOD 方法 |
| P3 | 冲刺 | Information Fusion | 覆盖多源、多传感、多过程信息融合，适合多模态融合主题 | 官网显示 IF 15.5、CiteScore 24.1 | 门槛高；当前任务图贡献不足时不建议作为命中率路线 |

## 期刊投稿前改稿重点

| 论文 | 必改重点 |
|---|---|
| P1 | 把 Introduction 和 Evaluation 改成 SLA-aware service assurance 叙事；增加服务违约、控制开销、稳定性和管理可解释性指标 |
| P2 | 把 contribution 压成“异常感知-重部署-调度”的闭环管理系统；减少泛化数字孪生口号 |
| P3 | 把题目、摘要、贡献改成 engineering AI robustness evaluation；明确这是 trade-off study，不是新 SOTA 方法 |

## 来源

- IEEE Transactions on Network and Service Management: https://www.comsoc.org/eTNSM/
- Engineering Applications of Artificial Intelligence: https://www.sciencedirect.com/journal/engineering-applications-of-artificial-intelligence
- Computer Communications: https://www.sciencedirect.com/journal/computer-communications
- Computer Networks: https://www.sciencedirect.com/journal/computer-networks
- Ad Hoc Networks: https://www.sciencedirect.com/journal/ad-hoc-networks
- Future Generation Computer Systems: https://www.sciencedirect.com/journal/future-generation-computer-systems
- Journal of Network and Computer Applications: https://www.sciencedirect.com/journal/journal-of-network-and-computer-applications
- Cluster Computing: https://link.springer.com/journal/10586/aims-and-scope
- Pattern Recognition Letters: https://www.sciencedirect.com/journal/pattern-recognition-letters
- Expert Systems with Applications: https://www.sciencedirect.com/journal/expert-systems-with-applications
- IEEE Transactions on Multimedia: https://signalprocessingsociety.org/publications-resources/ieee-transactions-multimedia
- Information Fusion: https://www.sciencedirect.com/journal/information-fusion
