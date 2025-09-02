@echo off
echo ========================================
echo     MACRO GUARDIAN BDO - LAUNCHER
echo ========================================
echo.

echo Verificando se esta executando como administrador...
net session >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo 🔒 EXECUTANDO COMO ADMINISTRADOR...
    echo.
    
    REM Relança o script como administrador
    powershell -Command "Start-Process '%~dp0dist\MacroGuardianBDO.exe' -Verb RunAs"
    echo ✅ Macro Guardian iniciado como administrador!
    echo.
    pause
    exit /b
)

echo ✅ Ja executando como administrador
echo.
echo Iniciando Macro Guardian BDO...
echo.

cd /d "%~dp0"
dist\MacroGuardianBDO.exe

pause


