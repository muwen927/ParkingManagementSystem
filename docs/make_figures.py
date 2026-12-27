# -*- coding: utf-8 -*-
"""生成课程设计报告所需插图（流程图、用例图、架构图、E-R图、类图、模块图等）"""
import os
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures")
os.makedirs(OUT, exist_ok=True)

FONT = "C:/Windows/Fonts/msyh.ttc"
FONT_B = "C:/Windows/Fonts/msyhbd.ttc"
FONT_MONO = "C:/Windows/Fonts/consola.ttf"

BLUE = (32, 96, 160)
BLUE_L = (222, 235, 247)
ORANGE = (230, 126, 34)
GREEN = (39, 174, 96)
GRAY = (90, 90, 90)
LINE = (60, 60, 60)


def f(size, bold=False, mono=False):
    if mono:
        return ImageFont.truetype(FONT_MONO, size)
    return ImageFont.truetype(FONT_B if bold else FONT, size)


def text_c(d, xy, s, font, fill=LINE):
    """在 xy 中心绘制文字"""
    bbox = d.textbbox((0, 0), s, font=font)
    w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]
    d.text((xy[0] - w / 2 - bbox[0], xy[1] - h / 2 - bbox[1]), s, font=font, fill=fill)


def box(d, xy, s, font, fill="white", outline=BLUE, width=2, radius=8):
    d.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)
    text_c(d, ((xy[0] + xy[2]) / 2, (xy[1] + xy[3]) / 2), s, font)


def diamond(d, cx, cy, w, h, s, font, fill=(255, 244, 220), outline=ORANGE):
    pts = [(cx, cy - h / 2), (cx + w / 2, cy), (cx, cy + h / 2), (cx - w / 2, cy)]
    d.polygon(pts, fill=fill, outline=outline)
    # outline width
    d.line(pts + [pts[0]], fill=outline, width=2)
    text_c(d, (cx, cy), s, font, fill=(120, 70, 10))


def arrow(d, p1, p2, color=LINE, width=2):
    d.line([p1, p2], fill=color, width=width)
    import math
    ang = math.atan2(p2[1] - p1[1], p2[0] - p1[0])
    L = 10
    for da in (2.6, -2.6):
        d.line([p2, (p2[0] + L * math.cos(ang + da), p2[1] + L * math.sin(ang + da))],
               fill=color, width=width)


def save(img, name):
    path = os.path.join(OUT, name)
    img.save(path)
    print("saved", path)


# ---------------------------------------------------------------- 图3.1 业务流程图
def fig_business_flow():
    W, H = 980, 1150
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    fs, fb = f(22), f(24, bold=True)
    text_c(d, (W / 2, 40), "停车场日常业务流程", fb, fill=BLUE)

    cx = W / 2
    box(d, (cx - 110, 80, cx + 110, 130), "车辆到达停车场", fs, fill=BLUE_L)
    arrow(d, (cx, 130), (cx, 175))

    box(d, (cx - 110, 175, cx + 110, 225), "门岗值班员核验身份", fs)
    arrow(d, (cx, 225), (cx, 270))
    diamond(d, cx, 320, 230, 100, "场内有空闲车位？", fs)
    # 否 → 右侧
    arrow(d, (cx + 115, 320), (cx + 300, 320))
    box(d, (cx + 300, 285, cx + 445, 360), "告知车主\n等待或另寻车场", f(20))
    d.text((cx + 130, 295), "否", font=f(20, bold=True), fill=ORANGE)
    # 是 → 下
    arrow(d, (cx, 370), (cx, 415))
    d.text((cx + 12, 378), "是", font=f(20, bold=True), fill=GREEN)

    box(d, (cx - 130, 415, cx + 130, 475), "发放车位并登记入场信息", fs)
    arrow(d, (cx, 475), (cx, 520))
    box(d, (cx - 130, 520, cx + 130, 580), "车辆停放，车位状态置为占用", fs)
    arrow(d, (cx, 580), (cx, 625))
    box(d, (cx - 110, 625, cx + 110, 675), "车主驾车离场", fs)
    arrow(d, (cx, 675), (cx, 720))
    diamond(d, cx, 775, 230, 100, "超时/需缴费？", fs)
    arrow(d, (cx + 115, 775), (cx + 300, 775))
    d.text((cx + 130, 748), "是", font=f(20, bold=True), fill=GREEN)
    box(d, (cx + 300, 740, cx + 445, 815), "按收费标准\n计算停车费", f(20))
    arrow(d, (cx + 372, 815), (cx + 372, 875))
    arrow(d, (cx + 372, 875), (cx + 150, 875))
    arrow(d, (cx + 150, 875), (cx + 150, 905))
    # 否直接向下
    arrow(d, (cx, 825), (cx, 905))
    d.text((cx + 12, 858), "否", font=f(20, bold=True), fill=GRAY)

    box(d, (cx - 140, 905, cx + 140, 965), "收费放行，释放车位", fs)
    arrow(d, (cx, 965), (cx, 1010))
    box(d, (cx - 140, 1010, cx + 140, 1065), "保存进出记录，更新统计", fs, fill=BLUE_L)
    arrow(d, (cx, 1065), (cx, 1105))
    box(d, (cx - 70, 1105, cx + 70, 1145), "结束", f(22, bold=True), fill=(235, 245, 235), outline=GREEN)
    save(img, "fig3_1_业务流程图.png")


