# -*- coding: utf-8 -*-
"""目录页码另编：为目录节添加独立页脚（页下居中、从 1 起算）"""
import sys
sys.stdout.reconfigure(encoding='utf-8')
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

PATH = r'C:\Users\侯宇建\Desktop\Java实训\Java程序设计课程设计（小组报告）-停车管理系统-侯宇建小组.docx'
doc = Document(PATH)

sec = doc.sections[2]          # 第3节 = 目录节
print('section2 footer linked:', sec.footer.is_linked_to_previous)

# 1) 取消链接，创建独立页脚
sec.footer.is_linked_to_previous = False
footer = sec.footer
# 清空已有段落
for p in list(footer.paragraphs):
    p._p.getparent().remove(p._p)
p = footer.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER

# PAGE 域（页下居中）
fld = OxmlElement('w:fldSimple')
fld.set(qn('w:instr'), ' PAGE ')
r = OxmlElement('w:r')
rPr = OxmlElement('w:rPr')
rFonts = OxmlElement('w:rFonts')
rFonts.set(qn('w:ascii'), 'Times New Roman')
rFonts.set(qn('w:hAnsi'), 'Times New Roman')
rFonts.set(qn('w:eastAsia'), '宋体')
rPr.append(rFonts)
sz = OxmlElement('w:sz'); sz.set(qn('w:val'), '21'); rPr.append(sz)   # 五号
szcs = OxmlElement('w:szCs'); szcs.set(qn('w:val'), '21'); rPr.append(szcs)
r.append(rPr)
t = OxmlElement('w:t'); t.text = '1'; r.append(t)
fld.append(r)
p._p.append(fld)

# 2) 目录节页码从 1 起算
sectPr = sec._sectPr
old = sectPr.find(qn('w:pgNumType'))
if old is not None:
    sectPr.remove(old)
pg = OxmlElement('w:pgNumType')
pg.set(qn('w:start'), '1')
cols = sectPr.find(qn('w:cols'))
if cols is not None:
    cols.addprevious(pg)
else:
    sectPr.append(pg)

doc.save(PATH)
print('目录页脚已添加，页码从 1 起算')
