# -*- coding: utf-8 -*-
"""报告结构自检"""
import sys
sys.stdout.reconfigure(encoding='utf-8')
from docx import Document

PATH = r'C:\Users\侯宇建\Desktop\Java实训\Java程序设计课程设计（小组报告）-停车管理系统-侯宇建小组.docx'
d = Document(PATH)

print('=== 标题序列 ===')
heads = []
for p in d.paragraphs:
    sn = p.style.name
    if sn and sn.lower().startswith('heading'):
        heads.append((sn, p.text.strip()))
        print(sn, '|', p.text.strip())

print('\n=== 图表题注 ===')
for p in d.paragraphs:
    t = p.text.strip()
    if (t.startswith('图 ') or t.startswith('表 ')) and p.alignment is not None and str(p.alignment).startswith('CENTER'):
        print(t)

print('\n=== 占位符检查（排除目录域）===')
bad = 0
for p in d.paragraphs:
    sn = (p.style.name or '').lower()
    if sn.startswith('toc'):
        continue
    if 'XXXX' in p.text or 'XXX功能' in p.text or '（摘要正文）' in p.text or '（小四号宋体' in p.text:
        print('  残留:', repr(p.text[:50]))
        bad += 1
print('  残留数:', bad)

print('\n=== 字数统计 ===')
body_cjk = 0
toc_cjk = 0
for p in d.paragraphs:
    c = sum(1 for ch in p.text if '\u4e00' <= ch <= '\u9fff')
    if (p.style.name or '').lower().startswith('toc'):
        toc_cjk += c
    else:
        body_cjk += c
print('正文汉字:', body_cjk, ' 目录汉字:', toc_cjk, ' 合计:', body_cjk + toc_cjk)
print('表格数:', len(d.tables), ' 图片数:', len(d.inline_shapes))
