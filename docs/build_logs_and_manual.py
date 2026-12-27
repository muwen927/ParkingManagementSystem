# -*- coding: utf-8 -*-
"""生成：03-3 阶段性日志（5次）.docx 与 项目运行说明文档.docx"""
import os
import sys

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

sys.stdout.reconfigure(encoding='utf-8')

REPO_DOCS = r'C:\Users\侯宇建\Desktop\Java实训\ParkingManagementSystem\docs\提交材料'
os.makedirs(REPO_DOCS, exist_ok=True)


def set_run(run, size=12, cn='宋体', en='Times New Roman', bold=False):
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.name = en
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.get_or_add_rFonts()
    rFonts.set(qn('w:eastAsia'), cn)


def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:fill'), fill)
    tcPr.append(shd)


# ============================ 03-3 阶段性日志 ============================
doc = Document()
sec = doc.sections[0]
sec.top_margin, sec.bottom_margin = Cm(2.2), Cm(2.2)
sec.left_margin, sec.right_margin = Cm(2.4), Cm(2.4)

t = doc.add_paragraph()
t.alignment = WD_ALIGN_PARAGRAPH.CENTER
set_run(t.add_run('《Java程序设计课程设计》阶段性日志（5次）'), 16, cn='黑体', bold=True)
sub = doc.add_paragraph()
sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
set_run(sub.add_run('题目：停车管理系统      小组成员：侯宇建、朱海鹏、朱嘉骏、雷静静、付拎娜'), 10.5)

headers = ['次数/日期', '阶段', '工作内容（分工）', '阶段成果', '存在问题及解决', '签名']
logs = [
    ('第1次\n2026-12-21', '需求分析与选题',
     '小组会议确定选题“停车管理系统”；雷静静调研停车场日常业务，绘制业务流程图、用例图，'
     '编写功能需求与性能需求清单；侯宇建填写小组选题申请表，明确五人分工与进度安排。',
     '选题申请表、业务流程图、用例图、功能/性能需求清单',
     '“车位状态与车辆记录一致性”最初描述模糊，经小组讨论明确为“进出场双状态联动”规则并写入需求。',
     ''),
    ('第2次\n2026-12-22', '系统设计',
     '侯宇建设计系统三层架构与E-R图、4张表结构；朱嘉骏绘制主界面布局线框图；'
     '付拎娜依据E-R图规划建表脚本；小组共同评审停车计费规则。',
     '系统架构图、E-R图、界面线框图、计费规则初稿',
     '24小时封顶价与分段计费存在冲突，确定“按24小时分段计费，余时部分同样受单日封顶约束”。',
     ''),
    ('第3次\n2026-12-24', '编码实现（上）',
     '付拎娜完成parkingdb建库建表与初始化数据，编写4个DAO数据访问类；'
     '侯宇建完成FeeCalculator计费算法与RecordService进出场核心业务；朱海鹏开始查询统计面板编码。',
     '数据层与业务层可运行，进场登记、出场计费功能联调通过',
     '出场结算时车辆记录与车位状态分两步更新可能只成功一半，改用JDBC事务+异常回滚解决。',
     ''),
    ('第4次\n2026-12-26', '编码实现（下）与系统测试',
     '朱嘉骏完成登录窗体、主界面及五个功能面板，采集8张运行截图；'
     '雷静静设计19条手工用例与16条JUnit用例并执行；侯宇建完成系统集成联调并撰写课程设计报告。',
     '系统完整可运行；JUnit 16/16用例全部通过；报告初稿38页',
     '进场面板空闲车位下拉列表登记后不刷新，改为登记成功后统一刷新状态栏与下拉数据。',
     ''),
    ('第5次\n2026-12-27', '部署、文档与答辩准备',
     '朱海鹏编写build/run/test一键脚本与README操作文档，完成部署说明；'
     '小组完成组内互评与个人任务认领表；侯宇建生成答辩PPT，将全部代码推送至Git仓库并打包提交材料。',
     '一键部署包、Git仓库完整提交记录、答辩PPT、提交材料zip',
     'IDEA打开工程时模块未识别src导致无法运行，修正模块配置与jar运行作用域并提交修复。',
     ''),
]

