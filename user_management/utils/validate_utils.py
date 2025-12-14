"""数据校验工具类：提供通用的校验方法，解耦校验逻辑"""

import re

def is_empty_str(s: str) -> bool:
    """判断字符串是否为空或仅含空格"""
    return s is None or s.strip() == ""

def is_valid_age(age: int) -> bool:
    """校验年龄是否合法（1-150岁）"""
    return age is not None and 1 <= age <= 150

def is_valid_email(email: str) -> bool:
    """简单校验邮箱格式"""
    if is_empty_str(email):
        return False
    # 简单的邮箱正则匹配
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None