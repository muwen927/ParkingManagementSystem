# -*- coding: utf-8 -*-
"""生成答辩PPT：停车管理系统-侯宇建小组"""
import os
import sys

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

sys.stdout.reconfigure(encoding='utf-8')

REPO = r'C:\Users\侯宇建\Desktop\Java实训\ParkingManagementSystem'
FIG = os.path.join(REPO, 'docs', 'figures')
SHOT = os.path.join(REPO, 'docs', 'screenshots')
OUT = os.path.join(REPO, 'docs', '提交材料', '停车管理系统-答辩PPT.pptx')

PRIMARY = RGBColor(0x20, 0x60, 0xA0)
LIGHT = RGBColor(0xDC, 0xE9, 0xF7)
DARK = RGBColor(0x33, 0x33, 0x33)
GRAY = RGBColor(0x77, 0x77, 0x77)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
ORANGE = RGBColor(0xE0, 0x7E, 0x22)
FONT = '微软雅黑'

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]


def set_font(run, size=18, bold=False, color=DARK, name=FONT):
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    run.font.name = name
    rPr = run._r.get_or_add_rPr()
    latin = rPr.find(qn('a:latin'))
    ea = rPr.find(qn('a:ea'))
    if ea is None:
        ea = rPr.makeelement(qn('a:ea'), {})
        if latin is not None:
            latin.addnext(ea)
        else:
            rPr.append(ea)
    ea.set('typeface', name)


def add_text(slide, l, t, w, h, lines, size=18, bold=False, color=DARK,
             align=PP_ALIGN.LEFT, spacing=1.15, space_after=8):
    tb = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = spacing
        p.space_after = Pt(space_after)
        run = p.add_run()
        run.text = line
        set_font(run, size=size, bold=bold, color=color)
    return tb


def add_title(slide, title, idx):
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(0.95))
    bar.fill.solid()
    bar.fill.fore_color.rgb = PRIMARY
    bar.line.fill.background()
    bar.shadow.inherit = False
    tb = slide.shapes.add_textbox(Inches(0.5), 0, Inches(11.5), Inches(0.95))
    tf = tb.text_frame
    tf.word_wrap = False
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    run = p.add_run()
    run.text = title
    set_font(run, size=26, bold=True, color=WHITE)
    # 页脚
    foot = slide.shapes.add_textbox(Inches(9.6), Inches(7.05), Inches(3.5), Inches(0.35))
    fp = foot.text_frame.paragraphs[0]
    fp.alignment = PP_ALIGN.RIGHT
    r = fp.add_run()
    r.text = f'停车管理系统 · 侯宇建小组    {idx}/16'
    set_font(r, size=10, color=GRAY)


def add_bullets(slide, l, t, w, h, items, size=17, spacing=1.2):
    tb = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.line_spacing = spacing
        p.space_after = Pt(10)
        run = p.add_run()
        run.text = ('● ' if not item.startswith('　') else '') + item
        set_font(run, size=size, color=DARK)
    return tb


def place_image(slide, path, bl, bt, bw, bh, caption=None, cap_size=13):
    iw, ih = Image.open(path).size
    w, h = bw, bw * ih / iw
    if h > bh:
        h = bh
        w = h * iw / ih
    left = bl + (bw - w) / 2
    top = bt + (bh - h) / 2 - (0.25 if caption else 0)
    slide.shapes.add_picture(path, Inches(left), Inches(top), Inches(w), Inches(h))
    if caption:
        cap = slide.shapes.add_textbox(Inches(bl), Inches(top + h + 0.05), Inches(bw), Inches(0.3))
        cp = cap.text_frame.paragraphs[0]
        cp.alignment = PP_ALIGN.CENTER
        r = cp.add_run()
        r.text = caption
        set_font(r, size=cap_size, color=GRAY)


def idx_of(n):
    return n


# ================= S1 封面 =================
s = prs.slides.add_slide(BLANK)
accent = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, Inches(2.55), prs.slide_width, Inches(0.06))
accent.fill.solid()
accent.fill.fore_color.rgb = PRIMARY
accent.line.fill.background()
accent.shadow.inherit = False
add_text(s, 0, 1.35, 13.333, 1.1, ['停车管理系统'], size=48, bold=True, color=PRIMARY,
         align=PP_ALIGN.CENTER)
add_text(s, 0, 2.75, 13.333, 0.6, ['Java 程序设计课程设计 · 小组设计报告汇报'],
         size=22, color=GRAY, align=PP_ALIGN.CENTER)
