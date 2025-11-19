# -*- encoding: utf-8 -*- 
# @Time: 2025/11/19 13:31
# @Author: 、一叶孤城
# @Email: 28104511@qq.com
# @File: index.py
# @IDE: PyCharm
# @Motto: ABC(Always Be Coding)

from flask import Blueprint

front = Blueprint('front', __name__)

@front.route('/')
def index():
    return 'success'