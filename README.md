# 停车管理系统

Java 程序设计课程设计（小组报告）配套系统，侯宇建小组。

## 1. 运行环境

| 项目 | 版本 |
| --- | --- |
| JDK | 19（JDK 8 及以上均可） |
| 数据库 | MySQL 8.0（utf8mb4） |
| 开发工具 | IntelliJ IDEA 2024.3 |
| 测试框架 | JUnit 5（junit-platform-console-standalone 1.8.1） |
| 界面技术 | Java Swing |

数据库驱动：`lib/mysql-connector-j-8.0.33.jar`

## 2. 数据库初始化

用管理员账号执行脚本（会自动重建 `parkingdb` 库）：

```bat
"C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe" -u root -p < sql\parkingdb.sql
```

连接账号：`root / 123456`（见 `src/com/parking/util/DBUtil.java`）。

## 3. 编译与运行

```bat
build.bat     :: 编译 src + test 到 out 目录
run.bat       :: 启动系统（先自动编译）
test.bat      :: 运行 JUnit 5 单元测试与集成测试
```

IDEA 中直接打开本目录即可（已配置 `ParkingManagementSystem.iml` 与库依赖），
运行 `com.parking.Main` 启动登录界面。

## 4. 默认账号

| 登录名 | 密码 | 姓名 | 角色 |
| --- | --- | --- | --- |
| houyj | 123456 | 侯宇建 | 管理员 |
| leijj | 123456 | 雷静静 | 操作员 |
| fuln | 123456 | 付拎娜 | 操作员 |
| zhujj | 123456 | 朱嘉骏 | 操作员 |
| zhuhp | 123456 | 朱海鹏 | 操作员 |

## 5. 计费规则

1. 停放 15 分钟（含）以内免费；
2. 不足 1 小时按 1 小时计；
3. 首小时小型车 3 元、大型车 6 元，超过 1 小时后每小时分别加收 2 元、4 元；
4. 每满 24 小时按封顶价计收（小型车 25 元、大型车 50 元）。

## 6. 工程结构

```
ParkingManagementSystem/
├─ src/com/parking/
│  ├─ Main.java            程序入口
│  ├─ entity/              实体类（用户、车位、记录、收费标准）
│  ├─ dao/                 数据访问层（JDBC）
│  ├─ service/             业务层（计费算法、校验器、进出场业务）
│  ├─ ui/                  Swing 界面（登录、主窗体、五个功能面板）
│  └─ tools/               截图工具
├─ test/com/parking/       JUnit 5 测试（单元 + 集成）
├─ sql/parkingdb.sql       数据库初始化脚本
├─ docs/screenshots/       系统界面截图
└─ lib/                    JDBC 驱动与 JUnit 运行器
```
