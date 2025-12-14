"""用户表现层：仅负责和用户交互（命令行），调用业务逻辑层"""

from user_management.services.user_service import user_service

class UserView:
    def show_menu(self):
        """显示主菜单"""
        print("\n===== 用户信息管理系统 =====")
        print("1. 注册用户")
        print("2. 查询单个用户")
        print("3. 查询所有用户")
        print("4. 删除用户")
        print("0. 退出系统")
        print("============================")

    def register_user(self):
        """处理用户注册交互"""
        print("\n----- 注册用户 -----")
        username = input("请输入用户名：")
        age = input("请输入年龄：")
        email = input("请输入邮箱：")

        # 类型转换（简单异常处理）
        try:
            age = int(age)
        except ValueError:
            print("错误：年龄必须是数字！")
            return

        # 调用业务层
        success, msg, user_id = user_service.register_user(username, age, email)
        if success:
            print(f"{msg}，用户ID：{user_id}")
        else:
            print(f"失败：{msg}")

    def query_user(self):
        """处理查询单个用户交互"""
        print("\n----- 查询单个用户 -----")
        user_id = input("请输入用户ID：")
        try:
            user_id = int(user_id)
        except ValueError:
            print("错误：用户ID必须是数字！")
            return

        success, msg, user = user_service.get_user_info(user_id)
        if success:
            print(f"{msg}：{user}")
        else:
            print(f"失败：{msg}")

    def query_all_users(self):
        """处理查询所有用户交互"""
        print("\n----- 所有用户列表 -----")
        users = user_service.get_all_users()
        if not users:
            print("暂无用户数据")
        else:
            for user in users:
                print(user)

    def delete_user(self):
        """处理删除用户交互"""
        print("\n----- 删除用户 -----")
        user_id = input("请输入用户ID：")
        try:
            user_id = int(user_id)
        except ValueError:
            print("错误：用户ID必须是数字！")
            return

        success, msg = user_service.delete_user(user_id)
        print(msg)

    def run(self):
        """运行交互逻辑"""
        while True:
            self.show_menu()
            choice = input("请输入操作序号：")
            if choice == "1":
                self.register_user()
            elif choice == "2":
                self.query_user()
            elif choice == "3":
                self.query_all_users()
            elif choice == "4":
                self.delete_user()
            elif choice == "0":
                print("感谢使用，再见！")
                break
            else:
                print("错误：请输入有效的序号！")

# 实例化表现层对象
user_view = UserView()