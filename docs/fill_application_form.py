# -*- coding: utf-8 -*-
"""填写 03-1 小组选题申请表 中的“负责模块”与“具体交付物”两列"""
import re
import shutil
import sys

sys.stdout.reconfigure(encoding='utf-8')

PATH = r'C:\Users\侯宇建\Desktop\Java实训\03-1 小组选题申请表.doc'
BACKUP = r'C:\Users\侯宇建\Desktop\Java实训\03-1 小组选题申请表-原始备份.doc'

# 学号 -> (负责模块, 具体交付物)
FILL = {
    '264040800620': (
        '总体架构设计、数据库设计、车辆进出管理模块（组长）',
        '系统总体架构图与E-R图；建库脚本parkingdb.sql；核心代码FeeCalculator、RecordService；'
        '集成后的可运行系统与课程设计报告'),
    '264040800639': (
        '查询统计模块、系统编译部署',
        '记录查询与收入统计面板源码QueryPanel、StatsPanel；编译运行脚本build.bat、run.bat、test.bat；'
        'README操作维护文档'),
    '264040800640': (
        '用户界面设计与实现',
        '登录窗体LoginFrame、主界面MainFrame及五个功能面板源码；8张系统运行界面截图'),
    '264040800603': (
        '需求分析、系统测试',
        '业务流程图、用例图、功能与性能需求表；测试用例表6.2~6.4；JUnit测试报告test-report.txt'),
    '264040800602': (
        '数据库实现、数据访问层（DAO）',
        'parkingdb建库建表与初始化数据；SysUserDao等4个数据访问类源码；数据层测试记录'),
}


def cell_inner(html_cell):
    m = re.match(r'<td[^>]*>(.*)</td>\s*$', html_cell, re.S | re.I)
    return m.group(1) if m else None


def make_inner(text):
    return ('<p class=MsoNormal><span style=\'color:black;mso-color-alt:windowtext\'>'
            + text + '</span><span lang=EN-US><o:p></o:p></span></p>')


raw = open(PATH, 'rb').read()
text = raw.decode('utf-16')

tbl_m = re.search(r'<table\b.*?</table>', text, re.S | re.I)
assert tbl_m, '未找到表格'
table = tbl_m.group(0)

rows = re.findall(r'<tr\b.*?</tr>', table, re.S | re.I)
print('行数(含表头):', len(rows))

matched = {}
new_rows = []
for ri, row in enumerate(rows):
    cells = re.findall(r'<td\b.*?</td>', row, re.S | re.I)
    if ri == 0 or len(cells) < 5:
        new_rows.append(row)
        continue
    id_cell = re.sub(r'<[^>]+>', '', cells[2]).strip() if len(cells) > 2 else ''
    # 学号在第1列（index 0），姓名 index 1
    id_cell = re.sub(r'<[^>]+>', '', cells[0]).strip()
    name_cell = re.sub(r'<[^>]+>', '', cells[1]).strip()
    print(f'row{ri}: 学号={id_cell!r} 姓名={name_cell!r} '
          f'模块={re.sub(chr(10), " ", re.sub(r"<[^>]+>", "", cells[3]))[:30]!r}')
    if id_cell in FILL:
        mod, deliver = FILL[id_cell]
        c3 = re.match(r'(<td[^>]*>)(.*)(</td>)', cells[3], re.S | re.I).group(0)
        c4 = re.match(r'(<td[^>]*>)(.*)(</td>)', cells[4], re.S | re.I).group(0)
        new_c3 = re.sub(r'(>)(.*)(</td>)',
                        lambda m: m.group(1) + make_inner(mod) + m.group(3),
                        c3, count=1, flags=re.S)
        new_c4 = re.sub(r'(>)(.*)(</td>)',
                        lambda m: m.group(1) + make_inner(deliver) + m.group(3),
                        c4, count=1, flags=re.S)
        new_row = row.replace(cells[3], new_c3, 1).replace(cells[4], new_c4, 1)
        new_rows.append(new_row)
        matched[id_cell] = name_cell
    else:
        new_rows.append(row)

print('已匹配:', matched)
if len(matched) != 5:
    print('匹配数不为5，不写入！')
    sys.exit(1)

shutil.copy2(PATH, BACKUP)
print('已备份:', BACKUP)

new_table = table
for old_row, new_row in zip(rows, new_rows):
    if old_row != new_row:
        new_table = new_table.replace(old_row, new_row, 1)
new_text = text.replace(table, new_table, 1)
open(PATH, 'wb').write(new_text.encode('utf-16'))
print('已写入:', PATH)

# 复读校验
check = open(PATH, 'rb').read().decode('utf-16')
ct = re.search(r'<table\b.*?</table>', check, re.S | re.I).group(0)
for row in re.findall(r'<tr\b.*?</tr>', ct, re.S | re.I)[1:]:
    cells = re.findall(r'<td\b.*?</td>', row, re.S | re.I)
    plain = [re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', c)).strip() for c in cells]
    print(' | '.join(plain))
