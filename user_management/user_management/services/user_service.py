"""用户业务逻辑层：处理业务规则，调用数据访问层，不直接和用户交互"""

from user_management.models.user import User
from user_management.daos.user_dao import user_dao
from user_management.utils.validate_utils import is_empty_str, is_valid_age, is_valid_email

class UserService:
    def register_user(self, username: str, age: int, email: str) -> tuple[bool, str, int]:
        """
        注册用户（包含业务校验）
        :return: (是否成功, 提示信息, 用户ID)
        """
        # 业务规则校验
        if is_empty_str(username):
            return False, "用户名不能为空", 0
        if not is_valid_age(age):
            return False, "年龄必须在1-150之间", 0
        if not is_valid_email(email):
            return False, "邮箱格式不正确", 0

        # 调用数据访问层添加用户
        user = User(username=username, age=age, email=email)
        user_id = user_dao.add_user(user)
        return True, "用户注册成功", user_id

    def get_user_info(self, user_id: int) -> tuple[bool, str, User | None]:
        """查询用户信息"""
        if user_id <= 0:
            return False, "用户ID必须大于0", None
        user = user_dao.get_user_by_id(user_id)
        if not user:
            return False, "用户不存在", None
        return True, "查询成功", user

    def get_all_users(self) -> list[User]:
        """获取所有用户"""
        return user_dao.get_all_users()

    def delete_user(self, user_id: int) -> tuple[bool, str]:
        """删除用户"""
        if user_id <= 0:
            return False, "用户ID必须大于0"
        success = user_dao.delete_user(user_id)
        if success:
            return True, "删除成功"
        else:
            return False, "用户不存在"

# 实例化业务层对象
user_service = UserService()