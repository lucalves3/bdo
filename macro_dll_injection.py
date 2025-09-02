import keyboard
import time
import sys
import ctypes
from ctypes import wintypes, windll, Structure, Union
import os

print("========================================")
print("   MACRO BDO - INJEÇÃO DE DLL")
print("========================================")
print("🚨 MÉTODO EXPERIMENTAL AVANÇADO")
print("🛡️ Tentativa de bypass do XIGNCODE3")
print("========================================")

def criar_dll_injetora():
    """Cria uma DLL simples para injetar no processo"""
    dll_code = '''
#include <windows.h>

BOOL APIENTRY DllMain(HMODULE hModule, DWORD ul_reason_for_call, LPVOID lpReserved) {
    return TRUE;
}

extern "C" __declspec(dllexport) void SendKey(int vkCode) {
    keybd_event(vkCode, 0, 0, 0);
    Sleep(50);
    keybd_event(vkCode, 0, KEYEVENTF_KEYUP, 0);
}

extern "C" __declspec(dllexport) void SendKeyCombo(int vk1, int vk2) {
    keybd_event(vk1, 0, 0, 0);
    Sleep(10);
    keybd_event(vk2, 0, 0, 0);
    Sleep(100);
    keybd_event(vk2, 0, KEYEVENTF_KEYUP, 0);
    Sleep(10);
    keybd_event(vk1, 0, KEYEVENTF_KEYUP, 0);
}
'''
    
    with open('macro_injector.cpp', 'w') as f:
        f.write(dll_code)
    
    print("📁 DLL source criado: macro_injector.cpp")
    print("💡 Compile com: g++ -shared -o macro_injector.dll macro_injector.cpp")

def metodo_memory_writing():
    """Tenta escrever diretamente na memória do processo"""
    print("\n🧠 MÉTODO: Memory Writing")
    print("Tentando encontrar processo BDO...")
    
    try:
        import psutil
        
        # Encontrar processo BDO
        bdo_pid = None
        for proc in psutil.process_iter(['pid', 'name']):
            if 'blackdesert' in proc.info['name'].lower():
                bdo_pid = proc.info['pid']
                print(f"✅ BDO encontrado: PID {bdo_pid}")
                break
        
        if not bdo_pid:
            print("❌ BDO não encontrado")
            return False
        
        # Abrir processo com privilégios
        PROCESS_ALL_ACCESS = 0x1F0FFF
        handle = windll.kernel32.OpenProcess(PROCESS_ALL_ACCESS, False, bdo_pid)
        
        if handle:
            print("✅ Processo aberto com sucesso")
            windll.kernel32.CloseHandle(handle)
            return True
        else:
            print("❌ Falha ao abrir processo")
            return False
            
    except Exception as e:
        print(f"❌ Erro: {e}")
        return False

def metodo_hook_keyboard():
    """Instala hook de teclado de baixo nível"""
    print("\n⚡ MÉTODO: Keyboard Hook")
    
    try:
        # Hook procedure
        def low_level_keyboard_proc(nCode, wParam, lParam):
            if nCode >= 0:
                # Simular F key quando detectar nosso combo
                if wParam == 0x0100:  # WM_KEYDOWN
                    # Injetar F key diretamente
                    windll.user32.keybd_event(0x46, 0, 0, 0)
                    time.sleep(0.1)
                    windll.user32.keybd_event(0x46, 0, 2, 0)
            
            return windll.user32.CallNextHookEx(None, nCode, wParam, lParam)
        
        # Instalar hook
        HOOKPROC = ctypes.WINFUNCTYPE(ctypes.c_int, ctypes.c_int, wintypes.WPARAM, wintypes.LPARAM)
        hook_proc = HOOKPROC(low_level_keyboard_proc)
        
        WH_KEYBOARD_LL = 13
        hook_id = windll.user32.SetWindowsHookExW(
            WH_KEYBOARD_LL,
            hook_proc,
            windll.kernel32.GetModuleHandleW(None),
            0
        )
        
        if hook_id:
            print("✅ Hook instalado")
            time.sleep(5)  # Manter por 5 segundos
            windll.user32.UnhookWindowsHookEx(hook_id)
            return True
        else:
            print("❌ Falha ao instalar hook")
            return False
            
    except Exception as e:
        print(f"❌ Erro: {e}")
        return False

