# -*- coding: utf-8 -*-
import sys, os, docx
sys.stdout.reconfigure(encoding='utf-8')

targets = []
for root in [r'C:\Users\侯宇建', 'D:\\']:
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames
                       if d not in ('node_modules', '.git', 'venv', 'AppData', '.dsh')]
        for fn in filenames:
            if fn.startswith('~$'):
                continue
            if fn.lower().endswith(('.docx', '.doc')):
                targets.append(os.path.join(dirpath, fn))
print('candidate docs:', len(targets))

for path in targets:
    if path.lower().endswith('.doc'):
        continue
    try:
        d = docx.Document(path)
        txt = '\n'.join(p.text for p in d.paragraphs)
        for t in d.tables:
            for r in t.rows:
                txt += '\n' + ' | '.join(c.text for c in r.cells)
        if ('负责模块' in txt or '本人签名' in txt
                or '进度计划' in txt or 'Git' in txt and '仓库' in txt):
            print('HIT:', path)
    except Exception:
        pass
