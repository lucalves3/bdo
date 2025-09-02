import keyboard
import pyautogui
import time
import sys
import ctypes
from ctypes import wintypes, windll

print("========================================")
print("    TESTADOR DE MÉTODOS - BDO")
print("========================================")
print("🎯 Vamos descobrir qual método funciona!")
print("========================================")

def metodo_1_keyboard():
    """Método original - keyboard library"""
    print("\n🧪 MÉTODO 1: keyboard library")
    print("Executando em 3 segundos... FOQUE NO JOGO!")
    for i in range(3, 0, -1):
        print(f"   {i}...")
        time.sleep(1)
    
    try:
        keyboard.press_and_release('f')
        print("✅ keyboard.press_and_release('f') executado")
        return True
    except Exception as e:
        print(f"❌ Erro: {e}")
        return False

def metodo_2_pyautogui():
    """Método 2 - pyautogui"""
    print("\n🧪 MÉTODO 2: pyautogui")
    print("Executando em 3 segundos... FOQUE NO JOGO!")
    for i in range(3, 0, -1):
        print(f"   {i}...")
        time.sleep(1)
    
    try:
        pyautogui.press('f')
        print("✅ pyautogui.press('f') executado")
        return True
    except Exception as e:
        print(f"❌ Erro: {e}")
        return False

def metodo_3_keybd_event():
    """Método 3 - keybd_event (Windows API)"""
    print("\n🧪 MÉTODO 3: keybd_event")
    print("Executando em 3 segundos... FOQUE NO JOGO!")
    for i in range(3, 0, -1):
        print(f"   {i}...")
        time.sleep(1)
    
    try:
        user32 = ctypes.windll.user32
        user32.keybd_event(0x46, 0, 0, 0)  # F down
        time.sleep(0.1)
        user32.keybd_event(0x46, 0, 2, 0)  # F up
        print("✅ keybd_event executado")
        return True
    except Exception as e:
        print(f"❌ Erro: {e}")
        return False

def metodo_4_sendinput():
    """Método 4 - SendInput (recomendado)"""
    print("\n🧪 MÉTODO 4: SendInput")
    print("Executando em 3 segundos... FOQUE NO JOGO!")
    for i in range(3, 0, -1):
        print(f"   {i}...")
        time.sleep(1)
    
    try:
        # Estruturas
        class KEYBDINPUT(ctypes.Structure):
            _fields_ = [("wVk", wintypes.WORD),
                        ("wScan", wintypes.WORD),
                        ("dwFlags", wintypes.DWORD),
                        ("time", wintypes.DWORD),
                        ("dwExtraInfo", ctypes.POINTER(ctypes.c_ulong))]
        
        class INPUT(ctypes.Structure):
            class _INPUT(ctypes.Union):
                _fields_ = [("ki", KEYBDINPUT)]
            _anonymous_ = ("_input",)
            _fields_ = [("type", wintypes.DWORD),
                        ("_input", _INPUT)]
        
        def send_key(vk_code, key_up=False):
            extra = ctypes.c_ulong(0)
            ii_ = INPUT()
            ii_.type = 1  # INPUT_KEYBOARD
            ii_.ki.wVk = vk_code
            ii_.ki.wScan = 0
            ii_.ki.dwFlags = 2 if key_up else 0  # KEYEVENTF_KEYUP
            ii_.ki.time = 0
            ii_.ki.dwExtraInfo = ctypes.pointer(extra)
            windll.user32.SendInput(1, ctypes.byref(ii_), ctypes.sizeof(INPUT))
        
        send_key(0x46, False)  # F down
        time.sleep(0.1)
        send_key(0x46, True)   # F up
        print("✅ SendInput executado")
        return True
    except Exception as e:
        print(f"❌ Erro: {e}")
        return False