def metodo_device_simulation():
    """Simula dispositivo de entrada real"""
    print("\n🖱️ MÉTODO: Device Simulation")
    
    try:
        # Criar input que parece vir de hardware real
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
        
        class INPUT(Structure):
            class _INPUT(Union):
                _fields_ = [("ki", KEYBDINPUT),
                            ("hi", HARDWAREINPUT)]
            _anonymous_ = ("_input",)
            _fields_ = [("type", wintypes.DWORD),
                        ("_input", _INPUT)]
        
        def send_hardware_input():
            extra = ctypes.c_ulong(0)
            ii_ = INPUT()
            ii_.type = 2  # INPUT_HARDWARE
            ii_.hi.uMsg = 0x0100  # WM_KEYDOWN
            ii_.hi.wParamL = 0x46  # F key
            ii_.hi.wParamH = 0
            
            result = windll.user32.SendInput(1, ctypes.byref(ii_), ctypes.sizeof(INPUT))
            return result > 0
        
        result = send_hardware_input()
        print(f"✅ Hardware input: {result}")
        return result
        
    except Exception as e:
        print(f"❌ Erro: {e}")
        return False

def executar_macro_extremo():
    """Combina múltiplos métodos"""
    print("\n🚀 EXECUTANDO MACRO EXTREMO...")
    print("🔥 Foque no jogo em 3 segundos!")
    
    for i in range(3, 0, -1):
        print(f"   {i}...")
        time.sleep(1)
    
    try:
        # Método 1: Device simulation
        print("1. Device Simulation...")
        metodo_device_simulation()
        
        time.sleep(1)
        
        # Método 2: Memory writing
        print("2. Shift + Clique...")
        # Simular clique de forma diferente
        windll.user32.SetCursorPos(windll.user32.GetSystemMetrics(0)//2, windll.user32.GetSystemMetrics(1)//2)
        windll.user32.mouse_event(0x0002, 0, 0, 0, 0)  # DOWN
        time.sleep(2)
        windll.user32.mouse_event(0x0004, 0, 0, 0, 0)  # UP
        
        # Método 3: Hook injection
        print("3. Shift + Q...")
        metodo_hook_keyboard()
        
        print("✅ Macro extremo concluído!")
        
    except Exception as e:
        print(f"❌ Erro: {e}")

def parar_macro():
    print("\n🛑 Parando...")
    sys.exit(0)

# Verificar se é admin
try:
    is_admin = ctypes.windll.shell32.IsUserAnAdmin()
    print(f"🔒 Admin: {'✅ SIM' if is_admin else '❌ NÃO (NECESSÁRIO!)'}")
    
    if not is_admin:
        print("⚠️  ESTE MÉTODO PRECISA DE ADMINISTRADOR!")
        print("💡 Clique com botão direito -> Executar como administrador")
except:
    pass

# Configurar atalhos
keyboard.add_hotkey('shift+z', executar_macro_extremo)
keyboard.add_hotkey('shift+m', metodo_memory_writing)
keyboard.add_hotkey('shift+h', metodo_hook_keyboard)
keyboard.add_hotkey('shift+d', metodo_device_simulation)
keyboard.add_hotkey('shift+x', parar_macro)

print("\n✅ Macro extremo carregado!")
print("🎮 Atalhos:")
print("   Shift + Z = Macro extremo completo")
print("   Shift + M = Teste memory writing")
print("   Shift + H = Teste hook")
print("   Shift + D = Teste device simulation")
print("   Shift + X = Parar")
print("\n🚨 AVISO: Métodos experimentais!")
print("🛡️ Pode ser detectado pelo anti-cheat!")

try:
    keyboard.wait()
except KeyboardInterrupt:
    print("\n🛑 Interrompido")
    sys.exit(0)


