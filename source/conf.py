# Sphinx 配置文件

from __future__ import annotations

import os
import sys
from pathlib import Path

# -- 路径设置 ----------------------------------------------------------------

DOCS_SOURCE = Path(__file__).resolve().parent
PROJECT_ROOT = Path(os.environ.get(
    "DASPY_SOURCE", DOCS_SOURCE.parent.parent.parent.parent / "DASPy"))
if (PROJECT_ROOT / "daspy" / "__init__.py").is_file():
    sys.path.insert(0, os.fspath(PROJECT_ROOT))
sys.path.insert(0, os.fspath(DOCS_SOURCE / "_ext"))

import daspy


# -- 项目信息 ----------------------------------------------------------------

project = "DASPy 教程"
copyright = "2024-2026, Minzhe Hu"
author = "Minzhe Hu"
release = daspy.__version__
language = "zh_CN"


# -- 通用配置 ----------------------------------------------------------------

extensions = [
    "daspy_api",
    "sphinx.ext.autodoc",
    "sphinx.ext.autosummary",
    "sphinx.ext.viewcode",
    "sphinx.ext.doctest",
    "sphinx.ext.autosectionlabel",
    "sphinx.ext.extlinks",
    "sphinx.ext.intersphinx",
    "sphinx.ext.napoleon",
]

autosectionlabel_prefix_document = True
templates_path = ["_templates"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store",
                    "api/generated/links_*.rst"]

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

# Signatures and API prose come directly from the implementation.
autodoc_member_order = "bysource"
autoclass_content = "class"
autosummary_generate = True
