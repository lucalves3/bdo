@echo off
echo ========================================
echo    CRIANDO EXECUTAVEIS DO MACRO BDO
echo ========================================
echo.

echo Criando executavel simples...
.\python.bat -m PyInstaller --onefile --console --name "MacroBDO_Simples" --clean macro_simples.py

echo.
echo Criando executavel completo...
.\python.bat -m PyInstaller --onefile --console --name "MacroBDO_Completo" --clean macro.py

echo.
echo Criando executavel sem console (oculto)...
.\python.bat -m PyInstaller --onefile --windowed --name "MacroBDO_Oculto" --clean macro_simples.py

echo.
echo ========================================
echo       EXECUTAVEIS CRIADOS!
echo ========================================
echo.
echo Arquivos criados na pasta 'dist':
echo - MacroBDO_Simples.exe   (com console)
echo - MacroBDO_Completo.exe  (versao completa)
echo - MacroBDO_Oculto.exe    (sem janela)
echo.
echo Para usar: Execute qualquer .exe e use Shift+Z
pause