table = doc.add_table(rows=1 + len(logs), cols=len(headers))
table.style = 'Table Grid'
widths = [Cm(2.4), Cm(2.4), Cm(6.0), Cm(3.6), Cm(4.4), Cm(1.6)]
for i, h in enumerate(headers):
    cell = table.rows[0].cells[i]
    cell.text = ''
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_run(p.add_run(h), 10.5, cn='黑体', bold=True)
    shade(cell, 'DCE9F7')

for r, row_data in enumerate(logs, start=1):
    for c, val in enumerate(row_data):
        cell = table.rows[r].cells[c]
        cell.text = ''
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c in (0, 1, 5) else WD_ALIGN_PARAGRAPH.LEFT
        lines = val.split('\n')
        for i, line in enumerate(lines):
            run = p.add_run(line)
            set_run(run, 9)
            if i < len(lines) - 1:
                run.add_break()
    table.rows[r].height = Cm(3.4)

out1 = os.path.join(REPO_DOCS, '03-3 阶段性日志（5次）.docx')
doc.save(out1)
print('已生成:', out1)

# ============================ 项目运行说明文档 ============================
doc2 = Document()
sec = doc2.sections[0]
sec.top_margin, sec.bottom_margin = Cm(2.2), Cm(2.2)
sec.left_margin, sec.right_margin = Cm(2.6), Cm(2.6)


def h(level, text):
    p = doc2.add_paragraph()
    set_run(p.add_run(text), 15 if level == 1 else 13, cn='黑体', bold=True)
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(6)
    return p


def body(text, size=12):
    p = doc2.add_paragraph()
    p.paragraph_format.first_line_indent = Pt(24)
    p.paragraph_format.line_spacing = 1.5
    set_run(p.add_run(text), size)
    return p


def bullet(text):
    p = doc2.add_paragraph()
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.left_indent = Pt(24)
    set_run(p.add_run(text), 12)


tt = doc2.add_paragraph()
tt.alignment = WD_ALIGN_PARAGRAPH.CENTER
set_run(tt.add_run('停车管理系统  项目运行说明文档'), 18, cn='黑体', bold=True)
st = doc2.add_paragraph()
st.alignment = WD_ALIGN_PARAGRAPH.CENTER
set_run(st.add_run('西安思源学院 · Java程序设计课程设计 · 侯宇建小组'), 10.5)

h(1, '一、系统简介')
body('停车管理系统是基于 Java 语言开发的单机版停车场管理软件，提供用户登录、车辆进场登记、'
     '车辆出场计费结算、车位信息管理、进出记录查询与收入统计六大功能。'
     '系统采用 Swing 图形界面 + JDBC + MySQL 8.0 技术栈，按“表示层—业务逻辑层—数据访问层”三层架构组织。')

h(1, '二、运行环境')
for line in ['操作系统：Windows 10 / 11（64位）',
             'JDK：Java 8 及以上（开发环境为 JDK 19）',
             '数据库：MySQL 8.0（需启动 MySQL 服务，Windows 服务名 MySQL80）',
             '开发工具（可选）：IntelliJ IDEA 2024.3 及以上',
             '依赖 jar：lib/mysql-connector-j-8.0.33.jar、lib/junit-platform-console-standalone-1.8.1.jar（随仓库提供）']:
    bullet('· ' + line)

h(1, '三、数据库初始化')
body('在工程根目录执行以下命令（会自动重建 parkingdb 数据库、4 张表并写入演示数据）：')
p = doc2.add_paragraph()
p.paragraph_format.left_indent = Pt(24)
set_run(p.add_run('"C:\\Program Files\\MySQL\\MySQL Server 8.0\\bin\\mysql.exe" -u root -p < sql\\parkingdb.sql'),
        10.5, cn='宋体', en='Consolas')
