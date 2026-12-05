# 文献与核查记录

核查日期：2026-12-05。本表是定向阅读记录，不是穷尽文献检索或正确性认证。本文统一使用总人数 $N=k+1$；原文的字母可能不同。

## 主要来源

| 编号 | 文献 | 本项目的用途与状态 |
|---|---|---|
| R1 | Perarnau–Serra, *The Lonely Runner Conjecture turns 60*, [arXiv:2409.20160](https://arxiv.org/abs/2409.20160)；[期刊 DOI](https://doi.org/10.1016/j.cosrev.2025.100798) | 基础归约、小人数方法与紧例的综述；其历史进度不能当作 2026 年末最新状态 |
| R2 | Rosenfeld, *The lonely runner conjecture holds for eight runners*, [arXiv:2509.14111v2](https://arxiv.org/html/2509.14111v2)；[期刊 DOI](https://doi.org/10.1090/mcom/4243) | 速度界和模素数整除条件结合的框架；8 人论文已有期刊页面 |
| R3 | Trakulthongchai, *Nine and ten lonely runners*, [arXiv:2511.22427v2](https://arxiv.org/html/2511.22427v2)；[期刊页面](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v33i2p46) | 第 2 节的条件性乘积界，第 3 节的筛选与见证提升；2026-06-05 发表 |
| R4 | Sungkawichai–Trakulthongchai, *Eleven, twelve, and thirteen lonely runners*, [arXiv:2604.23906v3](https://arxiv.org/html/2604.23906v3) | 命题 1.4 要求 $k+1$ 和相应模数均为奇素数；不能直接令 $k=19$ 使用。此处按预印本记录 |
| R5 | Allikvere, *Fourteen and fifteen lonely runners*, [arXiv:2609.02604v2](https://arxiv.org/html/2609.02604v2) | 合数人数、强制因子、提升分解和少数例外平移；此处按预印本记录 |
| R6 | Silver, *The lonely runner conjecture for 19 runners and unconditional Lean 4 companion theorems*, [发布版本 k18-v1.0.0](https://github.com/silverdavi/lonely-runner/releases/tag/k18-v1.0.0)；[Zenodo DOI](https://doi.org/10.5281/zenodo.24822931) | 2026-12-04 的公开证明主张；本项目未独立复算，不将作者审计标签当作第三方确认 |

R3 引用的 Malikiosis–Santos–Schymura 有限检查定理是基线的来源；本轮使用的是 R3 的转述和公式，尚未逐行审核原定理及完整依赖。

## 19 人资料的具体边界

本轮读取的 R6 `k18` 分支头为 `ce90a919f375cc6b2a72b9d4efe2ee3a8791472a`。

- [固定版本 README](https://github.com/silverdavi/lonely-runner/blob/ce90a919f375cc6b2a72b9d4efe2ee3a8791472a/README.md) 描述乘积界、102 个素数整除条件及其计算假设 H5。
- [固定版本 LedgerK18.lean](https://github.com/silverdavi/lonely-runner/blob/ce90a919f375cc6b2a72b9d4efe2ee3a8791472a/lean/LonelyRunner/LedgerK18.lean) 中 `lrc18_of_arrows_ledger` 接受 `hprod`、`hD`、`hq` 三类显式假设。
- `zero sorry` 表示这些声明没有以 `sorry` 留洞；它不意味着输入假设均已在同一形式系统中无条件建立。
- 上述观察不等于发现原论文错误。完整的计算机辅助证明可以结合纸面论证和外部检查，但必须逐项审查其连接与完备性。

对 20 人，本轮未找到可核实的完整公开证明。检索没有命中不等于不存在未索引工作，也不能用于宣称优先权。

## 本项目使用原则

原文链接是数学来源；本仓库代码为当前研究新写的检查实现，没有复制外部搜索引擎或 Lean 文件。后续若移植外部代码或证书，须先检查具体版本和许可，保留署名、版本与校验和。