# ---------------------------------------------------------------- 图3.2 用例图
def fig_usecase():
    W, H = 1000, 760
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    fs, fb = f(22), f(24, bold=True)
    text_c(d, (W / 2, 36), "停车管理系统用例图", fb, fill=BLUE)

    # 系统边界
    d.rounded_rectangle((250, 70, 900, 720), outline=BLUE, width=2)
    text_c(d, (575, 95), "停车管理系统", f(22, bold=True), fill=BLUE)

    # 用例
    uses = [
        ("系统登录", 575, 155),
        ("车辆进场登记", 575, 245),
        ("车辆出场结算", 575, 335),
        ("车位信息管理", 575, 425),
        ("进出记录查询", 575, 515),
        ("收入统计报表", 575, 605),
        ("系统用户管理", 790, 155),
    ]
    for name, x, y in uses:
        d.ellipse((x - 95, y - 30, x + 95, y + 30), fill=(245, 249, 255), outline=BLUE, width=2)
        text_c(d, (x, y), name, f(20))

    # 演员
    def actor(x, y, name):
        d.ellipse((x - 22, y - 44, x + 22, y), outline=LINE, width=2)
        d.line((x, y, x, y + 60), fill=LINE, width=2)
        d.line((x - 32, y + 24, x + 32, y + 24), fill=LINE, width=2)
        d.line((x, y + 60, x - 26, y + 100), fill=LINE, width=2)
        d.line((x, y + 60, x + 26, y + 100), fill=LINE, width=2)
        text_c(d, (x, y + 130), name, f(22, bold=True))

    actor(120, 200, "操作员")
    actor(120, 480, "管理员")

    def link(p1, p2):
        d.line([p1, p2], fill=GRAY, width=2)

    # 操作员用例
    for target in [("系统登录", 575, 155), ("车辆进场登记", 575, 245), ("车辆出场结算", 575, 335),
                   ("进出记录查询", 575, 515), ("收入统计报表", 575, 605)]:
        link((142, 230), (target[1] - 95, target[2]))
    # 管理员用例
    for target in [("系统登录", 575, 155), ("车位信息管理", 575, 425),
                   ("系统用户管理", 790, 155), ("收入统计报表", 575, 605)]:
        link((142, 510), (target[1] - 95, target[2]))

    # 注释
    d.rounded_rectangle((40, 640, 235, 715), outline=ORANGE, width=2, fill=(255, 250, 240))
    text_c(d, (137, 660), "《include》", f(18), fill=ORANGE)
    text_c(d, (137, 690), "登录成功后才可", f(16), fill=GRAY)
    text_c(d, (137, 712 - 14), "执行其余用例", f(16), fill=GRAY)
    save(img, "fig3_2_用例图.png")


# ---------------------------------------------------------------- 图4.1 系统架构图
def fig_arch():
    W, H = 900, 720
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    fs, fb = f(22), f(24, bold=True)
    text_c(d, (W / 2, 36), "系统总体架构图", fb, fill=BLUE)

    layers = [
        ("表示层（Swing 界面）", "LoginFrame / MainFrame / EntryPanel / ExitPanel / SpacePanel / QueryPanel / StatsPanel", BLUE_L),
        ("业务逻辑层（Service）", "UserService / SpaceService / RecordService / FeeCalculator（计费算法）/ 校验器", (225, 245, 235)),
        ("数据访问层（DAO · JDBC）", "SysUserDao / ParkingSpaceDao / VehicleRecordDao / FeeRuleDao / DBUtil", (255, 243, 224)),
        ("数据层（MySQL 8.0）", "parkingdb：sys_user / parking_space / vehicle_record / fee_rule", (240, 235, 250)),
    ]
    y = 90
    for title, sub, color in layers:
        d.rounded_rectangle((90, y, 810, y + 105), fill=color, outline=BLUE, width=2)
        text_c(d, (450, y + 32), title, f(23, bold=True), fill=BLUE)
        text_c(d, (450, y + 72), sub, f(17), fill=GRAY)
        if y < 400:
            arrow(d, (450, y + 105), (450, y + 140), color=BLUE, width=3)
        y += 140

    # 侧边：测试
    d.rounded_rectangle((640, 630, 870, 700), fill=(255, 235, 235), outline=(192, 57, 43), width=2)
    text_c(d, (755, 665), "JUnit 5 测试层", f(20, bold=True), fill=(192, 57, 43))
    d.rounded_rectangle((30, 630, 400, 700), fill=(235, 245, 250), outline=BLUE, width=2)
    text_c(d, (215, 665), "MVC 分层 + 事务控制", f(20, bold=True), fill=BLUE)
    save(img, "fig4_1_系统架构图.png")


