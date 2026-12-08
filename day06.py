"""D6 练习：PyTorch 张量

今天学三件事：
1. 张量是什么 —— 跟 numpy 数组几乎一样，但能跑在 GPU 上、能自动求导
2. 常用操作 —— shape / reshape / 转置 / 矩阵乘 / .to(device)
3. softmax —— numpy 手写一遍，再和 torch.softmax 对比

运行：python day06.py
"""

import numpy as np
import torch


# ==========================================================
# 第一件事：创建张量，看 shape
# ==========================================================
a = torch.tensor([[1, 2, 3],
                  [4, 5, 6]])
print("a =")
print(a)
print("shape:", a.shape)          # 2 行 3 列
print("dtype:", a.dtype)          # 数据类型
print()

b = torch.zeros(2, 3)             # 全 0
c = torch.ones(2, 3)              # 全 1
d = torch.randn(2, 3)             # 标准正态分布随机数
print("zeros / ones / randn 的 shape 都是:", b.shape, c.shape, d.shape)
print()


# ==========================================================
# 第二件事：reshape / 转置 / 矩阵乘
# ==========================================================
x = torch.arange(6)               # [0,1,2,3,4,5]
print("原始 x:", x.tolist(), "shape:", x.shape)

x2 = x.reshape(2, 3)              # 变成 2 行 3 列
print("reshape(2,3) 后:")
print(x2)

x3 = x2.T                         # 转置：2x3 → 3x2
print("转置后 shape:", x3.shape)

m1 = torch.ones(2, 3)
m2 = torch.ones(3, 4)
result = m1 @ m2                  # @ 是矩阵乘：2x3 乘 3x4 = 2x4
print("矩阵乘 2x3 @ 3x4 → shape:", result.shape)
print()

# to(device)：有 GPU 就搬到 GPU，没有就留在 CPU
device = "cuda" if torch.cuda.is_available() else "cpu"
print("当前设备:", device)
a_dev = a.to(device)
print("搬过去之后:", a_dev.device)
print()


# ==========================================================
# 第三件事：softmax —— numpy 手写 vs torch 内置（TODO 你来填）
# ==========================================================
# softmax 把一组数变成概率：每个值 exp 之后除以总和，结果加起来 = 1
# 为什么要减最大值？防止 exp 数字太大溢出，结果不变但更稳定。

scores = np.array([2.0, 1.0, 0.1])

# 手写 softmax（numpy 版）：下面三行 TODO，自己填
# 提示：
#   e = np.exp(scores - scores.max())
#   s = e / e.sum()
# ---------- TODO 1：把上面两行写进来 ----------
e = np.exp(scores - scores.max())
s = e / e.sum()



# torch 版：一行搞定
s_torch = torch.softmax(torch.tensor(scores), dim=0).numpy()

print("numpy 手写:", s)
print("torch 内置:", s_torch)
print()

# 验证两者一样（差不多相等就算对）
if s is not None and np.allclose(s, s_torch):
    print("两个结果一致，softmax 写对了")
else:
    print("还没填 TODO，填完再跑一次")
