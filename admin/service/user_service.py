# -*- encoding: utf-8 -*- 
# @Time: 2025/11/19 14:25
# @Author: 、一叶孤城
# @Email: 28104511@qq.com
# @File: user_service.py
# @IDE: PyCharm
# @Motto: ABC(Always Be Coding)

from cores import dymatic_importer
from config import AdminConfig as admconfig

UserModel = dymatic_importer.import_classes(
    base_path=admconfig.ADMIN_PATH,
    module_path=admconfig.ADMIN_MODEL_PATH,
    class_name='UserModel'
)

class UserService():
    @staticmethod
    def handle_user_login(form_data):
        # 先获取数据
        try:
            username = form_data.get('username', '').strip()
            password = form_data.get('password', '').strip()
            # 1. 数据清洗
            if not all([username, password]):
                return {
                    'valid': False,
                    'message': 'Username and password are required.'
                }

            # 2.验证用户是否存在
            exists_user = UserModel.get_user_by_username(username)
            if not exists_user:
                return {
                    'valid': False,
                    'message': 'User does not exist.'
                }
        except Exception as e:
            print('【UserService->handle_user_login】出现错误:{}'.format(e))
            raise e