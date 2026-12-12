
@echo off
chcp 65001 >nul
title Запуск игры

cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" (
    echo ОШИБКА: Окружение не найдено.
    echo Сначала запустите setup.bat
    echo.
    pause
    exit /b 1
)

echo Запускаем игру...
echo.

".venv\Scripts\python.exe" main.py

if errorlevel 1 (
    echo.
    echo Игра завершилась с ошибкой.
    pause
)
