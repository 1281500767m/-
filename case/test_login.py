"""
    目标：完成登录业务层实现  -- 验证码登录
"""

# 导包 unittest ApiLogin
import unittest
# 导入封装好的接口对象
from api.api_login import ApiLogin


# 新建测试类
class TestLogin(unittest.TestCase):
    # 新建测试方法
    def test_login(self):
        # 暂时存放数据 url mobile captcha
        url = "https://dev1.ddyy123.cn//addons/cms/api.login/mobilelogin"
        mobile = "15896718414"
        captcha = "3188"


        # 调用登录方法
        s = ApiLogin().api_post_login(url, mobile, captcha)
        print("查看响应结果：", s.json())

        # 断言 响应信息 及 状态码
        self.assertEquals("登录成功", s.json()['msg'])

        # 断言响应状态码
        self.assertEquals(200, s.status_code)


if __name__ == '__main__':
    unittest.main()


"""
'token': 'd450d9e0-3410-420b-8122-255411400b4f'
"""