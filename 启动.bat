@echo off
cd /d "%~dp0"
echo 正在启动证件照工作室 Pro...
start /min python serve.py
timeout /t 2 /nobreak >nul
start http://localhost:8080/index.html
echo.
echo 已在浏览器中打开！
echo 关闭此窗口不会影响服务器运行
echo 要停止服务器请关闭 Python 窗口
timeout /t 3 >nul
