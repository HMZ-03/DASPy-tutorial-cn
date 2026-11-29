API 参考与 docstring
====================

以下页面在每次 Sphinx 构建时，从实际导入的 DASPy 源码自动发现函数、类、
方法和属性，并通过 ``autodoc`` 读取签名和 docstring。包括内部实现接口，
但以下划线开头的接口不保证兼容性。教程用于解释处理流程，API 页用于查询详细参数。
中文与英文教程共用代码中的 docstring，避免两处手工维护而产生差异。

新增接口或更新 docstring 后重新构建即可自动更新 API 页面；无需手写函数清单。
文档版本取自 ``daspy.__version__``。安装 Git 主分支可使用尚未发布到 PyPI 的新接口。

本地构建（环境应已安装 Sphinx、主题及 DASPy 的依赖）：

.. code-block:: bash

   DASPY_SOURCE=/path/to/DASPy python -m sphinx -b html source /tmp/daspy-docs

环境变量 ``DASPY_SOURCE`` 可指定待核查的源码树；未设置时使用本地标准路径或已安装包。
Read the Docs 通过 requirements.txt 安装 Git 主分支，实现与注释同步构建。

.. toctree::
   :maxdepth: 2

   generated/index