# ---------------------------------------------------------------- 图4.2 E-R图
def fig_er():
    W, H = 1050, 780
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    fb = f(24, bold=True)
    text_c(d, (W / 2, 36), "系统 E-R 图（实体—联系）", fb, fill=BLUE)

    def entity(cx, cy, name, attrs, w=250, h=40):
        top = cy - (h + 26 * len(attrs)) / 2
        d.rectangle((cx - w / 2, top, cx + w / 2, top + h + 26 * len(attrs)),
                    outline=BLUE, width=2, fill=(245, 249, 255))
        d.rectangle((cx - w / 2, top, cx + w / 2, top + h), fill=BLUE)
        text_c(d, (cx, top + h / 2), name, f(21, bold=True), fill="white")
        for i, a in enumerate(attrs):
            text_c(d, (cx, top + h + 13 + i * 26), a, f(17), fill=LINE)
        return top, top + h + 26 * len(attrs)

    def diamond(cx, cy, s, w=130, h=70):
        d.polygon([(cx, cy - h / 2), (cx + w / 2, cy), (cx, cy + h / 2), (cx - w / 2, cy)],
                  fill=(255, 244, 220), outline=ORANGE)
        d.line([(cx, cy - h / 2), (cx + w / 2, cy), (cx, cy + h / 2), (cx - w / 2, cy),
                (cx, cy - h / 2)], fill=ORANGE, width=2)
        text_c(d, (cx, cy), s, f(18), fill=(120, 70, 10))

    entity(180, 170, "sys_user 系统用户", ["用户编号 PK", "登录名", "密码", "真实姓名", "角色"], w=270)
    entity(180, 560, "parking_space 车位", ["车位编号 PK", "车位号 UK", "区域", "类型", "状态"], w=270)
    entity(760, 170, "fee_rule 收费标准", ["规则编号 PK", "车辆类型", "首小时收费", "每小时收费", "24小时封顶"], w=290)
    entity(760, 560, "vehicle_record 进出记录", ["记录编号 PK", "车牌号", "车位号 FK", "入场/出场时间", "费用", "状态"], w=310)

    diamond(470, 365, "1 : N\n提供", w=150, h=90)
    arrow(d, (605, 560), (545, 410), color=ORANGE)
    arrow(d, (400, 560), (430, 420), color=ORANGE)
    arrow(d, (330, 170), (405, 345), color=GRAY)
    arrow(d, (620, 170), (545, 345), color=GRAY)

    d.text((350, 480), "占用 N:1", font=f(18, bold=True), fill=GRAY)
    d.text((300, 240), "登录/管理", font=f(18, bold=True), fill=GRAY)
    d.text((575, 240), "计费依据 N:1", font=f(18, bold=True), fill=GRAY)
    save(img, "fig4_2_ER图.png")


