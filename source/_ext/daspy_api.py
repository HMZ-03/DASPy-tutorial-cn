"""Attach generated docstring links to their corresponding tutorial chapters."""
import ast
import json
from collections import defaultdict
from pathlib import Path

import daspy


CHAPTERS = {
    'reading': ('读取数据', 'Reading DAS Data'),
    'continuous': ('处理连续数据', 'Handling Continuous Data'),
    'basic': ('基本数据处理', 'Basic Processing'),
    'visualization': ('可视化', 'Visualization'),
    'channel': ('信道分析', 'Channel Analysis'),
    'denoising': ('数据去噪', 'Denoising'),
    'decomposition': ('波场分解', 'Wavefield Decomposition'),
    'conversion': ('应变-速度转换', 'Strain-velocity Conversion'),
}


def chapter_for(module, cls=None, member=None):
    """Place every object in one chapter, with Section methods by subject."""
    if cls == 'Collection':
        return 'continuous'
    if cls == 'DASDateTime' or module.startswith('daspy.core.') and cls != 'Section':
        return 'reading'
    if cls == 'Section':
        if member in ('plot', 'channel_data', 'wav_trace'):
            return 'visualization'
        if member in ('channel_checking', 'turning_points'):
            return 'channel'
        if member in ('spike_removal', 'common_mode_noise_removal', 'curvelet_denoising'):
            return 'denoising'
        if member in ('fk_filter', 'curvelet_windowing'):
            return 'decomposition'
        if member in ('fk_rescaling', 'curvelet_conversion', 'slant_stacking'):
            return 'conversion'
        if member in ('save', 'from_obspy_stream', 'from_dascore_patch',
                      'from_lightguide_blast', 'to_obspy_stream',
                      'to_dascore_patch', 'to_lightguide_blast'):
            return 'reading'
        return 'basic'
    for ending, chapter in [('visualization', 'visualization'),
                            ('channel', 'channel'), ('denoising', 'denoising'),
                            ('decomposition', 'decomposition'), ('fdct', 'decomposition'),
                            ('strain2vel', 'conversion')]:
        if module.endswith('.' + ending):
            return chapter
    return 'basic'


def generate(app):
    package = Path(daspy.__file__).resolve().parent
    output = Path(app.srcdir) / 'api' / 'generated'
    output.mkdir(parents=True, exist_ok=True)
    chinese = str(app.config.language).startswith('zh')
    manifest = []
    active = set()
    groups = {key: defaultdict(list) for key in CHAPTERS}

    def save(filename, text):
        active.add(filename)
        path = output / filename
        if not path.exists() or path.read_text(encoding='utf8') != text:
            path.write_text(text, encoding='utf8')

    def object_page(qualified, directive, module, cls=None, member=None):
        chapter = chapter_for(module, cls, member)
        filename = qualified + '.rst'
        save(filename, '\n'.join([qualified, '=' * len(qualified), '',
                                  f'.. {directive}:: {qualified}', '']))
        groups[chapter][module].append(qualified)
        manifest.append(dict(name=qualified, directive=directive,
                             chapter=CHAPTERS[chapter][0 if chinese else 1]))

    for path in sorted(package.rglob('*.py')):
        if path.name in ('__init__.py', 'make_example.py'):
            continue
        module = '.'.join(('daspy', *path.relative_to(package).with_suffix('').parts))
        tree = ast.parse(path.read_text(encoding='utf8'))
        for node in tree.body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                object_page(f'{module}.{node.name}', 'autofunction', module)
            elif isinstance(node, ast.ClassDef):
                cls = (f'daspy.{node.name}' if node.name in
                       ('Section', 'Collection', 'DASDateTime') else f'{module}.{node.name}')
                object_page(cls, 'autoclass', module, node.name)
                seen = set()
                for method in node.body:
                    if not isinstance(method, (ast.FunctionDef, ast.AsyncFunctionDef)) or method.name in seen:
                        continue
                    seen.add(method.name)
                    prop = any(isinstance(d, ast.Name) and d.id == 'property'
                               for d in method.decorator_list)
                    object_page(f'{cls}.{method.name}',
                                'autoattribute' if prop else 'automethod',
                                module, node.name, method.name)

    for chapter, modules in groups.items():
        title = '相关函数、方法与属性' if chinese else 'Related functions, methods and attributes'
        lines = [title, '-' * (2 * len(title)), '']
        pages = []
        for module, names in modules.items():
            lines += [f'``{module}``', '']
            for name in names:
                short = (name.removeprefix('daspy.') if name.startswith(
                    ('daspy.Section', 'daspy.Collection', 'daspy.DASDateTime'))
                    else name.removeprefix(module + '.'))
                lines.append(f'* :doc:`{short} </api/generated/{name}>`')
                pages.append(name)
            lines.append('')
        lines += ['.. toctree::', '   :hidden:', '']
        lines += ['   /api/generated/' + name for name in pages]
        lines.append('')
        save('links_' + chapter + '.rst', '\n'.join(lines))
    (output / 'manifest.json').write_text(json.dumps(manifest, indent=2,
                                                    ensure_ascii=False), encoding='utf8')
    for stale in output.glob('*.rst'):
        if stale.name not in active:
            stale.unlink()


def append_links(app, docname, source):
    """Include the chapter's link list directly after its tutorial text."""
    for key, titles in CHAPTERS.items():
        if docname in titles:
            source[0] += f'\n\n.. include:: api/generated/links_{key}.rst\n'
            break


def setup(app):
    app.connect('builder-inited', generate, priority=100)
    app.connect('source-read', append_links)
    return {'version': '2.0', 'parallel_read_safe': True,
            'parallel_write_safe': True}
