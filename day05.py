"""D5 练习：用 requests 调真实的网络接口

今天学三件事：
1. requests.get —— 向网站要数据
2. status_code —— 200 成功 / 401 没权限 / 429 请求太快
3. params —— 把参数拼进网址里

运行：python day05.py
"""

import requests
import json


# ==========================================================
# 第一件事：GET 请求，拉真实数据
# ==========================================================
# GitHub 是最经典的公开 API，不用注册就能调。
# 这一条是「拿 octocat 这个用户的仓库列表」。

url = "https://api.github.com/users/octocat/repos"
params = {"per_page": 20, "sort": "updated"}   # 要 20 条，按更新时间排

r = requests.get(url, params=params, timeout=15)

print("状态码:", r.status_code)
print("实际请求的网址:", r.url)      # 看 params 是怎么被拼到网址后面的
print()

repos = r.json()                     # 把返回的 JSON 文本变成 Python 列表
print("拉到了", len(repos), "条数据")
print("第一个仓库名:", repos[0]["name"])
print("它有多少星:", repos[0]["stargazers_count"])
print()


# ==========================================================
# 第二件事：存成 JSON（TODO —— 你来填）
# ==========================================================
# 这就是昨天 D4 学的 json.dump，一模一样。
# 把拉到的 repos 存成 data/repos.json 文件。
#
# 提示：
#   with open("data/repos.json", "w", encoding="utf-8") as f:
#       json.dump(????, f, ensure_ascii=False, indent=2)
#
# 问号处填什么？就是你想存的那个变量。

# TODO：在下面写两行（缩进从行首开始，4 个空格不用管，直接在最外层写）

with open("data/repos.json", "w", encoding="utf-8") as f:
    json.dump(repos, f, ensure_ascii=False, indent=2)


# ==========================================================
# 第三件事：故意造一个 401
# ==========================================================
# /user 这个接口需要登录才能看，我们没登录就去访问，
# 服务器会回 401（没权限）—— 看看它长什么样。

r2 = requests.get("https://api.github.com/user", timeout=15)
print("访问需要登录的接口，状态码:", r2.status_code)
print("服务器说:", r2.json().get("message"))
print()
print("200 = 成功，401 = 没带凭证，429 = 请求太频繁被限流")
