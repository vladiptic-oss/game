
@echo off
setlocal
chcp 65001 >nul
title Настройка игрового проекта

cd /d "%~dp0"

echo ========================================
echo   Настройка игрового проекта
echo ========================================
echo.

REM 1. Проверяем Python 3.12
py -3.12 --version >nul 2>&1
if not errorlevel 1 goto CREATE_VENV

echo Python 3.12 не найден.
echo Скачиваем официальный установщик...

set "INSTALLER=%TEMP%\python-3.12.10-amd64.exe"
set "PY_URL=https://www.python.org/ftp/python/3.12.10/python-3.12.10-amd64.exe"

powershell -NoProfile -ExecutionPolicy Bypass -Command ^
  "Invoke-WebRequest -Uri '%PY_URL%' -OutFile '%INSTALLER%'"

if errorlevel 1 goto DOWNLOAD_ERROR

echo Устанавливаем Python для текущего пользователя...
"%INSTALLER%" /quiet InstallAllUsers=0 PrependPath=0 Include_launcher=1 Include_pip=1

if errorlevel 1 goto INSTALL_ERROR

REM 2. Проверяем установку
py -3.12 --version >nul 2>&1
if errorlevel 1 goto PYTHON_ERROR

:CREATE_VENV
echo.
echo Создаём виртуальное окружение...

if exist ".venv\Scripts\python.exe" (
    .venv\Scripts\python.exe --version >nul 2>&1
    if errorlevel 1 rmdir /s /q ".venv"
)

if not exist ".venv\Scripts\python.exe" (
    py -3.12 -m venv .venv
    if errorlevel 1 goto VENV_ERROR
)

REM 3. Устанавливаем pygame
echo.
echo Устанавливаем pygame...
".venv\Scripts\python.exe" -m pip install pygame
if errorlevel 1 goto PYGAME_ERROR

REM 4. Проверяем результат
echo.
".venv\Scripts\python.exe" -c "import pygame; print('Pygame:', pygame.version.ver)"
if errorlevel 1 goto CHECK_ERROR

echo.
echo ========================================
echo   Настройка успешно завершена!
echo   Теперь запустите run.bat
echo ========================================
echo.
pause
exit /b 0

:DOWNLOAD_ERROR
echo ОШИБКА: Не удалось скачать Python.
goto FAILED

:INSTALL_ERROR
echo ОШИБКА: Не удалось установить Python.
goto FAILED

:PYTHON_ERROR
echo ОШИБКА: Python 3.12 не найден после установки.
goto FAILED

:VENV_ERROR
echo ОШИБКА: Не удалось создать виртуальное окружение.
goto FAILED

:PYGAME_ERROR
echo ОШИБКА: Не удалось установить pygame.
goto FAILED

:CHECK_ERROR
echo ОШИБКА: pygame не прошёл проверку импорта.
goto FAILED

:FAILED
echo.
echo Проверьте подключение к интернету и повторите попытку.
echo Если ошибка повторяется, обратитесь к преподавателю.
echo.
pause
exit /b 1
