# -*- coding: utf-8 -*-
"""按格式规范把课程设计报告写入模板"""
import os
import sys
from copy import deepcopy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import report_text as T

from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

BASE = r"C:\Users\侯宇建\Desktop\Java实训"
TPL = os.path.join(BASE, "Java程序设计课程设计（小组报告）模板2026 (1).docx")
OUT = os.path.join(BASE, "Java程序设计课程设计（小组报告）-停车管理系统-侯宇建小组.docx")
FIG = os.path.join(BASE, "ParkingManagementSystem", "docs", "figures")
SHOT = os.path.join(BASE, "ParkingManagementSystem", "docs", "screenshots")

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"

doc = Document(TPL)

# ============================================================ 基础工具
def para_by_text(text, start=0):
    """按文本查找段落（strip 后精确匹配）"""
    for i, p in enumerate(doc.paragraphs):
        if i >= start and p.text.strip() == text.strip():
            return p
    raise KeyError("未找到段落: " + text)


def set_run(run, size=12, cn="宋体", en="Times New Roman", bold=False, color=None):
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.name = en
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.get_or_add_rFonts()
    rFonts.set(qn("w:eastAsia"), cn)
    if color:
        run.font.color.rgb = RGBColor(*color)


def strip_indent(p):
    pPr = p._p.get_or_add_pPr()
    ind = pPr.find(W + "ind")
    if ind is not None:
        pPr.remove(ind)


def new_para_at_end():
    return doc.add_paragraph()


REF_PPR = None  # 正文段落参考 pPr（1.5倍行距 + 首行缩进2字符）


def push_body(anchor, texts):
    """在 anchor 后依次插入正文段落，返回新的 anchor"""
    global REF_PPR
    if isinstance(texts, str):
        texts = [texts]
    for t in texts:
        p = new_para_at_end()
        if REF_PPR is not None:
            old = p._p.find(W + "pPr")
            if old is not None:
                p._p.remove(old)
            p._p.insert(0, deepcopy(REF_PPR))
        run = p.add_run(t)
        set_run(run, 12)
        anchor.addnext(p._p)
        anchor = p._p
    return anchor


def push_caption(anchor, text, before=False):
    """图题/表题：5号宋体居中"""
    p = new_para_at_end()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6 if before else 3)
    p.paragraph_format.space_after = Pt(3 if before else 6)
    run = p.add_run(text)
    set_run(run, 10.5)
    anchor.addnext(p._p)
    return p._p


def push_figure(anchor, filename, width_cm, caption, folder=FIG):
    p = new_para_at_end()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(0)
    run = p.add_run()
    run.add_picture(os.path.join(folder, filename), width=Cm(width_cm))
    anchor.addnext(p._p)
    anchor = p._p
    return push_caption(anchor, caption)


def set_cell(cell, text, bold=False, center=True, size=10.5):
    cell.text = ""
    p = cell.paragraphs[0]
    if center:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.15
    lines = str(text).split("\n")
    for i, line in enumerate(lines):
        run = p.add_run(line)
        set_run(run, size, bold=bold)
        if i < len(lines) - 1:
            run.add_break()
    cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER


def push_table(anchor, data, caption, col_widths=None):
    if caption:
        anchor = push_caption(anchor, caption, before=True)
    rows, cols = len(data), len(data[0])
    table = doc.add_table(rows=rows, cols=cols)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = True

    # 边框
    tblPr = table._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement("w:" + edge)
        e.set(qn("w:val"), "single")
        e.set(qn("w:sz"), "6")
        e.set(qn("w:color"), "5B5B5B")
        borders.append(e)
    tblPr.append(borders)

    for r, row in enumerate(data):
        for c, val in enumerate(row):
            cell = table.cell(r, c)
            long_text = len(str(val)) > 14
            set_cell(cell, val, bold=(r == 0),
                     center=(r == 0 or not long_text))
            if r == 0:
                tcPr = cell._tc.get_or_add_tcPr()
                shd = OxmlElement("w:shd")
                shd.set(qn("w:val"), "clear")
                shd.set(qn("w:fill"), "DCE9F7")
                tcPr.append(shd)
    if col_widths:
        for c, w_cm in enumerate(col_widths):
            for r in range(rows):
                table.cell(r, c).width = Cm(w_cm)

    anchor.addnext(table._tbl)
    # 表格后空行由后续内容自然分隔
    return table._tbl


