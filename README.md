# DASPy 中文教程

教程和 API 手册使用 Sphinx 构建。API 索引由源码自动发现，签名和正文直接读取 docstring。

```bash
python -m pip install -r requirements.txt
# 可选：指定本地 DASPy 源码，否则使用已安装的 Git 主分支版本
DASPY_SOURCE=/data/Project/DASPy python -m sphinx -b html -W source build/html
```

API 入口为 `source/api/index.rst`。`source/_ext/daspy_api.py` 在构建时生成每个函数、
类、方法、属性的页面，包含内部实现接口。只需更新代码中的 docstring 并重新构建；
生成的 `source/api/generated/` 不提交 Git。发布版本来自实际导入包的 `__version__`。

`DASPY_SOURCE` 应指向包含 `daspy/` 的目录。Read the Docs 从 requirements.txt 安装
Git 主分支，以便新 API 发布到 PyPI 之前也能生成同步文档。

数值示例可执行验证：

```bash
DASPY_SOURCE=/data/Project/DASPy python -m sphinx -b doctest -W source build/doctest
```
