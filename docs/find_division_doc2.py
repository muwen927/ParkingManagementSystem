# -*- coding: utf-8 -*-
import sys, os, time, docx
sys.stdout.reconfigure(encoding='utf-8')

KEYS = ('负责模块', '本人签名', '小组分工与进度计划', '具体交付物')
roots = [r'C:\Users\侯宇建\Desktop',
         r'C:\Users\侯宇建\xwechat_files',
         r'C:\Users\侯宇建\Documents',
         r'C:\Users\侯宇建\Downloads']
now = time.time()
for root in roots:
    if not os.path.isdir(root):
        continue
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in ('node_modules', '.git')]
        for fn in filenames:
            if fn.startswith('~$') or not fn.lower().endswith(('.docx', '.doc')):
                continue
            path = os.path.join(dirpath, fn)
            try:
                if now - os.path.getmtime(path) > 14 * 86400:
                    continue
            except OSError:
                continue
            if path.lower().endswith('.doc'):
                print('RECENT .doc:', path)
                continue
            try:
                d = docx.Document(path)
                txt = '\n'.join(p.text for p in d.paragraphs)
                for t in d.tables:
                    for r in t.rows:
                        txt += '\n' + ' | '.join(c.text for c in r.cells)
                matched = [k for k in KEYS if k in txt]
                if matched:
                    print('HIT:', path, '->', matched)
                else:
                    print('recent doc (no key):', path)
            except Exception as e:
                print('ERR:', path, e)
