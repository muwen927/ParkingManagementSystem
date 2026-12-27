# -*- coding: utf-8 -*-
import sys, zipfile, re
sys.stdout.reconfigure(encoding='utf-8')
z = zipfile.ZipFile(r'C:\Users\侯宇建\Desktop\Java实训\Java程序设计课程设计（小组报告）模板2026 (1).docx')
xml = z.read('word/styles.xml').decode('utf-8')
for m in re.finditer(r'<w:style [^>]*w:styleId="([^"]+)"[^>]*>.*?w:name w:val="([^"]+)"', xml):
    if 'ead' in m.group(2) or m.group(1).isdigit() or 'toc' in m.group(2).lower():
        print(repr(m.group(1)), '->', repr(m.group(2)))
