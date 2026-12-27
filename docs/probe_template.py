# -*- coding: utf-8 -*-
import docx, sys, zipfile, re
sys.stdout.reconfigure(encoding='utf-8')
p = r'C:\Users\侯宇建\Desktop\Java实训\Java程序设计课程设计（小组报告）模板2026 (1).docx'
z = zipfile.ZipFile(p)
xml = z.read('word/document.xml').decode('utf-8')
print('explicit page breaks:', len(re.findall(r'w:br[^>]*type="page"', xml)))
print('lastRenderedPageBreak:', xml.count('lastRenderedPageBreak'))
d = docx.Document(p)
h1 = d.styles['Heading 1']
print('H1 page_break_before:', h1.paragraph_format.page_break_before)
names = [s.name for s in d.styles if s.name and 'able' in s.name]
print('table-ish styles:', names)
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
for i, para in enumerate(d.paragraphs):
    pPr = para._p.find(W + 'pPr')
    if pPr is not None and pPr.find(W + 'sectPr') is not None:
        print('sectPr in para', i, repr(para.text[:30]))
print('body final sectPr:', d.element.body.find(W + 'sectPr') is not None)
# normal style line spacing default
n = d.styles['Normal'].paragraph_format
print('Normal line_spacing:', n.line_spacing, 'first_line_indent:', n.first_line_indent)
# check a body paragraph in ch1 area for existing formatting
for i in (77, 84, 85):
    if i < len(d.paragraphs):
        pf = d.paragraphs[i].paragraph_format
        print(i, repr(d.paragraphs[i].text[:20]), 'line:', pf.line_spacing, 'indent:', pf.first_line_indent, 'align:', pf.alignment)
