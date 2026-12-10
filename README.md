# Haar Budget

把嵌入矩阵转成正交 Haar 细节带，在系数容量内交付可还原的稀疏表示与失真预算。

## Linux 运行

使用 Python **3.11.2**，仅依赖标准库。在仓库根目录执行以下命令。

```sh
python3 --version
python3 -m compileall -q haarbudget
python3 -m haarbudget.demo all
```

## Python 接口

```python
from haarbudget import compress, decompress, verify
matrix = ((2, 3, 5, 6), (1, 4, 1, 2))
packet = compress(matrix, 3)
assert len(decompress(packet)) == 2 and verify(matrix, packet)
```

## 工作流

| 命令 | 验证内容 |
| --- | --- |
| `python3 -m haarbudget.demo transform` | 非方形偶数幂矩阵各层分解和逆变换 |
| `python3 -m haarbudget.demo budget` | 限量选择全局细节系数与稳定并列 |
| `python3 -m haarbudget.demo energy` | 核对正交域系数损失与像素域误差 |
| `python3 -m haarbudget.demo progressive` | 按系数优先顺序逐步细化还原 |
| `python3 -m haarbudget.demo signals` | 同行差分和列差分在矩形中有可解释作用 |
| `python3 -m haarbudget.demo updates` | 新矩阵与旧压缩重新比较需要更新的系数 |

输入约束及模块索引见 [PROJECT_SPEC.md](PROJECT_SPEC.md)。
