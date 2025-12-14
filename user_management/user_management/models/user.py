"""用户数据模型：封装用户的属性和数据"""

class User:
    def __init__(self, user_id: int = None, username: str = None, age: int = None, email: str = None):
        self.user_id = user_id  # 用户ID（自增）
        self.username = username  # 用户名
        self.age = age  # 年龄
        self.email = email  # 邮箱

    def __str__(self):
        """自定义字符串输出，方便打印用户信息"""
        return f"User(ID: {self.user_id}, 用户名: {self.username}, 年龄: {self.age}, 邮箱: {self.email})"