@echo off
chcp 65001 >nul
cd /d %~dp0
if not exist out\com\parking\Main.class call build.bat
java -Dfile.encoding=UTF-8 -cp "out;lib\*" com.parking.Main
