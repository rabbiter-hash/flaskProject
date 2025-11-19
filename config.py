# -*- encoding: utf-8 -*- 
# @Time: 2025/11/19 13:37
# @Author: 、一叶孤城
# @Email: 28104511@qq.com
# @File: config.py
# @IDE: PyCharm
# @Motto: ABC(Always Be Coding)
import os
from dotenv import load_dotenv

load_dotenv()

class BaseConfig():
    SECRET_KEY = os.getenv('SECRET_KEY', '123456')
    # SERVER_NAME = os.getenv('SERVER_NAME', 'www.thehomextra.com')

class DatabaseConfig():
    DB_HOST = os.getenv('DB_HOST', 'localhost')
    DB_USER = os.getenv('DB_USER', 'root')
    DB_PASSWORD = os.getenv('DB_PASSWORD', '123456')
    DB_NAME = os.getenv('DB_NAME', 'thehomextra')
    DB_CHARSET = os.getenv('DB_CHARSET', 'utf8mb4')

class BaseDirConfig():
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class AdminConfig():
    # 基础
    ADMIN_PATH = os.getenv('ADMIN_PATH', 'admin')
    ADMIN_URL = os.getenv('ADMIN_URL', '/admin')
    ADMIN_STATIC_URL = os.getenv('ADMIN_STATIC_URL', '/static')

    ADMIN_CONTROLLER_PATH = os.getenv('ADMIN_CONTROLLER_PATH', 'controller')
    ADMIN_MODEL_PATH = os.getenv('ADMIN_MODEL_PATH', 'model')
    ADMIN_SERVICE_PATH = os.getenv('ADMIN_SERVICE_PATH', 'service')
    ADMIN_TEMPLATE_PATH = os.getenv('ADMIN_TEMPLATE_PATH', 'templates')
    ADMIN_IMAGE_PATH = os.getenv('ADMIN_IMAGE_PATH', 'images')
    ADMIN_STATIC_PATH = os.getenv('ADMIN_STATIC_PATH', 'static')
    ADMIN_CSS_PATH = os.getenv('ADMIN_CSS_PATH', 'css')
    ADMIN_JS_PATH = os.getenv('ADMIN_JS_PATH', 'js')

    # 目录
    ADMIN_DIR = os.path.join(BaseDirConfig.BASE_DIR, ADMIN_PATH)
    ADMIN_CONTROLLER_DIR = os.path.join(ADMIN_DIR, 'controller')
    ADMIN_MODEL_DIR = os.path.join(ADMIN_DIR, 'model')
    ADMIN_SERVICE_DIR = os.path.join(ADMIN_DIR, 'service')
    ADMIN_IMAGE_DIR = os.path.join(ADMIN_DIR, 'images')
    ADMIN_TEMPLATE_DIR = os.path.join(ADMIN_DIR, ADMIN_TEMPLATE_PATH)
    ADMIN_STATIC_DIR = os.path.join(ADMIN_DIR, ADMIN_STATIC_PATH)

    # 端点
    ADMIN_STATIC_ENDPOINT = ADMIN_PATH + '.static'
    ADMIN_DASHBOARD_ENDPOINT = ADMIN_PATH + '.dashboard'
    ADMIN_LOGIN_ENDPOINT = ADMIN_PATH + '.login'
    ADMIN_LOGOUT_ENDPOINT = ADMIN_PATH + '.logout'
    ADMIN_REGISTER_ENDPOINT = ADMIN_PATH + '.register'
    ADMIN_RESET_ENDPOINT = ADMIN_PATH + '.reset'
    ADMIN_FORGOT_ENDPOINT = ADMIN_PATH + '.forgot'

print(AdminConfig.ADMIN_IMAGE_DIR)
print(type(AdminConfig.ADMIN_IMAGE_PATH))
class AdminTableConfig():
    ADMIN_TABLE_USER = 'users'