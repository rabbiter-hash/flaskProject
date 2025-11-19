# -*- encoding: utf-8 -*- 
# @Time: 2025/11/19 14:52
# @Author: 、一叶孤城
# @Email: 28104511@qq.com
# @File: password_generator.py
# @IDE: PyCharm
# @Motto: ABC(Always Be Coding)

from werkzeug.security import generate_password_hash


class PasswordGenerator:
    @staticmethod
    def generate_password_hash(password):
        return generate_password_hash(password)

print(PasswordGenerator.generate_password_hash('123456'))