def push_code(anchor, code_text):
    """代码段：Consolas 小五号，单倍行距，浅灰底纹"""
    p = new_para_at_end()
    pf = p.paragraph_format
    pf.line_spacing = 1.0
    pf.space_before = Pt(6)
    pf.space_after = Pt(6)
    pf.left_indent = Cm(0.5)
    pPr = p._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:fill"), "F4F6F8")
    pPr.append(shd)
    lines = code_text.split("\n")
    for i, line in enumerate(lines):
        run = p.add_run(line if line else " ")
        set_run(run, 9, cn="宋体", en="Consolas")
        if i < len(lines) - 1:
            run.add_break()
    anchor.addnext(p._p)
    return p._p


def clear_after(heading):
    """删除标题之后、下一标题之前的占位/空段落，返回 anchor=标题元素"""
    from docx.text.paragraph import Paragraph
    el = heading._p
    while True:
        nxt = el.getnext()
        if nxt is None or nxt.tag != W + "p":
            break
        para = Paragraph(nxt, doc)
        style_name = ""
        try:
            style_name = para.style.name or ""
        except Exception:
            pass
        if style_name.startswith("Heading") or style_name.startswith("heading"):
            break
        pPr = nxt.find(W + "pPr")
        if pPr is not None and pPr.find(W + "sectPr") is not None:
            break  # 保留分节符
        if 'type="page"' in nxt.xml:
            break  # 保留章节分页符
        nxt.getparent().remove(nxt)
    return el


def replace_text(p, new_text):
    if p.runs:
        p.runs[0].text = new_text
        for r in p.runs[1:]:
            r._element.getparent().remove(r._element)
    else:
        p.add_run(new_text)


def section(head_text):
    h = para_by_text(head_text)
    return h, clear_after(h)


def run_items(anchor, items):
    """按条目类型推送内容"""
    for item in items:
        kind = item[0]
        if kind == "body":
            anchor = push_body(anchor, item[1])
        elif kind == "code":
            anchor = push_code(anchor, item[1])
        elif kind == "fig":
            anchor = push_figure(anchor, item[1], item[2], item[3],
                                 item[4] if len(item) > 4 else FIG)
        elif kind == "table":
            anchor = push_table(anchor, item[1], item[2],
                                item[3] if len(item) > 3 else None)
        elif kind == "cap":
            anchor = push_caption(anchor, item[1])
    return anchor


# ============================================================ 0. 参考格式
body_ref = None
for p in doc.paragraphs:
    if p.text.startswith("（小四号宋体") and p._p.find(W + "pPr") is not None:
        body_ref = deepcopy(p._p.find(W + "pPr"))
        break
if body_ref is None:
    for p in doc.paragraphs:
        pPr = p._p.find(W + "pPr")
        if (p.text.strip() == "" and pPr is not None
                and pPr.find(W + "spacing") is not None
                and pPr.find(W + "sectPr") is None):
            body_ref = deepcopy(pPr)
            break
REF_PPR = body_ref
print("REF_PPR:", "找到" if REF_PPR is not None else "未找到")

# ============================================================ 1. 封面
cover = doc.paragraphs
cover_lines = {
    6: "题目：停车管理系统",
    7: "班级：软件工程2601班",
    8: "学号：264040800620",
    9: "姓名：侯宇建",
}
for idx, text in cover_lines.items():
    p = cover[idx]
    p.text = ""
    # 清除段落标记上的隐藏/加粗等字符格式，避免导出 PDF 时行高异常合并
    pPr = p._p.get_or_add_pPr()
    mark_rPr = pPr.find(W + "rPr")
    if mark_rPr is not None:
        pPr.remove(mark_rPr)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf = p.paragraph_format
    pf.line_spacing = 1.5
    pf.space_before = Pt(6)
    pf.space_after = Pt(6)
    run = p.add_run(text)
    set_run(run, 16, cn="宋体")

