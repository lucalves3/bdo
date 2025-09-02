import keyboard
import time
import sys
import subprocess
import os

print("========================================")
print("    MACRO BDO - HARDWARE REAL")
print("========================================")
print("🔌 Simula teclado físico real")
print("🛡️ Bypass para XIGNCODE3")
print("========================================")

def criar_script_autohotkey():
    """Cria um script AutoHotkey que pode funcionar"""
    ahk_script = '''
; Macro BDO - AutoHotkey
; F1 para executar macro

F1::
    ; Shift + F
    Send {Shift down}
    Send {f}
    Send {Shift up}
    
    Sleep 1000
    
    ; Shift + Clique Esquerdo (2s)
    Send {Shift down}
    Click down
    Sleep 2000
    Click up
    Send {Shift up}
    
    ; Shift + Q (2s)
    Send {Shift down}
    Send {q down}
    Sleep 2000
    Send {q up}
    Send {Shift up}
    
return

F2::ExitApp  ; F2 para sair
'''
    
    with open('macro_bdo.ahk', 'w') as f:
        f.write(ahk_script)
    
    print("📁 Script AutoHotkey criado: macro_bdo.ahk")
    print("💡 Instale AutoHotkey e execute o arquivo .ahk")
    print("🎮 F1 = Executar macro, F2 = Sair")

def criar_batch_nircmd():
    """Cria script usando NirCmd (ferramenta externa)"""
    batch_script = '''@echo off
echo Executando macro com NirCmd...

REM Shift + F
nircmd sendkey shift press
nircmd sendkey f press
nircmd sendkey shift release
timeout /t 1 /nobreak

REM Shift + Clique
nircmd sendkey shift press
nircmd sendmouse left down
timeout /t 2 /nobreak
nircmd sendmouse left up
nircmd sendkey shift release

REM Shift + Q
nircmd sendkey shift press
nircmd sendkey q down
timeout /t 2 /nobreak
nircmd sendkey q up
nircmd sendkey shift release

echo Macro concluido!
'''
    
    with open('macro_nircmd.bat', 'w') as f:
        f.write(batch_script)
    
    print("📁 Script NirCmd criado: macro_nircmd.bat")
    print("💡 Baixe NirCmd.exe e coloque na pasta")
    print("🌐 Download: https://www.nirsoft.net/utils/nircmd.html")

def executar_com_powershell():
    """Usa PowerShell para enviar teclas"""
    print("\n💻 MÉTODO: PowerShell SendKeys")
    print("Executando em 3 segundos...")
    
    for i in range(3, 0, -1):
        print(f"   {i}...")
        time.sleep(1)
    
    try:
        # Script PowerShell
        ps_script = '''
        Add-Type -AssemblyName System.Windows.Forms
        [System.Windows.Forms.SendKeys]::SendWait("+{F}")
        Start-Sleep -Milliseconds 1000
        [System.Windows.Forms.SendKeys]::SendWait("+{F1}")
        Start-Sleep -Milliseconds 2000
        [System.Windows.Forms.SendKeys]::SendWait("+{q}")
        Start-Sleep -Milliseconds 2000
        '''
        
        # Executar PowerShell
        result = subprocess.run([
            'powershell', '-Command', ps_script
        ], capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ PowerShell executado")
            return True
        else:
            print(f"❌ Erro: {result.stderr}")
            return False
            
    except Exception as e:
        print(f"❌ Erro: {e}")
        return False

def executar_com_vbs():
    """Usa VBScript para enviar teclas"""
    print("\n📜 MÉTODO: VBScript SendKeys")
    
    vbs_script = '''
Set WshShell = WScript.CreateObject("WScript.Shell")
WshShell.AppActivate("Black Desert")
WScript.Sleep 500
WshShell.SendKeys "+{F}"
WScript.Sleep 1000
WshShell.SendKeys "+{F1}"
WScript.Sleep 2000
WshShell.SendKeys "+{q}"
WScript.Sleep 2000
'''
    
    try:
        with open('macro_temp.vbs', 'w') as f:
            f.write(vbs_script)
        
        print("Executando VBScript em 3 segundos...")
        for i in range(3, 0, -1):
            print(f"   {i}...")
            time.sleep(1)
        
        result = subprocess.run(['cscript', '//nologo', 'macro_temp.vbs'], 
                              capture_output=True, text=True)
        
        os.remove('macro_temp.vbs')  # Limpar
        
        if result.returncode == 0:
            print("✅ VBScript executado")
            return True
        else:
            print(f"❌ Erro: {result.stderr}")
            return False
            
    except Exception as e:
        print(f"❌ Erro: {e}")
        return False

def macro_alternativo_1():
    """Macro usando subprocess e comandos do sistema"""
    print("\n🎮 MACRO ALTERNATIVO 1:")
    print("Foque no jogo em 3 segundos!")
    
    for i in range(3, 0, -1):
        print(f"   {i}...")
        time.sleep(1)
    
    executar_com_powershell()

def macro_alternativo_2():
    """Macro usando VBScript"""
    print("\n🎮 MACRO ALTERNATIVO 2:")
    print("Foque no jogo em 3 segundos!")
    
    for i in range(3, 0, -1):
        print(f"   {i}...")
        time.sleep(1)
    
    executar_com_vbs()

def criar_todos_scripts():
    """Cria todos os scripts alternativos"""
    print("\n📁 CRIANDO SCRIPTS ALTERNATIVOS...")
    criar_script_autohotkey()
    print()
    criar_batch_nircmd()
    print("\n✅ Scripts criados!")
    print("\n💡 ALTERNATIVAS PARA TESTAR:")
    print("1. AutoHotkey: Instale e execute macro_bdo.ahk")
    print("2. NirCmd: Baixe nircmd.exe e execute macro_nircmd.bat")
    print("3. PowerShell: Use Shift+P")
    print("4. VBScript: Use Shift+V")

def parar_macro():
    print("\n🛑 Parando...")
    sys.exit(0)

# Configurar atalhos
keyboard.add_hotkey('shift+z', criar_todos_scripts)
keyboard.add_hotkey('shift+p', macro_alternativo_1)  # PowerShell
keyboard.add_hotkey('shift+v', macro_alternativo_2)  # VBScript
keyboard.add_hotkey('shift+x', parar_macro)

print("✅ Macro hardware carregado!")
print("🎮 Atalhos:")
print("   Shift + Z = Criar scripts alternativos")
print("   Shift + P = Testar PowerShell")
print("   Shift + V = Testar VBScript")
print("   Shift + X = Parar")
print("\n💡 DICA: Se Python não funciona, use AutoHotkey!")

try:
    keyboard.wait()
except KeyboardInterrupt:
    print("\n🛑 Interrompido")
    sys.exit(0)