add_text(s, 0, 3.7, 13.333, 1.7, [
    '组长：侯宇建（264040800620）',
    '组员：朱海鹏（264040800639）  朱嘉骏（264040800640）',
    '　　　雷静静（264040800603）  付拎娜（264040800602）',
], size=18, color=DARK, align=PP_ALIGN.CENTER, spacing=1.4)
add_text(s, 0, 6.3, 13.333, 0.5, ['西安思源学院 · 2026 年 12 月'], size=16,
         color=GRAY, align=PP_ALIGN.CENTER)

# ================= S2 汇报提纲 =================
s = prs.slides.add_slide(BLANK)
add_title(s, '汇报提纲', 2)
add_bullets(s, 1.2, 1.5, 11, 5.4, [
    '1.  选题背景与意义',
    '2.  项目概况与小组分工',
    '3.  需求分析（业务流程 · 用例模型）',
    '4.  系统设计（总体架构 · 数据库 · 核心算法）',
    '5.  系统实现与现场演示',
    '6.  系统测试与部署',
    '7.  总结与展望',
], size=22, spacing=1.35)

# ================= S3 背景与意义 =================
s = prs.slides.add_slide(BLANK)
add_title(s, '一、选题背景与意义', 3)
add_text(s, 0.7, 1.25, 12, 0.5, ['【背景】'], size=20, bold=True, color=PRIMARY)
add_bullets(s, 0.9, 1.75, 11.8, 2.4, [
    '城市机动车保有量持续增长，停车难成为突出的城市问题',
    '传统停车场依赖人工纸质登记：效率低、易拥堵、台账难查询',
    '手工估算停车费容易出错，引发收费纠纷、难以对账审计',
], size=17)
add_text(s, 0.7, 3.85, 12, 0.5, ['【意义】'], size=20, bold=True, color=PRIMARY)
add_bullets(s, 0.9, 4.35, 11.8, 2.6, [
    '把“进场—停放—出场—计费—统计”全流程数字化，提高通行效率、减少人为差错',
    '记录永久留存、费用自动计算，管理者可随时查询任意时段的经营数据',
    'Java + MySQL 低成本、易部署，适配中小型停车场，可平滑升级为车牌识别/扫码支付系统',
], size=17)

# ================= S4 项目概况 =================
s = prs.slides.add_slide(BLANK)
add_title(s, '二、项目概况与功能模块', 4)
add_bullets(s, 0.7, 1.35, 5.4, 5.4, [
    '技术栈：Java + Swing + JDBC + MySQL 8.0',
    '架构：三层架构（表示层 / 业务逻辑层 / 数据访问层）',
    '规模：约 3000 行代码，4 张数据表，24 个车位',
    '功能：登录、车辆进出场、车位管理、记录查询、收入统计',
    '质量：JUnit 16 个自动化用例 + 19 条手工用例全部通过',
], size=17)
place_image(s, os.path.join(FIG, 'fig4_5_功能模块结构图.png'),
            6.3, 1.3, 6.7, 5.5, '图  系统功能模块结构图')

# ================= S5 小组分工 =================
s = prs.slides.add_slide(BLANK)
add_title(s, '二、小组分工（职责到人 · 任务到周）', 5)
data = [
    ('姓名', '角色', '主要职责与分工'),
    ('侯宇建', '组长', '总体架构设计、数据库设计、核心计费与进出场业务编码、系统集成联调、报告撰写与答辩'),
    ('朱海鹏', '组员', '查询统计模块编码（记录查询、收入统计）、系统编译部署与打包、README 操作文档'),
    ('朱嘉骏', '组员', '登录窗体、主界面及五个功能面板的界面设计与实现、运行截图采集'),
    ('雷静静', '组员', '需求分析（业务流程图、用例图、功能与性能需求）、测试用例设计与执行'),
    ('付拎娜', '组员', '数据库建库建表与初始化数据、数据访问层 DAO 编码与数据层测试'),
]
tbl = s.shapes.add_table(len(data), 3, Inches(0.7), Inches(1.45),
                         Inches(11.9), Inches(4.9)).table
tbl.columns[0].width = Inches(1.5)
tbl.columns[1].width = Inches(1.3)
tbl.columns[2].width = Inches(9.1)
for r, row in enumerate(data):
    for c, val in enumerate(row):
        cell = tbl.cell(r, c)
        cell.text = ''
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER if c < 2 or r == 0 else PP_ALIGN.LEFT
        run = p.add_run()
        run.text = val
        set_font(run, size=15 if r else 16, bold=(r == 0), color=DARK)
        if r == 0:
            cell.fill.solid()
            cell.fill.fore_color.rgb = LIGHT

