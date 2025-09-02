import keyboard
import time
import sys
import ctypes
from ctypes import wintypes, windll

print("========================================")
print("    MACRO BDO - ANTI-CHEAT BYPASS")
print("========================================")
print("Atalho: Shift + Z")
print("Para parar: Shift + X ou Ctrl + C")
print("🛡️ Usando métodos de baixo nível")
print("========================================")

# Definir constantes do Windows
VK_SHIFT = 0x10
VK_F = 0x46
VK_Q = 0x51
INPUT_KEYBOARD = 1
KEYEVENTF_KEYUP = 0x0002
KEYEVENTF_UNICODE = 0x0004

# Estruturas do Windows API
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

def send_key_low_level(vk_code, key_up=False):
    """Envia tecla usando SendInput (baixo nível)"""
    extra = ctypes.c_ulong(0)
    ii_ = INPUT()
    ii_.type = INPUT_KEYBOARD
    ii_.ki.wVk = vk_code
    ii_.ki.wScan = 0
    ii_.ki.dwFlags = KEYEVENTF_KEYUP if key_up else 0
    ii_.ki.time = 0
    ii_.ki.dwExtraInfo = ctypes.pointer(extra)
    windll.user32.SendInput(1, ctypes.byref(ii_), ctypes.sizeof(INPUT))

def send_key_hardware(vk_code, scan_code=0):
    """Envia tecla simulando hardware"""
    extra = ctypes.c_ulong(0)
    ii_ = INPUT()
    ii_.type = INPUT_KEYBOARD
    ii_.ki.wVk = 0  # Não usar VK quando usar scan code
    ii_.ki.wScan = scan_code if scan_code else windll.user32.MapVirtualKeyW(vk_code, 0)
    ii_.ki.dwFlags = 0x0008  # KEYEVENTF_SCANCODE
    ii_.ki.time = 0
    ii_.ki.dwExtraInfo = ctypes.pointer(extra)
    windll.user32.SendInput(1, ctypes.byref(ii_), ctypes.sizeof(INPUT))
    
    # Key up
    ii_.ki.dwFlags = 0x0008 | KEYEVENTF_KEYUP  # KEYEVENTF_SCANCODE | KEYEVENTF_KEYUP
    windll.user32.SendInput(1, ctypes.byref(ii_), ctypes.sizeof(INPUT))

def press_key_combination(key1_vk, key2_vk, hold_time=0.1):
    """Pressiona combinação de teclas"""
    send_key_low_level(key1_vk, False)  # Press key1
    time.sleep(0.01)
    send_key_low_level(key2_vk, False)  # Press key2
    time.sleep(hold_time)
    send_key_low_level(key2_vk, True)   # Release key2
    time.sleep(0.01)
    send_key_low_level(key1_vk, True)   # Release key1

def click_with_shift(duration=2.0):
    """Clique com shift pressionado"""
    try:
        send_key_low_level(VK_SHIFT, False)  # Press shift
        time.sleep(0.01)
        
        # Simular clique do mouse
        windll.user32.mouse_event(0x0002, 0, 0, 0, 0)  # MOUSEEVENTF_LEFTDOWN
        time.sleep(duration)
        windll.user32.mouse_event(0x0004, 0, 0, 0, 0)  # MOUSEEVENTF_LEFTUP
        
        time.sleep(0.01)
        send_key_low_level(VK_SHIFT, True)   # Release shift
    except Exception as e:
        print(f"Erro no clique: {e}")

def executar_macro_anti_cheat():
    try:
        print("🎮 Executando macro ANTI-CHEAT...")
        print("🔥 Certifique-se de que o jogo está em foco!")
        
        time.sleep(0.5)  # Aguarda meio segundo
        
        # 1. Shift + F
        print("1. Shift + F (SendInput)")
        press_key_combination(VK_SHIFT, VK_F)
        
        time.sleep(1)  # Espera 1 segundo
        
        # 2. Shift + Clique Esquerdo (2s)
        print("2. Shift + Clique Esquerdo (2s)")
        click_with_shift(2.0)
        
        # 3. Shift + Q (2s)
        print("3. Shift + Q (2s) - método hardware")
        send_key_low_level(VK_SHIFT, False)  # Press shift
        time.sleep(0.01)
        send_key_low_level(VK_Q, False)      # Press Q
        time.sleep(2.0)                      # Hold for 2 seconds
        send_key_low_level(VK_Q, True)       # Release Q
        time.sleep(0.01)
        send_key_low_level(VK_SHIFT, True)   # Release shift
        
        print("✅ Macro ANTI-CHEAT concluído!")
        
    except Exception as e:
        print(f"❌ Erro ao executar macro: {e}")

def executar_macro_hardware():
    try:
        print("🎮 Executando macro HARDWARE...")
        print("🔥 Método mais avançado!")
        
        time.sleep(0.5)
        
        # 1. Shift + F usando scan codes
        print("1. Shift + F (Hardware)")
        send_key_hardware(VK_SHIFT)
        time.sleep(0.01)
        send_key_hardware(VK_F)
        
        time.sleep(1)
        
        # 2. Shift + Clique
        print("2. Shift + Clique (Hardware)")
        click_with_shift(2.0)
        
        # 3. Shift + Q usando scan codes
        print("3. Shift + Q (Hardware)")
        send_key_hardware(VK_SHIFT)
        time.sleep(0.01)
        send_key_hardware(VK_Q)
        
        print("✅ Macro HARDWARE concluído!")
        
    except Exception as e:
        print(f"❌ Erro no macro hardware: {e}")

def parar_macro():
    print("\n🛑 Parando macro...")
    sys.exit(0)

# Configurar atalhos
keyboard.add_hotkey('shift+z', executar_macro_anti_cheat)
keyboard.add_hotkey('shift+c', executar_macro_hardware)  # Atalho alternativo
keyboard.add_hotkey('shift+x', parar_macro)

print("✅ Macro anti-cheat carregado!")
print("🎮 Atalhos:")
print("   Shift + Z = Macro SendInput (recomendado)")
print("   Shift + C = Macro Hardware (experimental)")
print("   Shift + X = Parar")
print("🛡️ Métodos de baixo nível para contornar anti-cheat")

try:
    keyboard.wait()
except KeyboardInterrupt:
    print("\n🛑 Macro interrompido")
    sys.exit(0)
