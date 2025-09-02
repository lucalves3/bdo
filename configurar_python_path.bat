@echo off
echo ========================================
echo    CONFIGURANDO PYTHON NO PATH
echo ========================================
echo.

echo Adicionando Python ao PATH do sistema...
echo.

REM Adiciona o Python ao PATH do usuário atual
setx PATH "%PATH%;C:\Users\Lucas\AppData\Local\Programs\Python\Python313;C:\Users\Lucas\AppData\Local\Programs\Python\Python313\Scripts"

echo.
echo ========================================
echo     CONFIGURACAO CONCLUIDA!
echo ========================================
echo.
echo IMPORTANTE: 
echo 1. Feche TODOS os terminais/PowerShell abertos
echo 2. Abra um NOVO PowerShell
echo 3. Agora voce pode usar apenas: python macro.py
echo.
echo Testando em uma nova janela...
pause
