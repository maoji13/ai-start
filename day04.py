"""D4 练习：类 + 异常处理 + JSON

今天学三件事：
1. 类（class）—— 把「数据」和「对数据的操作」装进同一个盒子
2. try/except —— 文件不存在时不崩溃，而是给个提示
3. json —— 把字典存成文件，下次读回来还能直接用

运行：python day04.py
"""

import json


# ==========================================================
# 第一件事：类
# ==========================================================
# 类是什么？一个盒子，里面装着数据 + 操作数据的方法。
# 一篇文档就是个盒子：数据 = 路径和正文，操作 = 读文件、数词频、做摘要。
#
# __init__ 是「造盒子」时自动调用的函数。
# self 代表「这个盒子自己」，self.path 就是「这个盒子的 path」。

class Document:
    def __init__(self, path):
        self.path = path          # 属性：文件路径
        self.text = ""            # 属性：文件内容，先空着

    def load(self):
        """读文件。文件不存在时不崩溃，而是打印提示。"""
        try:
            with open(self.path, "r", encoding="utf-8") as f:
                self.text = f.read()
            print(f"读取成功：{self.path}，共 {len(self.text)} 字")
        except FileNotFoundError:
            print(f"文件不存在：{self.path}（没崩溃，这就是 try/except 的作用）")

    def word_count(self):
        """统计每个字出现几次，返回字典。"""
        counts = {}

        # ---------- TODO：把那四行搬进来 ----------
        # 跟 D2、D3 一模一样，一个字都不用改。
        # 区别只是：text 换成了 self.text（盒子里的正文）。
        # 注意缩进：for 前面 8 个空格（函数体里再嵌一层）。
        #
        #   for ch in ....:
        #       if ch in ....:
        #           ....
        #       else:
        #           ....
        #
        for ch in self.text:
            if ch in counts:
                counts[ch] = counts[ch] + 1
            else:
                counts[ch] = 1

        return counts

    def summary(self, top_n=5):
        """打印出现最多的几个字。"""
        pairs = sorted(self.word_count().items(), key=lambda p: p[1], reverse=True)
        print(f"前 {top_n} 高频字：")
        for ch, cnt in pairs[:top_n]:
            if ch.strip() == "":
                continue
            print(f"  {ch} {cnt}")


# ==========================================================
# 第二件事：用这个类
# ==========================================================

doc = Document("data/note.txt")   # 造一个盒子
doc.load()                        # 让它读文件
doc.summary()                     # 让它数词频

# 故意读一个不存在的文件，看看 try/except 的效果
bad = Document("data/不存在.txt")
bad.load()


# ==========================================================
# 第三件事：JSON
# ==========================================================
# json 是一种文本格式，长得跟 Python 字典几乎一样。
# 作用：把字典存成文件，下次读回来还能直接当字典用。

data = {
    "name": "人工智能笔记",
    "chars": len(doc.text),
    "top": doc.word_count(),
}

with open("data/report.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print("已保存 data/report.json")

with open("data/report.json", "r", encoding="utf-8") as f:
    back = json.load(f)
print("读回来：", back["name"], back["chars"], "字")
