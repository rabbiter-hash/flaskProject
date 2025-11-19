# -*- encoding: utf-8 -*- 
# @Time: 2025/11/19 13:31
# @Author: 、一叶孤城
# @Email: 28104511@qq.com
# @File: back.py
# @IDE: PyCharm
# @Motto: ABC(Always Be Coding)


from flask import (Blueprint, session, redirect, send_from_directory,
                   request, render_template, url_for)
from config import AdminConfig as admconfig
from cores import dymatic_importer

UserController = dymatic_importer.import_classes(
    base_path=admconfig.ADMIN_PATH,
    module_path=admconfig.ADMIN_CONTROLLER_PATH,
    class_name='UserController'
)

back = Blueprint(
    admconfig.ADMIN_PATH,
    __name__,
    url_prefix=admconfig.ADMIN_URL,
    template_folder=admconfig.ADMIN_TEMPLATE_DIR,
    static_folder=admconfig.ADMIN_STATIC_DIR,
    static_url_path=admconfig.ADMIN_STATIC_URL,
)

# 注入全局变量
@back.context_processor
def inject_admin_configuration():
    return {
        'ADMIN_LOGIN_ENDPOINT': admconfig.ADMIN_LOGIN_ENDPOINT,
        'ADMIN_REGISTER_ENDPOINT': admconfig.ADMIN_REGISTER_ENDPOINT,
        'ADMIN_FORGOT_ENDPOINT': admconfig.ADMIN_FORGOT_ENDPOINT,
        'ADMIN_RESET_ENDPOINT': admconfig.ADMIN_RESET_ENDPOINT,
        'ADMIN_LOGOUT_ENDPOINT': admconfig.ADMIN_LOGOUT_ENDPOINT,
        'ADMIN_STATIC_ENDPOINT': admconfig.ADMIN_STATIC_ENDPOINT,
        'ADMIN_CSS_PATH': admconfig.ADMIN_CSS_PATH,
        'ADMIN_JS_PATH': admconfig.ADMIN_JS_PATH,
    }

# 后台images发送路由
@back.route('/images/<path:filename>')
def admin_images(filename):
    """
        send_from_directory第一个参数是需要屋里路径
    """
    return send_from_directory(admconfig.ADMIN_IMAGE_DIR, filename)

@back.route('/')
def admin_index():
    if not 'username' in session:
        return redirect(url_for(admconfig.ADMIN_LOGIN_ENDPOINT))
    return render_template('dashboard.html')

@back.route('/dashboard')
def dashboard():
    if not 'username' in session:
        return redirect(url_for(admconfig.ADMIN_LOGIN_ENDPOINT))
    return render_template('dashboard.html')

@back.route('/login')
def login():
    if request.method == "GET":
        return render_template('login.html')
    if request.method == "POST":
        return UserController.handle_user_login(request.form)

