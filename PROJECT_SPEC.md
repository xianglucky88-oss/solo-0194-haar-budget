# Haar Budget 算法规格

输入有限实值矩阵，两边长为二的整数次幂，可采用长方形。二维 Haar 把系数按层及子带组织。截断按绝对值和坐标顺序取舍；启用保均值时为直流系数优先保留槽位。包可逆还原近似图，并以被丢弃系数平方和复核平方重建误差。

## 模块索引

| 模块 | 职责 |
| --- | --- |
| `haarbudget/average.py` | 实现 `global_average` 对应的运算。 |
| `haarbudget/band_energy.py` | 实现 `band_energy` 对应的运算。 |
| `haarbudget/bitplane.py` | 实现 `band_at` 对应的运算。 |
| `haarbudget/certificate.py` | 实现 `verify` 对应的运算。 |
| `haarbudget/colpass.py` | 实现 `columns` 对应的运算。 |
| `haarbudget/compress.py` | 实现 `compress` 对应的运算。 |
| `haarbudget/coordinates.py` | 实现 `entries` 对应的运算。 |
| `haarbudget/dimensions.py` | 实现 `power_of_two`、`matrix` 对应的运算。 |
| `haarbudget/energy.py` | 实现 `energy` 对应的运算。 |
| `haarbudget/footprint.py` | 实现 `replacements` 对应的运算。 |
| `haarbudget/forward.py` | 实现 `transform` 对应的运算。 |
| `haarbudget/inverse.py` | 实现 `invert` 对应的运算。 |
| `haarbudget/levels.py` | 实现 `levels` 对应的运算。 |
| `haarbudget/line.py` | 实现 `forward`、`backward` 对应的运算。 |
| `haarbudget/mse.py` | 实现 `error` 对应的运算。 |
| `haarbudget/ordering.py` | 实现 `by_importance` 对应的运算。 |
| `haarbudget/packet.py` | 实现 `Packet` 对应的运算。 |
| `haarbudget/pair.py` | 实现 `split`、`join` 对应的运算。 |
| `haarbudget/per_band.py` | 实现 `slots` 对应的运算。 |
| `haarbudget/progressive.py` | 实现 `progressive` 对应的运算。 |
| `haarbudget/quota.py` | 实现 `budget_for` 对应的运算。 |
| `haarbudget/rate.py` | 实现 `payload_items` 对应的运算。 |
| `haarbudget/rectangular.py` | 实现 `transpose` 对应的运算。 |
| `haarbudget/repetition.py` | 实现 `constant` 对应的运算。 |
| `haarbudget/rowpass.py` | 实现 `rows` 对应的运算。 |
| `haarbudget/signals.py` | 实现 `alternating` 对应的运算。 |
| `haarbudget/threshold.py` | 实现 `truncate` 对应的运算。 |
| `haarbudget/unpack.py` | 实现 `decompress` 对应的运算。 |
| `haarbudget/update.py` | 实现 `apply` 对应的运算。 |
| `haarbudget/update_check.py` | 实现 `update_check` 对应的运算。 |
