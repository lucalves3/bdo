import keyboard
import time
import sys
import ctypes
from ctypes import wintypes, windll, Structure, Union, c_long, byref

print("========================================")
print("  MACRO BDO - NÍVEL DRIVER/HARDWARE")
print("========================================")
print("🚨 VERSÃO EXPERIMENTAL")
print("🛡️ Bypass avançado para XIGNCODE3")
print("========================================")

# Constantes avançadas
MAPVK_VK_TO_VSC = 0
KEYEVENTF_EXTENDEDKEY = 0x0001
KEYEVENTF_KEYUP = 0x0002
KEYEVENTF_UNICODE = 0x0004
KEYEVENTF_SCANCODE = 0x0008

VK_LSHIFT = 0xA0
VK_RSHIFT = 0xA1
VK_F = 0x46
VK_Q = 0x51

class HARDWAREINPUT(Structure):
    _fields_ = [("uMsg", wintypes.DWORD),
                ("wParamL", wintypes.WORD),
                ("wParamH", wintypes.WORD)]

class KEYBDINPUT(Structure):
    _fields_ = [("wVk", wintypes.WORD),
                ("wScan", wintypes.WORD),
                ("dwFlags", wintypes.DWORD),
                ("time", wintypes.DWORD),
                ("dwExtraInfo", ctypes.POINTER(ctypes.c_ulong))]

class MOUSEINPUT(Structure):
    _fields_ = [("dx", c_long),
                ("dy", c_long),
                ("mouseData", wintypes.DWORD),
                ("dwFlags", wintypes.DWORD),
                ("time", wintypes.DWORD),
                ("dwExtraInfo", ctypes.POINTER(ctypes.c_ulong))]

class INPUT(Structure):
    class _INPUT(Union):
        _fields_ = [("ki", KEYBDINPUT),
                    ("mi", MOUSEINPUT),
                    ("hi", HARDWAREINPUT)]
    _anonymous_ = ("_input",)
    _fields_ = [("type", wintypes.DWORD),
                ("_input", _INPUT)]

def send_scancode_input(scan_code, key_up=False):
    """Envia input usando scan code puro"""
    extra = ctypes.c_ulong(0)
    ii_ = INPUT()
    ii_.type = 1  # INPUT_KEYBOARD
    ii_.ki.wVk = 0  # Não usar virtual key
    ii_.ki.wScan = scan_code
    ii_.ki.dwFlags = KEYEVENTF_SCANCODE
    if key_up:
        ii_.ki.dwFlags |= KEYEVENTF_KEYUP
    ii_.ki.time = 0
    ii_.ki.dwExtraInfo = ctypes.pointer(extra)
    return windll.user32.SendInput(1, byref(ii_), ctypes.sizeof(INPUT))

def send_hardware_key(vk_code, extended=False):
    """Simula pressionamento de tecla no nível de hardware"""
    scan_code = windll.user32.MapVirtualKeyW(vk_code, MAPVK_VK_TO_VSC)
    
    # Key down
    result1 = send_scancode_input(scan_code, False)
    time.sleep(0.01)
    
    # Key up
    result2 = send_scancode_input(scan_code, True)
    
    return result1 and result2

def send_key_sequence_hardware(keys_and_timing):
    """Envia sequência de teclas usando hardware simulation"""
    for action in keys_and_timing:
        if action['type'] == 'key_down':
            scan_code = windll.user32.MapVirtualKeyW(action['vk'], MAPVK_VK_TO_VSC)
            send_scancode_input(scan_code, False)
        elif action['type'] == 'key_up':
            scan_code = windll.user32.MapVirtualKeyW(action['vk'], MAPVK_VK_TO_VSC)
            send_scancode_input(scan_code, True)
        elif action['type'] == 'wait':
            time.sleep(action['duration'])