# ---------------------------------------------------------------- 图4.3 类图
def fig_class():
    W, H = 1080, 860
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    text_c(d, (W / 2, 34), "系统核心类图（部分）", f(24, bold=True), fill=BLUE)

    def cls(cx, cy, name, fields, methods, w=300, h=36):
        n = max(len(fields), len(methods))
        H0 = h + 22 * len(fields) + 6 + 22 * len(methods) + 10
        top = cy - H0 / 2
        d.rectangle((cx - w / 2, top, cx + w / 2, top + H0), outline=BLUE, width=2, fill="white")
        d.rectangle((cx - w / 2, top, cx + w / 2, top + h), fill=BLUE_L)
        d.line((cx - w / 2, top + h, cx + w / 2, top + h), fill=BLUE, width=2)
        text_c(d, (cx, top + h / 2), name, f(19, bold=True), fill=BLUE)
        y = top + h + 4
        for s in fields:
            d.text((cx - w / 2 + 10, y), s, font=f(15), fill=LINE)
            y += 22
        y += 6
        d.line((cx - w / 2, y - 3, cx + w / 2, y - 3), fill=BLUE, width=1)
        for s in methods:
            d.text((cx - w / 2 + 10, y), s, font=f(15), fill=(20, 80, 40))
            y += 22
        return top, top + H0

    t1, b1 = cls(200, 175, "EntryPanel 车辆进场面板",
                 ["- mainFrame: MainFrame", "- recordService: RecordService", "- spaceService: SpaceService"],
                 ["+ demoFill()", "- doEntry()", "- refreshSpaces()"], w=330)
    t2, b2 = cls(560, 175, "ExitPanel 车辆出场面板",
                 ["- recordService: RecordService", "- current: VehicleRecord"],
                 ["+ demoPreview()", "- doSearch()", "- doConfirm()"], w=320)
    t3, b3 = cls(890, 175, "MainFrame 主窗体",
                 ["- currentUser: SysUser", "- tabs: JTabbedPane", "- statusLabel: JLabel"],
                 ["+ refreshStatus()", "+ selectTab()"], w=300)

    t4, b4 = cls(200, 490, "RecordService 进出场业务",
                 ["- recordDao: VehicleRecordDao", "- spaceDao: ParkingSpaceDao", "- feeRuleDao: FeeRuleDao"],
                 ["+ entry()", "+ previewExit()", "+ confirmExit()", "+ query()"], w=330)
    t5, b5 = cls(560, 490, "FeeCalculator 计费器（静态）",
                 ["- FREE_MINUTES: long = 15"],
                 ["+ calculate(in,out,rule)"], w=320)
    t6, b6 = cls(890, 490, "VehicleRecordDao 数据访问",
                 ["- 连接: DBUtil", "- SQL: PreparedStatement"],
                 ["+ insert()", "+ checkout()", "+ query()", "+ sumIncome()"], w=300)

    t7, b7 = cls(380, 760, "VehicleRecord 进出记录实体",
                 ["- plateNo / spaceNo / vehicleType", "- inTime / outTime / fee", "- status"],
                 ["+ getter / setter"], w=340)
    t8, b8 = cls(760, 760, "FeeRule 收费标准实体",
                 ["- firstHour / perHour", "- dailyCap"], ["+ getter / setter"], w=300)

    def rel(p1, p2, label=None, color=GRAY, dash=False):
        if dash:
            # dashed
            import math
            x1, y1 = p1; x2, y2 = p2
            dist = math.hypot(x2 - x1, y2 - y1)
            steps = int(dist / 12)
            for i in range(0, steps, 2):
                a = (x1 + (x2 - x1) * i / steps, y1 + (y2 - y1) * i / steps)
                b = (x1 + (x2 - x1) * min(i + 1, steps) / steps,
                     y1 + (y2 - y1) * min(i + 1, steps) / steps)
                d.line([a, b], fill=color, width=2)
        else:
            d.line([p1, p2], fill=color, width=2)
        if label:
            mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
            text_c(d, (mx, my - 12), label, f(15), fill=color)

    rel((200, b1), (200, t4), "调用")
    rel((560, b2), (560, t4), "调用")
    rel((525, t4 + 10), (560 + 10, b5 - 10), "计费", color=ORANGE, dash=True)
    rel((730, t4), (760 - 20, b6), "持久化")
    rel((300, b7 + 6), (480, t4 - 6), "«entity»", color=BLUE)
    rel((760, t5 + 10), (760, t8 - 10), "使用", color=ORANGE, dash=True)
    save(img, "fig4_3_类图.png")