def metodo_5_scancode():
    """Método 5 - SendInput com scan code"""
    print("\n🧪 MÉTODO 5: SendInput + Scan Code")
    print("Executando em 3 segundos... FOQUE NO JOGO!")
    for i in range(3, 0, -1):
        print(f"   {i}...")
        time.sleep(1)
    
    try:
        class KEYBDINPUT(ctypes.Structure):
            _fields_ = [("wVk", wintypes.WORD),
                        ("wScan", wintypes.WORD),
                        ("dwFlags", wintypes.DWORD),
                        ("time", wintypes.DWORD),
                        ("dwExtraInfo", ctypes.POINTER(ctypes.c_ulong))]
        
        class INPUT(ctypes.Structure):
            class _INPUT(ctypes.Union):
                _fields_ = [("ki", KEYBDINPUT)]
            _anonymous_ = ("_input",)
            _fields_ = [("type", wintypes.DWORD),
                        ("_input", _INPUT)]
        
        def send_scancode(scan_code, key_up=False):
            extra = ctypes.c_ulong(0)
            ii_ = INPUT()
            ii_.type = 1  # INPUT_KEYBOARD
            ii_.ki.wVk = 0  # Não usar VK
            ii_.ki.wScan = scan_code
            ii_.ki.dwFlags = 0x0008  # KEYEVENTF_SCANCODE
            if key_up:
                ii_.ki.dwFlags |= 2  # KEYEVENTF_KEYUP
            ii_.ki.time = 0
            ii_.ki.dwExtraInfo = ctypes.pointer(extra)
            windll.user32.SendInput(1, ctypes.byref(ii_), ctypes.sizeof(INPUT))
        
        # F = scan code 0x21
        scan_f = windll.user32.MapVirtualKeyW(0x46, 0)
        send_scancode(scan_f, False)  # F down
        time.sleep(0.1)
        send_scancode(scan_f, True)   # F up
        print("✅ SendInput + Scan Code executado")
        return True
    except Exception as e:
        print(f"❌ Erro: {e}")
        return False

def teste_todos():
    """Executa todos os métodos sequencialmente"""
    resultados = {}
    
    resultados['keyboard'] = metodo_1_keyboard()
    time.sleep(2)
    
    resultados['pyautogui'] = metodo_2_pyautogui()
    time.sleep(2)
    
    resultados['keybd_event'] = metodo_3_keybd_event()
    time.sleep(2)
    
    resultados['sendinput'] = metodo_4_sendinput()
    time.sleep(2)
    
    resultados['scancode'] = metodo_5_scancode()
    
    print("\n" + "="*50)
    print("📊 RESULTADOS DOS TESTES:")
    print("="*50)
    for metodo, sucesso in resultados.items():
        status = "✅ EXECUTADO" if sucesso else "❌ FALHOU"
        print(f"{metodo:15} : {status}")
    
    print("\n💡 INTERPRETAÇÃO:")
    print("- Se TODOS executaram = Anti-cheat está bloqueando")
    print("- Se ALGUNS falharam = Problema de permissão/código")
    print("- Teste no JOGO para ver se as teclas chegaram!")
    
    return resultados

def menu():
    while True:
        print("\n" + "="*40)
        print("MENU DE TESTES:")
        print("1. Método 1: keyboard library")
        print("2. Método 2: pyautogui")
        print("3. Método 3: keybd_event")
        print("4. Método 4: SendInput")
        print("5. Método 5: SendInput + Scan Code")
        print("6. 🚀 TESTAR TODOS")
        print("0. Sair")
        print("="*40)
        
        try:
            escolha = input("Escolha (0-6): ").strip()
            
            if escolha == '1':
                metodo_1_keyboard()
            elif escolha == '2':
                metodo_2_pyautogui()
            elif escolha == '3':
                metodo_3_keybd_event()
            elif escolha == '4':
                metodo_4_sendinput()
            elif escolha == '5':
                metodo_5_scancode()
            elif escolha == '6':
                teste_todos()
            elif escolha == '0':
                print("Saindo...")
                break
            else:
                print("❌ Opção inválida!")
                
        except KeyboardInterrupt:
            print("\nSaindo...")
            break

if __name__ == "__main__":
    try:
        is_admin = ctypes.windll.shell32.IsUserAnAdmin()
        print(f"🔒 Admin: {'✅ SIM' if is_admin else '❌ NÃO'}")
        if not is_admin:
            print("💡 Execute como admin se der problema")
        print()
        menu()
    except Exception as e:
        print(f"Erro: {e}")
        input("Pressione Enter...")


