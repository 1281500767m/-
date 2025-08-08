# 导包 json
import json

# # 打开josn文件并获取文件流
# with open("../data/login.json", "r", encoding="utf-8") as f:
#     # 调用load方法加载文件流
#     data = json.load(f)
#     print("获取的数据为：", data)


"""
    问题：
    1。未经过封装无法在别的模块内使用
    2.数据存储文件有好几个，如果写死，在读取别的文件时无法使用
    解决:
    1.进行封装
    2.使用参数替换静态写死的文件名
"""


# # 使用函数进行封装  解决1
# def read_json():
#     # 打开josn文件并获取文件流
#     with open("../data/login.json", "r", encoding="utf-8") as f:
#         # 调用load方法加载文件流
#         data = json.load(f)


# 使用参数替换 静态文件名 解决2
class ReadJson(object):
    def __init__(self, filename):
        self.filepath = "../data/" + filename

    def read_json(self):
        # 打开josn文件并获取文件流
        with open(self.filepath, "r", encoding="utf-8") as f:
            # 调用load方法加载文件流
            return json.load(f)


if __name__ == "__main__":
    print(ReadJson("login.json").read_json())