# CURRICULUM 段的段落标记同样是隐藏格式，会与下一行合并，一并清除
p5 = cover[5]
pPr5 = p5._p.get_or_add_pPr()
mark5 = pPr5.find(W + "rPr")
if mark5 is not None:
    pPr5.remove(mark5)
p5.paragraph_format.space_before = Pt(6)
p5.paragraph_format.space_after = Pt(6)

# ============================================================ 2. 摘要
h_abs = para_by_text("摘   要")
# 题目行（居中、四号、宋体、加粗）
title_p = new_para_at_end()
title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
title_p.paragraph_format.space_before = Pt(12)
title_p.paragraph_format.space_after = Pt(12)
trun = title_p.add_run(T.ABSTRACT_TITLE)
set_run(trun, 14, bold=True)
h_abs._p.addnext(title_p._p)

# 摘要正文：替换占位段
ph = None
for p in doc.paragraphs:
    if p.text.startswith("（摘要正文）"):
        ph = p
        break
if ph is not None:
    replace_text(ph, T.ABSTRACT)
    pf = ph.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    pf.line_spacing = Pt(20)
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    pPr = ph._p.get_or_add_pPr()
    ind = pPr.find(W + "ind")
    if ind is None:
        ind = OxmlElement("w:ind")
        pPr.append(ind)
    ind.set(qn("w:firstLineChars"), "200")
    ind.set(qn("w:firstLine"), "480")
    for r in ph.runs:
        set_run(r, 12)

# 关键词
kw = None
for p in doc.paragraphs:
    if p.text.strip().startswith("关键词"):
        kw = p
        break
if kw is not None:
    replace_text(kw, "")
    r1 = kw.runs[0] if kw.runs else kw.add_run("")
    r1.text = "关键词："
    set_run(r1, 12, bold=True)
    r2 = kw.add_run(T.KEYWORDS)
    set_run(r2, 12)
    kw.paragraph_format.space_before = Pt(12)
    strip_indent(kw)

# ============================================================ 3. 各章内容
# ---------- 1 课题基本概况
_, a = section("1.1项目简介")
a = push_body(a, T.CH1_1_1)

h, a = section("1.2项目组成员及任务分配")
a = push_body(a, T.CH1_1_2_INTRO)
a = push_table(a, T.TABLE_1_1, "表 1.1 小组成员分工表")
a = push_table(a, T.TABLE_1_2, "表 1.2 项目进度安排表")
a = push_body(a, T.CH1_RULE)

# ---------- 2 引言
_, a = section("2.1课题研究背景")
a = push_body(a, T.CH2_1)
_, a = section("2.2课题研究意义")
a = push_body(a, T.CH2_2)
_, a = section("2.3 课题可行性研究")
a = push_body(a, T.CH2_3)

# ---------- 3 需求分析
_, a = section("3.1 业务需求")
a = push_body(a, T.CH3_1)
a = push_figure(a, "fig3_1_业务流程图.png", 11.5, "图 3.1 停车场业务流程图")

_, a = section("3.2用户需求")
a = push_body(a, T.CH3_2)
a = push_figure(a, "fig3_2_用例图.png", 14, "图 3.2 系统用例图")
a = push_table(a, T.TABLE_3_1, "表 3.1 主要用例描述表")

_, a = section("3.3 功能需求")
a = push_body(a, T.CH3_3)
a = push_table(a, T.TABLE_3_2, "表 3.2 功能需求清单")

_, a = section("3.4 性能需求")
a = push_body(a, T.CH3_4)
a = push_table(a, T.TABLE_3_3, "表 3.3 性能需求指标表")

# ---------- 4 系统设计
_, a = section("4.1系统总体设计")
a = push_body(a, T.CH4_1)
a = push_figure(a, "fig4_1_系统架构图.png", 13.5, "图 4.1 系统总体架构图")

_, a = section("4.2 数据库设计")
a = push_body(a, T.CH4_2)
a = push_figure(a, "fig4_2_ER图.png", 14, "图 4.2 系统 E-R 图")
a = push_table(a, T.TABLE_4_1, "表 4.1 数据库数据表清单")
a = push_table(a, T.TABLE_4_2, "表 4.2 vehicle_record 表结构")

