@echo off
echo ========================================
echo      INSTALADOR DE DEPENDENCIAS
echo           MACRO BDO
echo ========================================
echo.

echo Verificando se o Python esta instalado...

REM Tenta diferentes comandos do Python
py --version >nul 2>&1
if %errorlevel% equ 0 (
    set PYTHON_CMD=py
    goto :python_found
)

python --version >nul 2>&1
if %errorlevel% equ 0 (
    set PYTHON_CMD=python
    goto :python_found
)

python3 --version >nul 2>&1
if %errorlevel% equ 0 (
    set PYTHON_CMD=python3
    goto :python_found
)

echo.
echo [ERRO] Python nao encontrado!
echo.
echo Opcoes para resolver:
echo 1. Reinicie o PowerShell e tente novamente
echo 2. Instale Python pela Microsoft Store
echo 3. Reinstale Python de python.org marcando "Add to PATH"
echo.
pause
exit /b 1

:python_found

echo Python encontrado! Versao:
%PYTHON_CMD% --version
echo.

echo Instalando dependencias...
echo.
%PYTHON_CMD% -m pip install --upgrade pip
if %errorlevel% neq 0 (
    echo [ERRO] Falha ao atualizar pip
    pause
    exit /b 1
)

%PYTHON_CMD% -m pip install keyboard pyautogui
if %errorlevel% neq 0 (
    echo [ERRO] Falha ao instalar dependencias
    echo.
    echo Tentando instalacao alternativa...
    %PYTHON_CMD% -m pip install --user keyboard pyautogui
    if %errorlevel% neq 0 (
        echo [ERRO] Falha na instalacao alternativa
        pause
        exit /b 1
    )
)

echo.
echo ========================================
echo    INSTALACAO CONCLUIDA COM SUCESSO!
echo ========================================
echo.
echo Para executar o macro:
echo   %PYTHON_CMD% macro.py
echo   OU clique duas vezes em: executar_macro.bat
echo.
echo Atalhos do macro:
echo   Shift + Z  (ativar macro)
echo   Shift + X  (parar macro)
echo   Ctrl + C   (parar no terminal)
echo.
pause
