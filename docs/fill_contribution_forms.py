# -*- coding: utf-8 -*-
"""按分工为 5 位组员各生成一份《个人贡献内容及评分》"""
import os
import sys
from copy import deepcopy

from docx import Document
from docx.oxml.ns import qn

sys.stdout.reconfigure(encoding='utf-8')

BASE = r'C:\Users\侯宇建\Desktop\Java实训'
TPL = os.path.join(BASE, '《Java程序设计课程设计》个人贡献内容及评分.docx')
CLASS = '软件工程2601班'

# (学号, 姓名, 11 行“个人贡献情况”)
PEOPLE = [
    ('264040800620', '侯宇建', [
        '主导系统三层总体架构设计，完成数据库E-R图与4张表结构设计，编写建库脚本（主要承担）',
        '划分进场管理、车位管理、查询统计等功能模块并定义模块接口（主要承担）',
        '确定界面原型与统一配色风格，审定各面板布局（协助）',
        '提出停车管理系统选题，组建5人小组、制定分工与进度计划（主要承担）',
        '编写核心计费算法FeeCalculator与进出场业务RecordService，完成系统集成联调（主要承担）',
        '编写并运行JUnit测试用例，定位修复缺陷（协助）',
        '撰写课程设计报告，制作汇报材料并主讲答辩（主要承担）',
        '组织业务流程调研，审核业务流程图与核心业务规则（主要承担）',
        '参与用例分析，审核用例图与用例描述（协助）',
        '审核功能需求清单与输入处理输出描述（协助）',
        '提出可度量的性能指标与保障措施（协助）',
    ]),
    ('264040800639', '朱海鹏', [
        '参与总体架构讨论，负责统计查询相关SQL设计（协助）',
        '设计记录查询与收入统计功能方案（主要承担）',
        '配合完成查询统计面板的布局与交互（协助）',
        '参与小组组建与任务分工（参与）',
        '编码实现QueryPanel、StatsPanel及收入统计口径计算（主要承担）',
        '执行查询统计功能测试并记录结果（参与）',
        '参与汇报材料准备与功能演示（参与）',
        '梳理查询统计相关业务需求（参与）',
        '参与用户需求分析（参与）',
        '细化进出记录查询与收入统计的功能需求（参与）',
        '提出统计查询响应时间与数据容量指标（参与）',
    ]),
    ('264040800640', '朱嘉俊', [
        '参与界面层结构设计，明确界面与业务层接口（协助）',
        '设计各功能面板的交互流程与操作路径（主要承担）',
        '实现登录窗体LoginFrame、主界面MainFrame及五个功能面板（主要承担）',
        '参与小组组建与任务分工（参与）',
        '完成全部Swing界面编码与8张运行截图（主要承担）',
        '执行界面功能手工测试，记录界面缺陷（参与）',
        '参与界面演示（参与）',
        '从界面操作角度梳理业务流程（参与）',
        '绘制界面原型并参与用例分析（主要承担）',
        '参与功能需求讨论（参与）',
        '考虑界面易用性与提示信息完整性（参与）',
    ]),
    ('264040800603', '雷静静', [
        '参与需求调研与技术方案讨论（参与）',
        '参与功能模块划分讨论（参与）',
        '提出界面易用性改进建议（参与）',
        '参与小组组建与任务分工（参与）',
        '配合完成需求与测试相关任务实施（参与）',
        '设计登录、进出场、计费用例表并执行JUnit测试（主要承担）',
        '参与汇报材料准备（参与）',
        '梳理停车业务流程，绘制业务流程图（主要承担）',
        '识别参与者与用例，绘制用例图并编写用例描述（主要承担）',
        '编写功能需求清单与输入处理输出描述（主要承担）',
        '编写性能需求指标表并给出保障措施（主要承担）',
    ]),
    ('264040800602', '付拎娜', [
        '按E-R图建立parkingdb数据库及4张数据表，编写初始化数据（主要承担）',
        '参与功能模块划分讨论（参与）',
        '参与界面与数据联动调试（协助）',
        '参与小组组建与任务分工（参与）',
        '编码实现SysUserDao等4个数据访问类与连接工具DBUtil（主要承担）',
        '参与数据层增删改查功能测试（参与）',
        '参与汇报材料准备（参与）',
        '参与业务需求梳理（参与）',
        '参与用例分析（参与）',
        '参与功能需求讨论（参与）',
        '关注数据容量与可靠性，参与性能需求分析（参与）',
    ]),
]


def set_cell_text(cell, text, ref_run=None):
    """写入单元格文本，尽量沿用参照单元格的字体"""
    # 删除多余段落
    for extra in cell.paragraphs[1:]:
        extra._p.getparent().remove(extra._p)
    p = cell.paragraphs[0]
    for r in list(p.runs):
        r._element.getparent().remove(r._element)
    run = p.add_run(text)
    if ref_run is not None and ref_run._r.find(qn('w:rPr')) is not None:
        old = run._r.find(qn('w:rPr'))
        if old is not None:
            run._r.remove(old)
        run._r.insert(0, deepcopy(ref_run._r.find(qn('w:rPr'))))
    return run


for sid, name, contribs in PEOPLE:
    d = Document(TPL)
    # 表头行：学号/姓名/班级/小组
    for p in d.paragraphs:
        if p.text.strip().startswith('学号'):
            ref = p.runs[0] if p.runs else None
            for r in list(p.runs):
                r._element.getparent().remove(r._element)
            run = p.add_run(f'学号：{sid}    姓名：{name}    班级：{CLASS}    小组：')
            if ref is not None and ref._r.find(qn('w:rPr')) is not None:
                run._r.insert(0, deepcopy(ref._r.find(qn('w:rPr'))))
            break

    table = d.tables[0]
    assert len(table.rows) == 13, f'{name}: 表行数异常 {len(table.rows)}'
    for i, text in enumerate(contribs, start=1):
        row = table.rows[i]
        no = row.cells[0].text.strip()
        assert no == str(i), f'{name}: 第{i}行序号为{no!r}'
        ref_runs = row.cells[3].paragraphs[0].runs
        ref = ref_runs[0] if ref_runs else None
        set_cell_text(row.cells[4], text, ref)
        # 得分列留空

    out = os.path.join(BASE, f'《Java程序设计课程设计》个人贡献内容及评分-{name}.docx')
    d.save(out)
    print('已生成:', out)

# 复读校验第一份
d = Document(os.path.join(BASE, f'《Java程序设计课程设计》个人贡献内容及评分-侯宇建.docx'))
print('校验表头:', d.paragraphs[1].text)
t = d.tables[0]
for i in (1, 6, 11):
    print(f'  行{i}:', t.rows[i].cells[3].text, '->', t.rows[i].cells[4].text[:40])
