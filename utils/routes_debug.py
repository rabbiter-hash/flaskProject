# -*- encoding: utf-8 -*- 
# @Time: 2025/11/19 13:46
# @Author: 、一叶孤城
# @Email: 28104511@qq.com
# @File: routes_debug.py
# @IDE: PyCharm
# @Motto: ABC(Always Be Coding)

class RoutesDebug():
    @staticmethod
    def routes_debug(current_app):
        print('===================================【BEGIN】Routes Debug======================================')
        for rule in current_app.url_map.iter_rules():
            print(f'【ROUTES】===>{rule.rule} | 【ENDPOINT】===> {rule.endpoint} | 【METHODS】===> {rule.methods}')
        print('===================================【*END*】Routes Debug======================================')