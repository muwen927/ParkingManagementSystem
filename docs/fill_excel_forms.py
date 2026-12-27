# -*- coding: utf-8 -*-
"""填写 03-4 个人任务认领表 与 03-2 组内互评表"""
import shutil
import sys

import openpyxl
from openpyxl.styles import Alignment

sys.stdout.reconfigure(encoding='utf-8')

BASE = r'C:\Users\侯宇建\Desktop\Java实训'

# ---------------- 03-4 个人任务认领与完成记录表 ----------------
p1 = BASE + r'\03-4 个人任务认领与完成记录表.xlsx'
shutil.copy2(p1, BASE + r'\03-4 个人任务认领与完成记录表-原始备份.xlsx')

rows1 = {
    3: {  # 侯宇建（D3 已有 目标1/2/3/4，保留）
        'C': '总体架构设计、数据库E-R与表结构设计、核心计费算法与进出场业务编码、'
             '系统集成联调、课程设计报告撰写与答辩汇报',
        'E': 'GitHub仓库 src/com/parking/service/、util/、entity/；sql/parkingdb.sql；'
             '课程设计报告全文（38页）',
        'F': '已完成。系统约3000行代码集成联调通过，可一键编译运行；'
             'JUnit 16个用例全部通过；报告格式符合规范、图表齐全。',
    },
    4: {
        'C': '记录查询与收入统计模块编码（QueryPanel、StatsPanel），'
             '系统编译部署与打包，README操作维护文档编写',
        'E': 'GitHub仓库 src/com/parking/ui/QueryPanel.java、StatsPanel.java；'
             'build.bat、run.bat、test.bat、README.md',
        'F': '已完成。组合查询与当日/本月收入、车位使用率四项指标计算准确；'
             '部署脚本一键运行，文档完整可用。',
    },
    5: {
        'C': '登录窗体、主界面及五个功能面板的界面设计与编码'
             '（LoginFrame、MainFrame、EntryPanel等），8张运行截图采集',
        'E': 'GitHub仓库 src/com/parking/ui/（LoginFrame、MainFrame及各面板）；'
             'docs/screenshots/ 8张界面截图',
        'F': '已完成。界面风格统一、交互提示清晰，截图与报告第5章一致；'
             '现场演示流程流畅无卡顿。',
    },
    6: {
        'C': '需求分析：业务流程图、用例图、功能与性能需求清单编写；'
             '测试用例设计与JUnit测试执行',
        'E': 'GitHub仓库 test/com/parking/（16个JUnit用例）、docs/test-report.txt；'
             '课程设计报告第3、6章',
        'F': '已完成。19条手工用例+16条自动化用例全部通过，'
             '覆盖正常、边界与异常流程，测试报告留档完整。',
    },
    7: {
        'C': '数据库建库建表与初始化数据准备，数据访问层DAO编码'
             '（SysUserDao等4个类及DBUtil），数据层功能测试',
        'E': 'GitHub仓库 sql/parkingdb.sql、src/com/parking/dao/；'
             '课程设计报告4.2节数据库设计',
        'F': '已完成。脚本一键初始化，DAO增删改查与事务操作正确，'
             '数据层测试无脏数据。',
    },
}
targets = {4: '目标1/2', 5: '目标1/2', 6: '目标3/4', 7: '目标1/2'}

wb = openpyxl.load_workbook(p1)
ws = wb.active
wrap = Alignment(wrap_text=True, vertical='center', horizontal='left')
for r, vals in rows1.items():
    for col, text in vals.items():
        cell = ws[f'{col}{r}']
        cell.value = text
        cell.alignment = wrap
    if r in targets:
        ws[f'D{r}'].value = targets[r]
    # 组长确认（侯宇建本人那行留空）
    if r != 3:
        ws[f'H{r}'].value = '侯宇建'
        ws[f'H{r}'].alignment = Alignment(horizontal='center', vertical='center')
    ws.row_dimensions[r].height = 78
# 列宽
for col, w in {'C': 42, 'E': 40, 'F': 40}.items():
    if ws.column_dimensions[col].width is None or ws.column_dimensions[col].width < w:
        ws.column_dimensions[col].width = w
wb.save(p1)
print('已填:', p1)

# ---------------- 03-2 组内互评表 ----------------
p2 = BASE + r'\03-2 组内互评表.xlsx'
shutil.copy2(p2, BASE + r'\03-2 组内互评表-原始备份.xlsx')

# 行 -> (任务完成50%, 学习态度20%, 团队合作30%, 具体事例)
rows2 = {
    3: (94, 95, 92,
        '独立完成记录查询与收入统计两个面板编码，组合查询条件与四项统计指标实现准确；'
        '编写build/run/test三个部署脚本和README文档，部署环节一次通过。'),
    4: (95, 94, 96,
        '完成登录窗体、主界面及五个功能面板开发，交互提示清晰、风格统一；'
        '8张系统运行截图均由其采集整理，演示环节零卡顿。'),
    5: (93, 96, 94,
        '梳理停车业务流程，输出业务流程图、用例图与功能/性能需求表；'
        '设计19条手工用例与16条JUnit用例，发现并跟踪重复进场等边界缺陷。'),
    6: (94, 93, 95,
        '完成parkingdb建库建表与初始化数据，编写4个DAO数据访问类；'
        '出场结算事务一致性由其配合验证，数据层测试未发现脏数据。'),
    7: (98, 97, 99,
        '担任组长，完成总体架构与E-R设计、核心计费算法（15分钟免费、24小时封顶）'
        '与系统集成；统筹五人分工进度，撰写38页课程设计报告并主讲答辩。'),
}

wb2 = openpyxl.load_workbook(p2)
ws2 = wb2.active
for r, (e, f, g, story) in rows2.items():
    ws2[f'E{r}'].value = e
    ws2[f'F{r}'].value = f
    ws2[f'G{r}'].value = g
    ws2[f'H{r}'].value = round(e * 0.5 + f * 0.2 + g * 0.3, 1)
    c = ws2[f'I{r}']
    c.value = story
    c.alignment = Alignment(wrap_text=True, vertical='center', horizontal='left')
    ws2.row_dimensions[r].height = 72
    for col in 'EFGH':
        ws2[f'{col}{r}'].alignment = Alignment(horizontal='center', vertical='center')
if ws2.column_dimensions['I'].width is None or ws2.column_dimensions['I'].width < 55:
    ws2.column_dimensions['I'].width = 55
wb2.save(p2)
print('已填:', p2)

# ---------------- 复读校验 ----------------
for path in (p1, p2):
    print('=' * 20, path.split('\\')[-1])
    wb = openpyxl.load_workbook(path)
    ws = wb.active
    for row in ws.iter_rows(min_row=2):
        vals = [str(c.value)[:38].replace('\n', ' ') if c.value is not None else '' for c in row]
        if any(vals):
            print(' | '.join(vals))