# ================= S6 需求分析① 业务流程 =================
s = prs.slides.add_slide(BLANK)
add_title(s, '三、需求分析 ①：业务流程与核心规则', 6)
add_bullets(s, 0.7, 1.35, 5.6, 5.5, [
    '业务主线：车辆到达 → 查空位 → 登记入场 → 停放 → 离场 → 计费 → 放行',
    '核心规则 1：车位状态与车辆记录必须一致（进出场双状态联动）',
    '核心规则 2：同一车牌未出场前禁止重复入场',
    '核心规则 3：停车费按统一标准自动计算',
    '核心规则 4：所有进出记录永久留存，可查询对账',
], size=17)
place_image(s, os.path.join(FIG, 'fig3_1_业务流程图.png'),
            6.6, 1.2, 6.2, 5.7, '图  停车场业务流程图')

# ================= S7 需求分析② 用例 =================
s = prs.slides.add_slide(BLANK)
add_title(s, '三、需求分析 ②：用例模型', 7)
add_bullets(s, 0.7, 1.35, 5.6, 5.5, [
    '参与者：管理员、操作员两类角色',
    '共 7 个用例：系统登录、进场登记、出场结算、车位管理、记录查询、收入统计、用户管理',
    '“系统登录”是其余用例的前置条件（include）',
    '性能指标：常规操作响应 ≤ 1 秒，支持 10 万条以上记录',
], size=17)
place_image(s, os.path.join(FIG, 'fig3_2_用例图.png'),
            6.5, 1.2, 6.4, 5.7, '图  系统用例图')

# ================= S8 总体架构 =================
s = prs.slides.add_slide(BLANK)
add_title(s, '四、系统总体设计：三层架构', 8)
add_bullets(s, 0.7, 1.35, 5.6, 5.5, [
    '表示层：7 个 Swing 界面类，只负责展示与事件响应',
    '业务层：3 个 Service + 计费器与校验器，承载全部业务规则',
    '数据访问层：4 个 DAO + DBUtil，PreparedStatement 防注入',
    '调用严格单向：界面 → 业务 → 数据访问 → 数据库',
    '出场结算双表更新置于同一事务，失败自动回滚',
], size=17)
place_image(s, os.path.join(FIG, 'fig4_1_系统架构图.png'),
            6.5, 1.2, 6.4, 5.7, '图  系统总体架构图')

# ================= S9 数据库设计 =================
s = prs.slides.add_slide(BLANK)
add_title(s, '四、数据库设计（E-R 图）', 9)
add_bullets(s, 0.7, 1.35, 5.6, 5.5, [
    '4 个实体：系统用户、车位、进出记录、收费标准',
    '4 张表：sys_user / parking_space / vehicle_record / fee_rule',
    'InnoDB 引擎 + utf8mb4 字符集，支持事务与中文',
    'plate_no、in_time 建索引，加速检索与统计',
    '初始化脚本一键建库，数据可复现',
], size=17)
place_image(s, os.path.join(FIG, 'fig4_2_ER图.png'),
            6.4, 1.2, 6.5, 5.7, '图  系统 E-R 图')

# ================= S10 核心计费算法 =================
s = prs.slides.add_slide(BLANK)
add_title(s, '四、核心算法：停车计费规则', 10)
add_bullets(s, 0.9, 1.4, 11.9, 3.4, [
    '规则 1：停放 15 分钟（含）以内免费',
    '规则 2：不足 1 小时按 1 小时计（时长向上取整）',
    '规则 3：首小时小型车 3 元 / 大型车 6 元，超出后每小时加收 2 元 / 4 元',
    '规则 4：每满 24 小时按封顶价计收：小型车 25 元 / 大型车 50 元',
], size=19, spacing=1.3)
box = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.4), Inches(4.6),
                         Inches(10.5), Inches(1.7))
box.fill.solid()
box.fill.fore_color.rgb = LIGHT
box.line.color.rgb = PRIMARY
box.line.width = Pt(1.5)
box.shadow.inherit = False
tf = box.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.alignment = PP_ALIGN.CENTER
r = p.add_run()
r.text = '计算示例：陕A12345 停放 2 小时 10 分 → 计为 3 小时'
set_font(r, size=20, bold=True, color=PRIMARY)
p2 = tf.add_paragraph()
p2.alignment = PP_ALIGN.CENTER
r2 = p2.add_run()
r2.text = '费用 = 3（首小时）+ 2 × 2（续时 2 小时）= 7.00 元   ← 与出场结算界面显示一致'
set_font(r2, size=18, color=DARK)
add_text(s, 0.9, 6.45, 11.9, 0.5,
         ['算法封装为静态类 FeeCalculator，不依赖数据库，便于单元测试'],
         size=15, color=GRAY, align=PP_ALIGN.CENTER)

