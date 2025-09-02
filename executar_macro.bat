@echo off
echo ========================================
echo           MACRO BDO
echo ========================================
echo.
echo Verificando Python...

REM Tenta encontrar o comando Python correto
py --version >nul 2>&1
if %errorlevel% equ 0 (
    set PYTHON_CMD=py
    goto :python_ok
)

python --version >nul 2>&1
if %errorlevel% equ 0 (
    set PYTHON_CMD=python
    goto :python_ok
)

python3 --version >nul 2>&1
if %errorlevel% equ 0 (
    set PYTHON_CMD=python3
    goto :python_ok
)

echo [ERRO] Python nao encontrado!
echo Execute primeiro: instalar_dependencias.bat
pause
exit /b 1

:python_ok

echo Iniciando macro...
echo.
echo INSTRUCOES:
echo - Atalho para ativar: Shift + Z
echo - Para parar: Shift + X ou Ctrl + C nesta janela
echo.
echo O macro executara:
echo 1. Shift + F
echo 2. Aguarda 1 segundo
echo 3. Shift + Clique Esquerdo (2s)
echo 4. Shift + Q (2s)
echo.
echo Pressione qualquer tecla para iniciar...
pause >nul

python macro.py