# ---------------------------------------------------------------- 图4.4 界面线框图
def fig_wireframe():
    W, H = 1000, 700
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    text_c(d, (W / 2, 30), "主界面布局线框图（原型设计）", f(24, bold=True), fill=BLUE)

    d.rectangle((60, 65, 940, 660), outline=LINE, width=2)
    # 标题栏
    d.rectangle((60, 65, 940, 130), fill=BLUE)
    text_c(d, (250, 97), "停车管理系统", f(26, bold=True), fill="white")
    text_c(d, (830, 97), "操作员：×××   退出系统", f(18), fill="white")
    # 选项卡
    tabs = ["车辆进场", "车辆出场", "车位管理", "记录查询", "收入统计"]
    x = 60
    for i, t in enumerate(tabs):
        color = (255, 255, 255) if i == 0 else (230, 234, 240)
        d.rectangle((x, 130, x + 130, 170), fill=color, outline=BLUE)
        text_c(d, (x + 65, 150), t, f(18), fill=BLUE if i == 0 else GRAY)
        x += 130
    # 内容区
    d.rectangle((60, 170, 940, 615), fill=(247, 249, 252), outline=BLUE)
    text_c(d, (500, 215), "功能内容区（以“车辆进场登记”为例）", f(20, bold=True), fill=BLUE)
    # 表单
    labels = ["车牌号 *：", "车主姓名：", "联系电话：", "车辆类型：", "停放车位：", "入场时间："]
    y = 260
    for lb in labels:
        d.rectangle((250, y, 420, y + 40), outline=(180, 190, 200), fill="white")
        text_c(d, (335, y + 20), lb, f(17), fill=LINE)
        d.rectangle((440, y, 760, y + 40), outline=(120, 150, 190), fill=(245, 250, 255))
        y += 56
    d.rectangle((380, 600, 540, 640), fill=BLUE)
    text_c(d, (460, 620), "登记入场", f(18), fill="white")
    d.rectangle((560, 600, 700, 640), outline=GRAY, fill="white")
    text_c(d, (630, 620), "清空重填", f(18), fill=GRAY)
    # 状态栏
    d.rectangle((60, 615, 940, 660), fill=(236, 240, 245), outline=BLUE)
    text_c(d, (350, 637), "在场车辆：n 辆   空闲车位：n 个   占用车位：n 个", f(17), fill=GRAY)
    save(img, "fig4_4_界面线框图.png")


# ---------------------------------------------------------------- 图4.5 功能模块结构图
def fig_modules():
    W, H = 1080, 640
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    text_c(d, (W / 2, 34), "系统功能模块结构图", f(24, bold=True), fill=BLUE)

    root = (W / 2, 100)
    d.rounded_rectangle((root[0] - 150, root[1] - 28, root[0] + 150, root[1] + 28),
                        fill=BLUE, outline=BLUE, width=2)
    text_c(d, root, "停车管理系统", f(23, bold=True), fill="white")

    mids = [
        ("用户登录模块", 150),
        ("车辆进出管理模块", 375),
        ("车位管理模块", 660),
        ("查询统计模块", 905),
    ]
    for name, x in mids:
        d.rounded_rectangle((x - 110, 210, x + 110, 258), fill=BLUE_L, outline=BLUE, width=2)
        text_c(d, (x, 234), name, f(19, bold=True), fill=BLUE)
        d.line((root[0], root[1] + 28, root[0], 180), fill=LINE, width=2)
        d.line((150, 180, 905, 180), fill=LINE, width=2)
        d.line((x, 180, x, 210), fill=LINE, width=2)

    leaves = {
        150: ["账号密码验证", "角色权限判断"],
        375: ["进场登记", "出场计费结算"],
        660: ["车位查询", "车位新增/修改", "车位删除"],
        905: ["进出记录查询", "收入统计"],
    }
    for mx, (name, x) in zip(leaves, mids):
        y = 310
        for leaf in leaves[mx]:
            d.rounded_rectangle((x - 100, y, x + 100, y + 44), fill="white",
                                outline=GREEN, width=2)
            text_c(d, (x, y + 22), leaf, f(17), fill=(30, 100, 60))
            d.line((x, 258, x, y), fill=LINE, width=2)
            y += 74
    save(img, "fig4_5_功能模块结构图.png")


# ---------------------------------------------------------------- 图6.1 测试结果
def fig_test_report():
    path = os.path.join(os.path.dirname(OUT), "test-report.txt")
    with open(path, encoding="utf-8") as fp:
        lines = [ln.rstrip() for ln in fp if ln.strip() and "Thanks for using" not in ln]
    # 只保留关键段
    keep = []
    for ln in lines:
        keep.append(ln)
    W = 760
    line_h = 24
    H = 60 + line_h * len(keep) + 30
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    text_c(d, (W / 2, 28), "JUnit 5 测试运行结果（节选）", f(22, bold=True), fill=BLUE)
    font = f(15, mono=True)
    y = 58
    for ln in keep:
        color = GREEN if "successful" in ln or "✔" in ln else (
            (192, 57, 43) if "failed" in ln and not ln.strip().startswith("[         0") else LINE)
        d.text((30, y), ln, font=font, fill=color)
        y += line_h
    d.rounded_rectangle((10, 10, W - 10, H - 10), outline=BLUE, width=2)
    save(img, "fig6_1_测试运行结果.png")


if __name__ == "__main__":
    fig_business_flow()
    fig_usecase()
    fig_arch()
    fig_er()
    fig_class()
    fig_wireframe()
    fig_modules()
    fig_test_report()
    print("all figures done")