# ================= S11 实现① 登录与主界面 =================
s = prs.slides.add_slide(BLANK)
add_title(s, '五、系统实现 ①：登录与主界面', 11)
place_image(s, os.path.join(SHOT, '1-登录界面.png'),
            0.5, 1.3, 4.2, 5.4, '图  系统登录界面')
place_image(s, os.path.join(SHOT, '2-系统主界面.png'),
            4.9, 1.3, 8.2, 5.4, '图  系统主界面（状态栏实时统计）')

# ================= S12 实现② 进出场 =================
s = prs.slides.add_slide(BLANK)
add_title(s, '五、系统实现 ②：车辆进场 / 出场结算', 12)
place_image(s, os.path.join(SHOT, '3-车辆进场登记.png'),
            0.4, 1.3, 6.4, 5.4, '图  车辆进场登记（格式与重复进场校验）')
place_image(s, os.path.join(SHOT, '5-车辆出场结算.png'),
            6.9, 1.3, 6.4, 5.4, '图  出场结算（费用实时预览）')

# ================= S13 实现③ 查询统计 =================
s = prs.slides.add_slide(BLANK)
add_title(s, '五、系统实现 ③：记录查询 / 收入统计', 13)
place_image(s, os.path.join(SHOT, '7-记录查询.png'),
            0.4, 1.3, 6.4, 5.4, '图  进出记录组合查询')
place_image(s, os.path.join(SHOT, '8-收入统计.png'),
            6.9, 1.3, 6.4, 5.4, '图  收入统计（四项指标 + 明细）')

# ================= S14 测试与部署 =================
s = prs.slides.add_slide(BLANK)
add_title(s, '六、系统测试与部署', 14)
add_bullets(s, 0.7, 1.35, 6.6, 5.5, [
    'JUnit 5：16 个自动化用例全部通过',
    '覆盖：免费边界、向上取整、封顶价、异常输入、进出场集成流程',
    '手工用例 19 条：登录、进出场、占用车位删除等正常/异常路径',
    '部署：sql 脚本建库 + build/run/test 三个一键脚本',
    'GitHub 仓库完整提交记录，可追溯版本管理',
], size=17)
place_image(s, os.path.join(FIG, 'fig6_1_测试运行结果.png'),
            7.6, 1.2, 5.3, 5.7, '图  JUnit 测试运行结果（16/16）')

# ================= S15 总结与展望 =================
s = prs.slides.add_slide(BLANK)
add_title(s, '七、总结与展望', 15)
add_text(s, 0.7, 1.3, 6, 0.5, ['【总结】'], size=20, bold=True, color=PRIMARY)
add_bullets(s, 0.9, 1.8, 5.7, 4.8, [
    '完成需求—设计—编码—测试—部署全流程',
    '三层架构 + 事务 + 参数化查询落地应用',
    '16/16 自动化测试通过，系统稳定可用',
    '五人分工协作，按期完成全部交付物',
], size=17)
add_text(s, 6.9, 1.3, 6, 0.5, ['【展望】'], size=20, bold=True, color=ORANGE)
add_bullets(s, 7.1, 1.8, 5.7, 4.8, [
    '密码加盐哈希（BCrypt）与登录审计',
    '对接车牌识别、扫码支付，实现无感进出',
    '升级 B/S 架构，支持多终端远程管理',
    '增加 Excel 报表导出与可视化图表',
], size=17)

# ================= S16 致谢 =================
s = prs.slides.add_slide(BLANK)
bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, Inches(2.9), prs.slide_width, Inches(0.06))
bar.fill.solid()
bar.fill.fore_color.rgb = PRIMARY
bar.line.fill.background()
bar.shadow.inherit = False
add_text(s, 0, 1.9, 13.333, 1.0, ['恳请各位老师批评指正！'], size=40, bold=True,
         color=PRIMARY, align=PP_ALIGN.CENTER)
add_text(s, 0, 3.3, 13.333, 1.6, [
    '感谢指导教师的悉心指导，感谢组员的通力合作',
    '汇报人：侯宇建    成员：朱海鹏 · 朱嘉骏 · 雷静静 · 付拎娜',
], size=20, color=DARK, align=PP_ALIGN.CENTER, spacing=1.5)

prs.save(OUT)
print('已生成:', OUT, ' 幻灯片数:', len(prs.slides.__iter__.__self__._sldIdLst))
