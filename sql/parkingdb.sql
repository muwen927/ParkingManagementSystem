-- =============================================================
-- 停车管理系统 数据库初始化脚本
-- 数据库：parkingdb  字符集：utf8mb4
-- 作者：侯宇建小组
-- =============================================================
DROP DATABASE IF EXISTS parkingdb;
CREATE DATABASE parkingdb DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
USE parkingdb;

-- 1. 系统用户表
CREATE TABLE sys_user (
    id          INT PRIMARY KEY AUTO_INCREMENT COMMENT '用户编号',
    username    VARCHAR(32)  NOT NULL UNIQUE COMMENT '登录名',
    password    VARCHAR(64)  NOT NULL COMMENT '登录密码',
    real_name   VARCHAR(32)  NOT NULL COMMENT '真实姓名',
    role        VARCHAR(16)  NOT NULL COMMENT '角色：管理员/操作员',
    create_time DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间'
) ENGINE = InnoDB COMMENT ='系统用户表';

-- 2. 车位信息表
CREATE TABLE parking_space (
    id         INT PRIMARY KEY AUTO_INCREMENT COMMENT '车位编号',
    space_no   VARCHAR(16) NOT NULL UNIQUE COMMENT '车位号',
    area       VARCHAR(32) NOT NULL COMMENT '所在区域',
    space_type VARCHAR(16) NOT NULL COMMENT '车位类型：普通/充电/无障碍',
    status     VARCHAR(8)  NOT NULL DEFAULT '空闲' COMMENT '状态：空闲/占用/禁用'
) ENGINE = InnoDB COMMENT ='车位信息表';

-- 3. 收费标准表
CREATE TABLE fee_rule (
    id           INT PRIMARY KEY AUTO_INCREMENT COMMENT '规则编号',
    vehicle_type VARCHAR(16)   NOT NULL COMMENT '车辆类型：小型车/大型车',
    first_hour   DECIMAL(8, 2) NOT NULL COMMENT '首小时收费/元',
    per_hour     DECIMAL(8, 2) NOT NULL COMMENT '续时每小时收费/元',
    daily_cap    DECIMAL(8, 2) NOT NULL COMMENT '每24小时封顶/元'
) ENGINE = InnoDB COMMENT ='收费标准表';

-- 4. 车辆进出记录表
CREATE TABLE vehicle_record (
    id           INT PRIMARY KEY AUTO_INCREMENT COMMENT '记录编号',
    plate_no     VARCHAR(16)   NOT NULL COMMENT '车牌号',
    space_no     VARCHAR(16)   NOT NULL COMMENT '停放车位号',
    driver_name  VARCHAR(32)    COMMENT '车主姓名',
    phone        VARCHAR(20)    COMMENT '联系电话',
    vehicle_type VARCHAR(16)   NOT NULL COMMENT '车辆类型',
    in_time      DATETIME      NOT NULL COMMENT '入场时间',
    out_time     DATETIME      COMMENT '出场时间',
    fee          DECIMAL(8, 2) COMMENT '停放费用/元',
    pay_method   VARCHAR(16)   COMMENT '支付方式：现金/微信/支付宝',
    status       VARCHAR(8)    NOT NULL DEFAULT '在场' COMMENT '状态：在场/已出场',
    KEY idx_plate (plate_no),
    KEY idx_in_time (in_time)
) ENGINE = InnoDB COMMENT ='车辆进出记录表';

-- ============ 初始数据 ============
INSERT INTO sys_user (username, password, real_name, role) VALUES
('houyj',  '123456', '侯宇建', '管理员'),
('leijj',  '123456', '雷静静', '操作员'),
('fuln',   '123456', '付拎娜', '操作员'),
('zhujj',  '123456', '朱嘉骏', '操作员'),
('zhuhp',  '123456', '朱海鹏', '操作员');

INSERT INTO parking_space (space_no, area, space_type, status) VALUES
('A-01','A区','普通车位','空闲'), ('A-02','A区','普通车位','占用'),
('A-03','A区','普通车位','空闲'), ('A-04','A区','普通车位','空闲'),
('A-05','A区','普通车位','占用'), ('A-06','A区','普通车位','空闲'),
('A-07','A区','普通车位','空闲'), ('A-08','A区','普通车位','空闲'),
('A-09','A区','普通车位','禁用'), ('A-10','A区','普通车位','空闲'),
('A-11','A区','普通车位','空闲'), ('A-12','A区','普通车位','空闲'),
('B-01','B区','充电车位','占用'), ('B-02','B区','充电车位','空闲'),
('B-03','B区','充电车位','空闲'), ('B-04','B区','充电车位','空闲'),
('B-05','B区','充电车位','空闲'), ('B-06','B区','充电车位','空闲'),
('B-07','B区','充电车位','空闲'), ('B-08','B区','充电车位','空闲'),
('C-01','C区','无障碍车位','空闲'), ('C-02','C区','无障碍车位','空闲'),
('C-03','C区','无障碍车位','空闲'), ('C-04','C区','无障碍车位','空闲');

INSERT INTO fee_rule (vehicle_type, first_hour, per_hour, daily_cap) VALUES
('小型车', 3.00, 2.00, 25.00),
('大型车', 6.00, 4.00, 50.00);

-- 在场车辆 3 辆（入场时间相对当前时间，便于演示）
INSERT INTO vehicle_record (plate_no, space_no, driver_name, phone, vehicle_type, in_time, status) VALUES
('陕A12345','A-02','王强','13809123456','小型车', DATE_SUB(NOW(), INTERVAL 2 HOUR), '在场'),
('陕BK6789','B-01','李伟','13909234567','大型车', DATE_SUB(NOW(), INTERVAL 1 HOUR), '在场'),
('陕A88888','A-05','赵敏','13709345678','小型车', DATE_SUB(NOW(), INTERVAL 30 MINUTE), '在场');

-- 已出场历史记录 6 条
INSERT INTO vehicle_record (plate_no, space_no, driver_name, phone, vehicle_type, in_time, out_time, fee, pay_method, status) VALUES
('陕A11111','A-01','张三','13609456789','小型车', DATE_SUB(NOW(), INTERVAL 9 HOUR), DATE_SUB(NOW(), INTERVAL 6 HOUR), 9.00,  '微信',   '已出场'),
('陕A22222','A-03','刘洋','13509567890','小型车', DATE_SUB(NOW(), INTERVAL 30 HOUR), DATE_SUB(NOW(), INTERVAL 6 HOUR), 25.00, '支付宝', '已出场'),
('陕B33333','B-02','陈晨','13409678901','大型车', DATE_SUB(NOW(), INTERVAL 5 HOUR), DATE_SUB(NOW(), INTERVAL 2 HOUR), 18.00, '现金',   '已出场'),
('陕A44444','A-04','杨帆','13309789012','小型车', DATE_SUB(NOW(), INTERVAL 3 HOUR), DATE_SUB(NOW(), INTERVAL 1 HOUR), 5.00,  '微信',   '已出场'),
('陕C55555','C-01','周杰','13209890123','小型车', DATE_SUB(NOW(), INTERVAL 50 HOUR), DATE_SUB(NOW(), INTERVAL 2 HOUR), 50.00, '支付宝', '已出场'),
('陕A66666','A-06','吴娜','13109901234','小型车', DATE_SUB(NOW(), INTERVAL 7 HOUR), DATE_SUB(NOW(), INTERVAL 4 HOUR), 11.00, '现金',   '已出场');
