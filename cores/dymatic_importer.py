# -*- encoding: utf-8 -*- 
# @Time: 2025/11/19 13:48
# @Author: 、一叶孤城
# @Email: 28104511@qq.com
# @File: dymatic_importer.py
# @IDE: PyCharm
# @Motto: ABC(Always Be Coding)

import importlib
from typing import Dict, Any, Optional, Type


_module_cache: Dict[str, Any] = {}
_class_cache: Dict[str, Any] = {}

class DymaticImporter:
    """
        从指定路径导入模块和类的通用导入器
    """
    @staticmethod
    def import_module(base_path:str, module_path: str) -> Any:
        """
        导入模块的类方法
            Args:
                 base_path: 字符串类型，基础路径，如admin
                 module_path: 字符串类型，模块路径，如controller
            Returns:
                被导入的模块
            Raises:
                ImportError，导入失败时的错误。
        """
        # 构造完整的路径
        full_path = f'{base_path}.{module_path}'
        # 判定是否在缓存中，如果存在，就返回
        if full_path in _module_cache:
            return _module_cache[full_path]
        # 如果没有就尝试导入
        try:
            module = importlib.import_module(full_path)
            # 导入后直接存入缓存
            _module_cache[full_path] = module
            print(f'【DymaticImport->import_module】成功导入【{module}】')
            return module

        except ImportError as e:
            print(f'【DymaticImport->import_module】导入模块 {full_path} 失败！')
            raise ImportError(f"无法导入模块 {full_path}：{str(e)}")

    @staticmethod
    def import_classes(base_path:str, module_path: str, class_name:str) -> Any:
        """
        通用类导入器
        Args:
            base_path: 基础路径，如admin
            module_path: 模块路径如controller
            class_name: 模块下的类
        Returns:
            导入的类
        Raises:
            ImportError
            AttributeError
        """
        cache_key = f'{base_path}.{module_path}.{class_name}'
        if cache_key in _class_cache:
            return _class_cache[cache_key]

        # 尝试导入
        try:
            module = DymaticImporter.import_module(base_path, module_path)
            # 判定模块中是否有类
            if not hasattr(module, class_name):
                raise AttributeError(f"【DymaticImporter->import_classes】模块{base_path}.{module_path} 不存在类 {class_name}")

            class_obj = getattr(module, class_name)
            # 存入缓存
            _class_cache[cache_key] = class_obj
            print(f"【DymaticImporter->import_class】 成功导入类 {class_name}")
            return class_obj
        except AttributeError as e:
            print(f"【DymaticImporter->import_classes】导入类 {class_name} 失败！")
            raise

