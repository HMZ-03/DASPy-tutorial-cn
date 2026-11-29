"""Generate per-object autodoc pages from the installed DASPy source tree.

Only small reStructuredText stubs are generated; signatures and prose are
always read from the imported implementation by Sphinx autodoc.
"""
import ast
import json
from pathlib import Path

import daspy


def generate(app):
    package = Path(daspy.__file__).resolve().parent
    output = Path(app.srcdir) / 'api' / 'generated'
    output.mkdir(parents=True, exist_ok=True)
    chinese = str(app.config.language).startswith('zh')
    title = '函数、方法与属性索引' if chinese else 'Functions, methods and attributes'
    index = [title, '=' * (2 * len(title)), '',
             '.. note::', '',
             '   本页在构建时根据实际代码生成；以下划线开头的内部接口不保证兼容性。' if chinese else
             '   Generated from the code at build time. Underscore-prefixed internal APIs are not stable.', '']
    manifest = []
    active = {'index.rst'}

    def object_page(qualified, directive):
        filename = qualified + '.rst'
        active.add(filename)
        text = '\n'.join([qualified, '=' * len(qualified), '',
                          f'.. {directive}:: {qualified}', ''])
        path = output / filename
        if not path.exists() or path.read_text(encoding='utf8') != text:
            path.write_text(text, encoding='utf8')
        manifest.append({'name': qualified, 'directive': directive})
        return filename[:-4]

    for path in sorted(package.rglob('*.py')):
        if path.name in ('__init__.py', 'make_example.py'):
            continue
        module = '.'.join(('daspy', *path.relative_to(package).with_suffix('').parts))
        tree = ast.parse(path.read_text(encoding='utf8'))
        pages = []
        for node in tree.body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                pages.append(object_page(f'{module}.{node.name}', 'autofunction'))
            elif isinstance(node, ast.ClassDef):
                # Use the established top-level names for cross-reference compatibility.
                cls = (f'daspy.{node.name}' if node.name in
                       ('Section', 'Collection', 'DASDateTime') else f'{module}.{node.name}')
                pages.append(object_page(cls, 'autoclass'))
                seen = set()
                for method in node.body:
                    if not isinstance(method, (ast.FunctionDef, ast.AsyncFunctionDef)) or method.name in seen:
                        continue
                    seen.add(method.name)
                    prop = any(isinstance(d, ast.Name) and d.id == 'property'
                               for d in method.decorator_list)
                    pages.append(object_page(f'{cls}.{method.name}',
                                             'autoattribute' if prop else 'automethod'))
        if not pages:
            continue
        index.extend([module, '-' * len(module), '', '.. toctree::',
                      '   :maxdepth: 1', ''])
        index.extend('   ' + page for page in pages)
        index.append('')
    text = '\n'.join(index)
    (output / 'index.rst').write_text(text, encoding='utf8')
    (output / 'manifest.json').write_text(json.dumps(manifest, indent=2), encoding='utf8')
    for stale in output.glob('*.rst'):
        if stale.name not in active:
            stale.unlink()


def setup(app):
    app.connect('builder-inited', generate, priority=100)
    return {'version': '1.0', 'parallel_read_safe': True,
            'parallel_write_safe': True}
