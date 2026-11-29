# DASPy 中文教程

教程使用 Sphinx 构建。每章正文中的接口链接由源码自动发现，签名和详细说明直接读取 docstring。

```bash
python -m pip install -r requirements.txt
# 可选：指定本地 DASPy 源码，否则使用已安装的 Git 主分支版本
DASPY_SOURCE=/data/Project/DASPy python -m sphinx -b html -W source build/html
```

`source/_ext/daspy_api.py` 在构建时生成每个函数、类、方法、属性的页面，
并按主题把所有链接加入教程相应章节，不设置独立 API 手册。`CHAPTERS` 和
`chapter_for()` 维护章节归属；`source-read` 事件将生成链接列表包含进章节正文。
包含内部实现接口。只需更新代码中的 docstring 并重新构建；
生成的 `source/api/generated/` 不提交 Git。发布版本来自实际导入包的 `__version__`。

`DASPY_SOURCE` 应指向包含 `daspy/` 的目录。Read the Docs 从 requirements.txt 安装
Git 主分支，以便新 API 发布到 PyPI 之前也能生成同步文档。

数值示例可执行验证：

```bash
DASPY_SOURCE=/data/Project/DASPy python -m sphinx -b doctest -W source build/doctest
```
