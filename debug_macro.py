import keyboard
import pyautogui
import time
import sys
import ctypes
from ctypes import wintypes
import win32gui
import win32process
import psutil

print("========================================")
print("      DIAGNÓSTICO MACRO BDO")
print("========================================")

def verificar_permissoes():
    print("\n🔍 VERIFICANDO PERMISSÕES:")
    try:
        is_admin = ctypes.windll.shell32.IsUserAnAdmin()
        print(f"   Executando como Admin: {'✅ SIM' if is_admin else '❌ NÃO'}")
        return is_admin
    except:
        print("   ❌ Erro ao verificar permissões")
        return False

def verificar_bdo_rodando():
    print("\n🎮 VERIFICANDO BDO:")
    processos_bdo = []
    
    for proc in psutil.process_iter(['pid', 'name', 'exe']):
        try:
            nome = proc.info['name'].lower()
            if any(x in nome for x in ['blackdesert', 'bdo', 'pearl', 'coherentui']):
                processos_bdo.append(proc.info)
                print(f"   ✅ Encontrado: {proc.info['name']} (PID: {proc.info['pid']})")
        except:
            pass
    
    if not processos_bdo:
        print("   ❌ BDO não encontrado em execução")
    
    return processos_bdo

def verificar_janela_ativa():
    print("\n🪟 VERIFICANDO JANELA ATIVA:")
    try:
        hwnd = win32gui.GetForegroundWindow()
        titulo = win32gui.GetWindowText(hwnd)
        print(f"   Janela ativa: {titulo}")
        
        if 'black desert' in titulo.lower() or 'bdo' in titulo.lower():
            print("   ✅ BDO está em foco")
            return True
        else:
            print("   ⚠️  BDO não está em foco")
            return False
    except Exception as e:
        print(f"   ❌ Erro: {e}")
        return False

def teste_tecla_simples():
    print("\n🧪 TESTE DE TECLA SIMPLES:")
    print("   Em 3 segundos vou pressionar 'F'...")
    print("   Coloque o foco no jogo AGORA!")
    
    for i in range(3, 0, -1):
        print(f"   {i}...")
        time.sleep(1)
    
    try:
        # Método 1: keyboard
        print("   Testando com keyboard.press_and_release...")
        keyboard.press_and_release('f')
        time.sleep(0.5)
        
        # Método 2: pyautogui
        print("   Testando com pyautogui.press...")
        pyautogui.press('f')
        time.sleep(0.5)
        
        # Método 3: Windows API
        print("   Testando com Windows API...")
        user32 = ctypes.windll.user32
        # VK_F = 0x46
        user32.keybd_event(0x46, 0, 0, 0)  # Press F
        time.sleep(0.1)
        user32.keybd_event(0x46, 0, 2, 0)  # Release F
        
        print("   ✅ Testes concluídos!")
        
    except Exception as e:
        print(f"   ❌ Erro nos testes: {e}")

def verificar_anticheat():
    print("\n🛡️ VERIFICANDO SISTEMAS ANTI-CHEAT:")
    processos_suspeitos = [
        'xigncode', 'wellbia', 'gameguard', 'battleye', 
        'easyanticheat', 'vanguard', 'nprotect'
    ]
    
    encontrados = []
    for proc in psutil.process_iter(['name']):
        try:
            nome = proc.info['name'].lower()
            for suspeito in processos_suspeitos:
                if suspeito in nome:
                    encontrados.append(proc.info['name'])
        except:
            pass
    
    if encontrados:
        print("   ⚠️  Sistemas anti-cheat detectados:")
        for item in encontrados:
            print(f"      - {item}")
        print("   💡 Estes podem bloquear automação de teclas")
    else:
        print("   ✅ Nenhum anti-cheat óbvio detectado")

def menu_interativo():
    while True:
        print("\n" + "="*50)
        print("MENU DE DIAGNÓSTICO:")
        print("1. Verificar todas as condições")
        print("2. Teste de tecla simples")
        print("3. Verificar BDO rodando")
        print("4. Verificar janela ativa")
        print("5. Verificar anti-cheat")
        print("6. Teste avançado de teclas")
        print("0. Sair")
        print("="*50)
        
        escolha = input("Escolha uma opção: ").strip()
        
        if escolha == '1':
            verificar_permissoes()
            verificar_bdo_rodando()
            verificar_janela_ativa()
            verificar_anticheat()
        elif escolha == '2':
            teste_tecla_simples()
        elif escolha == '3':
            verificar_bdo_rodando()
        elif escolha == '4':
            verificar_janela_ativa()
        elif escolha == '5':
            verificar_anticheat()
        elif escolha == '6':
            teste_avancado()
        elif escolha == '0':
            print("Saindo...")
            break
        else:
            print("Opção inválida!")

def teste_avancado():
    print("\n🔬 TESTE AVANÇADO DE MÉTODOS:")
    print("Testando diferentes formas de enviar teclas...")
    
    for i in range(3, 0, -1):
        print(f"Iniciando em {i}s... (foque no jogo!)")
        time.sleep(1)
    
    # Método 1: SendInput (Windows API)
    print("1. Testando SendInput...")
    try:
        import ctypes
        from ctypes import wintypes, windll
        
        # Definir estruturas
        class INPUT(ctypes.Structure):
            _fields_ = [("type", wintypes.DWORD),
                       ("ki", wintypes.DWORD * 6)]
        
        def press_key(key_code):
            inputs = INPUT * 2
            inputs = inputs()
            
            # Key down
            inputs[0].type = 1  # INPUT_KEYBOARD
            inputs[0].ki[0] = key_code  # wVk
            inputs[0].ki[1] = 0  # wScan
            inputs[0].ki[2] = 0  # dwFlags
            
            # Key up
            inputs[1].type = 1  # INPUT_KEYBOARD
            inputs[1].ki[0] = key_code  # wVk
            inputs[1].ki[1] = 0  # wScan
            inputs[1].ki[2] = 2  # KEYEVENTF_KEYUP
            
            windll.user32.SendInput(2, inputs, ctypes.sizeof(INPUT))
        
        press_key(0x46)  # F key
        print("   ✅ SendInput executado")
        time.sleep(1)
        
    except Exception as e:
        print(f"   ❌ SendInput falhou: {e}")
    
    # Método 2: PostMessage
    print("2. Testando PostMessage...")
    try:
        hwnd = win32gui.GetForegroundWindow()
        win32gui.PostMessage(hwnd, 0x0100, 0x46, 0)  # WM_KEYDOWN
        time.sleep(0.1)
        win32gui.PostMessage(hwnd, 0x0101, 0x46, 0)  # WM_KEYUP
        print("   ✅ PostMessage executado")
        time.sleep(1)
    except Exception as e:
        print(f"   ❌ PostMessage falhou: {e}")

if __name__ == "__main__":
    try:
        verificar_permissoes()
        menu_interativo()
    except KeyboardInterrupt:
        print("\nDiagnóstico interrompido pelo usuário")
    except Exception as e:
        print(f"Erro no diagnóstico: {e}")
        input("Pressione Enter para sair...")


