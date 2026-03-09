# Sphinx 配置文件

from __future__ import annotations

import os
import sys
from pathlib import Path

# -- 路径设置 ----------------------------------------------------------------

DOCS_SOURCE = Path(__file__).resolve().parent
PROJECT_ROOT = DOCS_SOURCE.parent.parent.parent.parent / "DASPy"
sys.path.insert(0, os.fspath(PROJECT_ROOT))


# -- 项目信息 ----------------------------------------------------------------

project = "DASPy 教程"
copyright = "2024-2026, Minzhe Hu"
author = "Minzhe Hu"
release = "1.2.3"
language = "zh_CN"


# -- 通用配置 ----------------------------------------------------------------

extensions = [
    "sphinx.ext.autosectionlabel",
    "sphinx.ext.extlinks",
    "sphinx.ext.intersphinx",
    "sphinx.ext.napoleon",
]

autosectionlabel_prefix_document = True
templates_path = ["_templates"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

intersphinx_mapping = {
    "python": ("https://docs.python.org/3", None),
    "numpy": ("https://numpy.org/doc/stable/", None),
    "scipy": ("https://docs.scipy.org/doc/scipy/", None),
    "obspy": ("https://docs.obspy.org/", None),
}

extlinks = {
    "issue": ("https://github.com/HMZ-03/DASPy/issues/%s", "GH-%s"),
}


# -- HTML 输出 ----------------------------------------------------------------

html_theme = "sphinx_rtd_theme"
html_static_path = ["_static"]
html_css_files = ["style.css"]
html_title = "DASPy 教程"
numfig = True


# -- LaTeX 输出 ---------------------------------------------------------------

latex_engine = "xelatex"
latex_elements = {
    "babel": "",
    "preamble": r"""
\usepackage{fontspec}
\usepackage{xeCJK}
\setmainfont{Times New Roman}
\setCJKmainfont{SimSun}
""",
}
