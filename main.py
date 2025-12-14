"""程序入口：仅负责启动系统，解耦启动逻辑"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from user_management.views.user_view import user_view
if __name__ == "__main__":
    # 启动用户信息管理系统
    user_view.run()