# A183161：为什么余数永远不是 3？

Chain.Ren · 独立研究 · 2026-11-27

给出一个从低位读二进制的八状态自动机，完整确定 [A183161](https://oeis.org/A183161) 的模 4 余数。奇数项恰对应没有相邻 1 的下标，被 4 整除的项所占自然密度为 1。

[证明和状态表](PROOF.md) · [证书](verify.py) · [来源](SOURCES.md) · [公开版本与时间](https://github.com/Asakitan/oeis-a183161/releases/tag/proof-v1.0.0) · [引用](CITATION.cff) · [MIT](LICENSE)。运行 `python -B verify.py`（Python 3.8+，启用断言）。
