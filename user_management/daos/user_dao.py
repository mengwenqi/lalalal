"""用户数据访问层：仅负责数据的CRUD，不包含业务逻辑"""

from user_management.models.user import User

class UserDao:
    def __init__(self):
        # 用字典模拟数据库表，key=user_id，value=User对象（线程安全）
        self.user_storage = {}
        # 模拟自增ID
        self.next_id = 1

    def add_user(self, user: User) -> int:
        """添加用户，返回生成的用户ID"""
        if user.user_id is None:
            user.user_id = self.next_id
            self.next_id += 1
        self.user_storage[user.user_id] = user
        return user.user_id

    def get_user_by_id(self, user_id: int) -> User | None:
        """根据ID查询用户"""
        return self.user_storage.get(user_id)

    def get_all_users(self) -> list[User]:
        """查询所有用户"""
        return list(self.user_storage.values())

    def update_user(self, user: User) -> bool:
        """更新用户信息，返回是否更新成功"""
        if user.user_id not in self.user_storage:
            return False
        self.user_storage[user.user_id] = user
        return True

    def delete_user(self, user_id: int) -> bool:
        """删除用户，返回是否删除成功"""
        if user_id in self.user_storage:
            del self.user_storage[user_id]
            return True
        return False

# 单例模式：整个程序共用一个UserDao实例（模拟数据库连接池）
user_dao = UserDao()