def executar_macro_driver():
    try:
        print("🎮 Executando macro NÍVEL DRIVER...")
        print("🔥 Método mais avançado disponível!")
        
        time.sleep(0.5)
        
        # Sequência 1: Shift + F
        print("1. Shift + F (Driver Level)")
        sequence1 = [
            {'type': 'key_down', 'vk': VK_LSHIFT},
            {'type': 'wait', 'duration': 0.01},
            {'type': 'key_down', 'vk': VK_F},
            {'type': 'wait', 'duration': 0.1},
            {'type': 'key_up', 'vk': VK_F},
            {'type': 'wait', 'duration': 0.01},
            {'type': 'key_up', 'vk': VK_LSHIFT}
        ]
        send_key_sequence_hardware(sequence1)
        
        time.sleep(1)
        
        # Sequência 2: Shift + Clique
        print("2. Shift + Clique (Driver Level)")
        sequence2 = [
            {'type': 'key_down', 'vk': VK_LSHIFT},
            {'type': 'wait', 'duration': 0.01}
        ]
        send_key_sequence_hardware(sequence2)
        
        # Mouse down/up usando SendInput
        mouse_down = INPUT()
        mouse_down.type = 0  # INPUT_MOUSE
        mouse_down.mi.dx = 0
        mouse_down.mi.dy = 0
        mouse_down.mi.mouseData = 0
        mouse_down.mi.dwFlags = 0x0002  # MOUSEEVENTF_LEFTDOWN
        mouse_down.mi.time = 0
        mouse_down.mi.dwExtraInfo = None
        
        windll.user32.SendInput(1, byref(mouse_down), ctypes.sizeof(INPUT))
        time.sleep(2)
        
        mouse_up = INPUT()
        mouse_up.type = 0  # INPUT_MOUSE
        mouse_up.mi.dx = 0
        mouse_up.mi.dy = 0
        mouse_up.mi.mouseData = 0
        mouse_up.mi.dwFlags = 0x0004  # MOUSEEVENTF_LEFTUP
        mouse_up.mi.time = 0
        mouse_up.mi.dwExtraInfo = None
        
        windll.user32.SendInput(1, byref(mouse_up), ctypes.sizeof(INPUT))
        
        sequence2_end = [
            {'type': 'wait', 'duration': 0.01},
            {'type': 'key_up', 'vk': VK_LSHIFT}
        ]
        send_key_sequence_hardware(sequence2_end)
        
        # Sequência 3: Shift + Q
        print("3. Shift + Q (Driver Level)")
        sequence3 = [
            {'type': 'key_down', 'vk': VK_LSHIFT},
            {'type': 'wait', 'duration': 0.01},
            {'type': 'key_down', 'vk': VK_Q},
            {'type': 'wait', 'duration': 2.0},
            {'type': 'key_up', 'vk': VK_Q},
            {'type': 'wait', 'duration': 0.01},
            {'type': 'key_up', 'vk': VK_LSHIFT}
        ]
        send_key_sequence_hardware(sequence3)
        
        print("✅ Macro DRIVER LEVEL concluído!")
        
    except Exception as e:
        print(f"❌ Erro no macro driver: {e}")

def teste_individual():
    print("🧪 Teste individual de tecla F...")
    time.sleep(3)
    try:
        result = send_hardware_key(VK_F)
        print(f"Resultado: {result}")
    except Exception as e:
        print(f"Erro: {e}")

def parar_macro():
    print("\n🛑 Parando...")
    sys.exit(0)

# Atalhos
keyboard.add_hotkey('shift+z', executar_macro_driver)
keyboard.add_hotkey('shift+t', teste_individual)
keyboard.add_hotkey('shift+x', parar_macro)

print("✅ Macro driver-level carregado!")
print("🎮 Atalhos:")
print("   Shift + Z = Macro Driver Level")
print("   Shift + T = Teste individual")
print("   Shift + X = Parar")
print("🚨 AVISO: Método experimental!")

try:
    keyboard.wait()
except KeyboardInterrupt:
    print("\n🛑 Interrompido")
    sys.exit(0)