_, a = section("4.3 系统类图设计")
a = push_body(a, T.CH4_3)
a = push_figure(a, "fig4_3_类图.png", 14.5, "图 4.3 系统核心类图（部分）")

_, a = section("4.4界面设计")
a = push_body(a, T.CH4_4)
a = push_figure(a, "fig4_4_界面线框图.png", 14, "图 4.4 主界面布局线框图")

_, a = section("4.5功能模块设计")
a = push_body(a, T.CH4_5_INTRO)
a = push_figure(a, "fig4_5_功能模块结构图.png", 14, "图 4.5 系统功能模块结构图")

h = para_by_text("4.5.1 XXXX功能模块设计")
replace_text(h, "4.5.1 车辆进出管理模块设计")
_, a = section("4.5.1 车辆进出管理模块设计")
a = push_body(a, T.CH4_5_1)

h = para_by_text("4.5.2 XXXX功能模块设计")
replace_text(h, "4.5.2 车位管理模块设计")
_, a = section("4.5.2 车位管理模块设计")
a = push_body(a, T.CH4_5_2)

h = para_by_text("4.5.3 XXXX功能模块设计")
replace_text(h, "4.5.3 查询统计模块设计")
_, a = section("4.5.3 查询统计模块设计")
a = push_body(a, T.CH4_5_3)

# ---------- 5 系统实现
_, a = section("5.1实现环境")
a = push_body(a, T.CH5_1_INTRO)
a = push_table(a, T.TABLE_5_1, "表 5.1 系统开发与运行环境")

_, a = section("5.2功能模块实现")
a = push_body(a, T.CH5_2_INTRO)
a = push_figure(a, "1-登录界面.png", 9.5, "图 5.1 系统登录界面", folder=SHOT)
a = push_figure(a, "2-系统主界面.png", 14.5, "图 5.2 系统主界面", folder=SHOT)

h = para_by_text("5.2.1 XXX功能模块实现")
replace_text(h, "5.2.1 车辆进出管理模块实现")
_, a = section("5.2.1 车辆进出管理模块实现")
a = push_body(a, T.CH5_2_1[0:2])
a = push_code(a, T.CODE_ENTRY)
a = push_body(a, T.CH5_2_1[2:4])
a = push_code(a, T.CODE_CHECKOUT)
a = push_body(a, T.CH5_2_1[4:5])
a = push_figure(a, "3-车辆进场登记.png", 14.5, "图 5.3 车辆进场登记界面", folder=SHOT)
a = push_figure(a, "4-登记成功提示.png", 8, "图 5.4 进场登记成功提示", folder=SHOT)
a = push_figure(a, "5-车辆出场结算.png", 14.5, "图 5.5 车辆出场结算界面", folder=SHOT)

h = para_by_text("5.2.2 XXX功能模块实现")
replace_text(h, "5.2.2 车位管理模块实现")
_, a = section("5.2.2 车位管理模块实现")
a = push_body(a, T.CH5_2_2[0:1])
a = push_code(a, T.CODE_SPACE_ADD)
a = push_body(a, T.CH5_2_2[1:2])
a = push_figure(a, "6-车位管理.png", 14.5, "图 5.6 车位管理界面", folder=SHOT)

h = para_by_text("5.2.3 XXX功能模块实现")
replace_text(h, "5.2.3 查询统计模块实现")
_, a = section("5.2.3 查询统计模块实现")
a = push_body(a, T.CH5_2_3[0:1])
a = push_code(a, T.CODE_QUERY)
a = push_body(a, T.CH5_2_3[1:2])
a = push_figure(a, "7-记录查询.png", 14.5, "图 5.7 进出记录查询界面", folder=SHOT)
a = push_figure(a, "8-收入统计.png", 14.5, "图 5.8 收入统计界面", folder=SHOT)

# ---------- 6 系统测试与部署
_, a = section("6.1测试环境")
a = push_body(a, T.CH6_1)
a = push_table(a, T.TABLE_6_1, "表 6.1 测试环境")

_, a = section("6.2 测试目的")
a = push_body(a, T.CH6_2)
a = push_body(a, T.CH6_2_METHOD)

_, a = section("6.3测试用例")
a = push_body(a, T.CH6_3_INTRO)