body('数据库连接账号为 root / 123456（见 src/com/parking/util/DBUtil.java），'
     '连接地址 localhost:3306，字符集 utf8mb4。')

h(1, '四、运行方式（三选一）')
bullet('方式一（推荐）：双击工程根目录的 run.bat —— 自动编译并启动登录界面。')
bullet('方式二：用 IntelliJ IDEA 打开工程，运行 src/com/parking/Main.java（或在 main 方法处按 Shift+F10）。')
bullet('方式三：命令行执行 java -cp "out;lib/*" com.parking.Main（需先执行 build.bat 编译）。')

h(1, '五、默认账号')
acc = doc2.add_table(rows=6, cols=4)
acc.style = 'Table Grid'
acc_data = [
    ('登录名', '密码', '姓名', '角色'),
    ('houyj', '123456', '侯宇建', '管理员'),
    ('leijj', '123456', '雷静静', '操作员'),
    ('fuln', '123456', '付拎娜', '操作员'),
    ('zhujj', '123456', '朱嘉骏', '操作员'),
    ('zhuhp', '123456', '朱海鹏', '操作员'),
]
for r, row in enumerate(acc_data):
    for c, val in enumerate(row):
        cell = acc.rows[r].cells[c]
        cell.text = ''
        pp = cell.paragraphs[0]
        pp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        set_run(pp.add_run(val), 11, bold=(r == 0))

h(1, '六、运行测试')
body('双击 test.bat（或在 IDEA 中运行任意测试类），JUnit 控制台将执行 16 个测试用例，'
     '覆盖计费边界、格式校验与进出场集成流程，预期结果为 16 个用例全部通过，'
     '测试日志保存于 docs/test-report.txt。')

h(1, '七、功能清单与演示数据')
for line in ['登录：错误密码会弹出提示；正确账号进入主界面，状态栏实时显示在场车辆与车位占用。',
             '进场：输入车牌（格式如 陕A12345）、选择空闲车位登记，车位自动置为“占用”。',
             '出场：按车牌查询在场记录，自动计算停车费（15分钟内免费、首小时3元、续时2元/小时、24小时封顶25元），确认后事务结算并释放车位。',
             '车位管理：按状态筛选、新增/修改/删除，占用车位禁止删除。',
             '记录查询：车牌、状态、日期范围组合查询；收入统计：当日/本月收入、在场车辆、车位使用率。',
             '演示数据：5 个用户、24 个车位、3 辆在场车辆、6 条历史记录。']:
    bullet('· ' + line)

h(1, '八、常见问题（FAQ）')
bullet('Q1：启动报“MySQL 驱动加载失败”？ A：确认 lib/mysql-connector-j-8.0.33.jar 存在，且 MySQL 服务已启动。')
bullet('Q2：登录无反应/连接被拒绝？ A：检查 MySQL80 服务是否运行（services.msc），账号密码是否为上表默认值。')
bullet('Q3：中文乱码？ A：确认执行建库脚本时使用 --default-character-set=utf8mb4，程序以 UTF-8 编译。')
bullet('Q4：IDEA 中无法运行 Main.java？ A：确认 Project SDK 指向 JDK，src 已标记为源码根目录（File→Reload All from Disk）。')

h(1, '九、工程目录结构')
for line in ['src/com/parking/        源码（entity 实体、dao 数据访问、service 业务、ui 界面、util 工具）',
             'test/com/parking/       JUnit 5 测试用例',
             'sql/parkingdb.sql       数据库初始化脚本',
             'lib/                    JDBC 驱动与 JUnit 运行器',
             'docs/                   报告插图、运行截图、测试报告与提交材料',
             'build.bat / run.bat / test.bat   编译 / 运行 / 测试脚本']:
    p = doc2.add_paragraph()
    p.paragraph_format.line_spacing = 1.3
    set_run(p.add_run(line), 10.5, cn='宋体', en='Consolas')

out2 = os.path.join(REPO_DOCS, '项目运行说明文档.docx')
doc2.save(out2)
print('已生成:', out2)
