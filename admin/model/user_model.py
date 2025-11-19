# -*- encoding: utf-8 -*- 
# @Time: 2025/11/19 14:29
# @Author: 、一叶孤城
# @Email: 28104511@qq.com
# @File: user_model.py
# @IDE: PyCharm
# @Motto: ABC(Always Be Coding)

from database import Database as db
import logging

class UserModel():
    @staticmethod
    def get_user_by_username(username):
        sql = f"""
            select * from {db.__table_users__} where username = %s;
        """
        try:
            with db.connect() as conn:
                with conn.cursor() as cursor:
                    cursor.execute(sql, [username])
                    result = cursor.fetchone()
                    return result

        except Exception as e:
            logging.error(f'【UserModel->get_user_by_username】:{e}')
            raise # 保留异常，交给上层处理


