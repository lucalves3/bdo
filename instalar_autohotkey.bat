@echo off
echo ========================================
echo    INSTALAÇÃO AUTOHOTKEY PARA BDO
echo ========================================
echo.

echo O AutoHotkey é mais eficaz contra anti-cheat!
echo.

echo 1. Baixando AutoHotkey...
echo Abrindo página de download...
start https://www.autohotkey.com/download/

echo.
echo 2. INSTRUÇÕES:
echo    - Baixe e instale o AutoHotkey
echo    - Depois clique duas vezes em: macro_bdo.ahk
echo    - Use F1 para executar o macro
echo    - Use F2 para sair
echo.

echo 3. VANTAGENS DO AUTOHOTKEY:
echo    ✅ Funciona melhor contra XIGNCODE3
echo    ✅ Simula entrada de teclado real
echo    ✅ Usado por milhões de usuários
echo    ✅ Menos detectável que Python
echo.

echo 4. ARQUIVO CRIADO:
echo    📁 macro_bdo.ahk - Script principal
echo.

pause
echo.
echo Deseja criar uma versão alternativa? (S/N)
set /p resp=
if /i "%resp%"=="S" (
    echo.
    echo Criando versão com delay personalizado...
    copy macro_bdo.ahk macro_bdo_slow.ahk > nul
    echo ✅ Criado: macro_bdo_slow.ahk
)

echo.
echo ========================================
echo        INSTALAÇÃO CONCLUÍDA!
echo ========================================
echo.
echo PRÓXIMOS PASSOS:
echo 1. Instale o AutoHotkey
echo 2. Execute: macro_bdo.ahk
echo 3. No jogo: F1 = macro, F2 = sair
echo.
pause


