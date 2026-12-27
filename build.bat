@echo off
chcp 65001 >nul
cd /d %~dp0
echo ===== 正在编译停车管理系统 =====
if exist out rmdir /s /q out
mkdir out
dir /s /b src\*.java test\*.java > sources.txt
javac -encoding UTF-8 -cp "lib\*" -d out @sources.txt
del sources.txt
if %errorlevel% neq 0 (
    echo 编译失败！
    exit /b 1
)
echo 编译成功，输出目录：out
