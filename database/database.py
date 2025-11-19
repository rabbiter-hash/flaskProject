# -*- encoding: utf-8 -*- 
# @Time: 2025/11/19 14:30
# @Author: 、一叶孤城
# @Email: 28104511@qq.com
# @File: database.py
# @IDE: PyCharm
# @Motto: ABC(Always Be Coding)

import pymysql
import pymysql.cursors
from config import AdminTableConfig as admtbconfig, DatabaseConfig as dbconfig

class Database:
    __table_users__ = admtbconfig.ADMIN_TABLE_USER

    @classmethod
    def connect(cls):
        connection = pymysql.connect(
            host=dbconfig.DB_HOST,
            user=dbconfig.DB_USER,
            password=dbconfig.DB_PASSWORD,
            db=dbconfig.DB_NAME,
            charset=dbconfig.DB_CHARSET,
            autocommit=True,
            cursorclass=pymysql.cursors.DictCursor
        )

        return connection

