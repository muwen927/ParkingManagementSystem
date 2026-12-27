@echo off
chcp 65001 >nul
cd /d %~dp0
if not exist out\com\parking\Main.class call build.bat
echo ===== 运行 JUnit 5 测试 =====
java -Dfile.encoding=UTF-8 -jar lib\junit-platform-console-standalone-1.8.1.jar ^
    --class-path "out;lib\mysql-connector-j-8.0.33.jar" ^
    --scan-class-path out ^
    --details=tree