h = para_by_text("6.3.1 XXXX测试用例")
replace_text(h, "6.3.1 登录功能测试用例")
_, a = section("6.3.1 登录功能测试用例")
a = push_body(a, T.CH6_3_1)
a = push_table(a, T.TABLE_6_2, "表 6.2 登录功能测试用例")

h = para_by_text("6.3.2 XXXX测试用例")
replace_text(h, "6.3.2 车辆进出场测试用例")
_, a = section("6.3.2 车辆进出场测试用例")
a = push_body(a, T.CH6_3_2)
a = push_table(a, T.TABLE_6_3, "表 6.3 车辆进出场测试用例")

h = para_by_text("6.3.3 XXXX测试用例")
replace_text(h, "6.3.3 停车计费测试用例")
_, a = section("6.3.3 停车计费测试用例")
a = push_body(a, T.CH6_3_3)
a = push_table(a, T.TABLE_6_4, "表 6.4 停车计费测试用例")
a = push_figure(a, "fig6_1_测试运行结果.png", 12, "图 6.1 JUnit 测试运行结果")

_, a = section("6.4.1部署环境")
a = push_body(a, T.CH6_4_1)

_, a = section("6.4.2部署过程")
a = push_body(a, [T.CH6_4_2[0]])
a = push_body(a, [T.CH6_4_2[1]])
a = push_code(a, T.CODE_DEPLOY)
a = push_body(a, T.CH6_4_2[2:])

# ---------- 7 总结与展望
_, a = section("7.1 总结 ")
a = push_body(a, T.CH7_1)
_, a = section("7.2 展望")
a = push_body(a, T.CH7_2)

# ============================================================ 4. 参考文献与致谢
ref_h = new_para_at_end()
ref_h.style = doc.styles["Heading 1"]
ref_h.paragraph_format.page_break_before = True
rr = ref_h.add_run("参考文献")
set_run(rr, 15, cn="黑体", en="Times New Roman")
# 与模板标题格式一致（居中由样式提供）

for line in T.REFERENCES:
    p = new_para_at_end()
    pf = p.paragraph_format
    pf.line_spacing = 1.5
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    pf.left_indent = Cm(0.9)
    pf.first_line_indent = Cm(-0.9)
    run = p.add_run(line)
    set_run(run, 12)

ack_h = new_para_at_end()
ack_h.style = doc.styles["Heading 1"]
ack_h.paragraph_format.page_break_before = True
ar = ack_h.add_run("致  谢")
set_run(ar, 15, cn="黑体", en="Times New Roman")

p = new_para_at_end()
if REF_PPR is not None:
    old = p._p.find(W + "pPr")
    if old is not None:
        p._p.remove(old)
    p._p.insert(0, deepcopy(REF_PPR))
run = p.add_run(T.ACKNOWLEDGE)
set_run(run, 12)

# ============================================================ 5. 目录样式（小四、1.5倍行距）
for name in ("toc 1", "toc 2", "toc 3"):
    try:
        st = doc.styles[name]
    except KeyError:
        continue
    st.font.size = Pt(12)
    st.font.name = "Times New Roman"
    st.font.bold = False
    rPr = st.element.get_or_add_rPr()
    rFonts = rPr.get_or_add_rFonts()
    rFonts.set(qn("w:eastAsia"), "宋体")
    st.paragraph_format.line_spacing = 1.5
    st.paragraph_format.space_before = Pt(0)
    st.paragraph_format.space_after = Pt(0)

doc.save(OUT)
print("已保存:", OUT)

# ============================================================ 6. 自检
d2 = Document(OUT)
full = "\n".join(p.text for p in d2.paragraphs)
for bad in ("XXXX", "XXX功能", "（小四号宋体", "（摘要正文）", "（1 课题基本概况"):
    if bad in full:
        print("!! 仍存在占位文本:", bad)
cjk = sum(1 for ch in full if "\u4e00" <= ch <= "\u9fff")
print("正文汉字总数(含目录):", cjk)
print("段落数:", len(d2.paragraphs), " 表格数:", len(d2.tables),
      " 内嵌图片数:", len(d2.inline_shapes))
