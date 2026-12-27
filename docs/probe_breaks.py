# -*- coding: utf-8 -*-
import sys, zipfile, re
sys.stdout.reconfigure(encoding='utf-8')
from docx import Document
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
p = r'C:\Users\侯宇建\Desktop\Java实训\Java程序设计课程设计（小组报告）模板2026 (1).docx'
d = Document(p)
for i, para in enumerate(d.paragraphs):
    xml = para._p.xml
    if 'w:br' in xml and 'type="page"' in xml:
        print('page break in para', i, repr(para.text[:40]), 'style=', para.style.name)
    pPr = para._p.find(W + 'pPr')
    if pPr is not None and pPr.find(W + 'pageBreakBefore') is not None:
        print('pageBreakBefore in para', i, repr(para.text[:40]), 'style=', para.style.name)
