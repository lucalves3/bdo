@echo off
echo ========================================
echo   INSTALANDO OPENCV PARA AUTO-TARGETING
echo ========================================
echo.

echo Verificando Python...
.\python.bat --version
if %errorlevel% neq 0 (
    echo ❌ Python não encontrado!
    pause
    exit /b 1
)

echo.
echo Instalando OpenCV...
.\python.bat -m pip install opencv-python

echo.
echo Instalando dependências adicionais...
.\python.bat -m pip install numpy pillow

echo.
echo ========================================
echo      INSTALAÇÃO CONCLUÍDA!
echo ========================================
echo.
echo PRÓXIMOS PASSOS:
echo 1. Execute: macro_com_targeting.py
echo 2. Use Shift+5 para testar detecção
echo 3. Use Shift+4 para ativar/desativar targeting
echo.
echo ARQUIVOS CRIADOS:
echo • detector_barras_vida.py (teste standalone)
echo • macro_com_targeting.py (macro completo)
echo.
pause


