# -*- coding: utf-8 -*-
"""按页提取 PDF 文本，校验报告结构"""
import sys
sys.stdout.reconfigure(encoding='utf-8')
from pypdf import PdfReader

PATH = r'C:\Users\侯宇建\Desktop\Java实训\Java程序设计课程设计（小组报告）-停车管理系统-侯宇建小组.pdf'
r = PdfReader(PATH)
print('总页数:', len(r.pages))

pages = [p.extract_text() or '' for p in r.pages]

# 1) 封面
print('\n--- 第1页(封面) ---')
print(pages[0][:400].replace('\n', ' | '))

# 2) 关键结构点
checks = {
    '摘要': '摘 要' in pages[1] or '摘   要' in pages[1],
    '关键词': '关键词' in pages[1],
    '目录': '目 录' in pages[2] or '目   录' in pages[2],
    '目录含参考文献': '参考文献' in pages[2] + pages[3],
    '目录含致谢': '致  谢' in pages[2] + pages[3] or '致 谢' in pages[2] + pages[3],
}
for k, v in checks.items():
    print(f'{k}: {"OK" if v else "缺失"}')

# 3) 每页首行 + 是否有页眉页脚
print('\n--- 各页概览 ---')
for i, t in enumerate(pages):
    lines = [ln.strip() for ln in t.splitlines() if ln.strip()]
    head = lines[0] if lines else '(空)'
    has_hdr = any('西安思源学院课程设计' in ln for ln in lines[:3])
    print(f'p{i+1:>2} hdr={"Y" if has_hdr else "n"} 首行: {head[:46]}')

# 4) 图表题注是否全部出现
all_text = '\n'.join(pages)
caps = ['表 1.1', '表 1.2', '图 3.1', '图 3.2', '表 3.1', '表 3.2', '表 3.3',
        '图 4.1', '图 4.2', '表 4.1', '表 4.2', '图 4.3', '图 4.4', '图 4.5',
        '表 5.1', '图 5.1', '图 5.2', '图 5.3', '图 5.4', '图 5.5', '图 5.6',
        '图 5.7', '图 5.8', '表 6.1', '表 6.2', '表 6.3', '表 6.4', '图 6.1']
missing = [c for c in caps if c not in all_text]
print('\n题注缺失:', missing if missing else '无，全部 28 个图表题注齐全')

# 5) 参考文献与致谢
print('参考文献页:', [i + 1 for i, t in enumerate(pages) if '参考文献' in t][:4])
print('致谢页:', [i + 1 for i, t in enumerate(pages) if '致  谢' in t or '致 谢' in t][:4])
