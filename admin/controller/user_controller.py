# -*- encoding: utf-8 -*- 
# @Time: 2025/11/19 14:13
# @Author: 、一叶孤城
# @Email: 28104511@qq.com
# @File: user_controller.py
# @IDE: PyCharm
# @Motto: ABC(Always Be Coding)


class UserController:

    @staticmethod
    def handle_user_login(form_data):
        """传递给service进行处理"""
        return UserService.handle_user_login(form_data)
