import keyboard
import pyautogui
import time
import sys
import ctypes

print("========================================")
print("     MACRO GUARDIAN BDO - COMBOS")
print("========================================")
print("🛡️ Macros específicos para Guardian")
print("⚔️ Múltiplos combos disponíveis")
print("========================================")

# Verificar se está executando como admin
try:
    is_admin = ctypes.windll.shell32.IsUserAnAdmin()
    if not is_admin:
        print("⚠️  EXECUTE COMO ADMINISTRADOR!")
        print("💡 Clique com botão direito -> Executar como administrador")
        input("Pressione Enter para continuar mesmo assim...")
    else:
        print("✅ Executando como administrador")
except:
    pass

# Configurações
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.05

def combo_basico_pve():
    """Combo básico para PvE - farming"""
    try:
        print("🌾 Executando COMBO PvE BÁSICO...")
        time.sleep(0.3)
        
        # 1. Shift + F (engagement)
        keyboard.press('shift')
        keyboard.press('f')
        time.sleep(0.1)
        keyboard.release('f')
        keyboard.release('shift')
        
        time.sleep(0.5)
        
        # 2. Shift + LMB (main damage)
        keyboard.press('shift')
        pyautogui.mouseDown(button='left')
        time.sleep(1.5)
        pyautogui.mouseUp(button='left')
        keyboard.release('shift')
        
        # 3. Shift + Q (finisher)
        keyboard.press('shift')
        keyboard.press('q')
        time.sleep(1.5)
        keyboard.release('q')
        keyboard.release('shift')
        
        print("✅ Combo PvE concluído!")
        
    except Exception as e:
        print(f"❌ Erro: {e}")

def combo_avalanche_crusher():
    """Combo Avalanche → Boulder Crush → Mountain Slam"""
    try:
        print("⛰️ Executando AVALANCHE CRUSHER...")
        time.sleep(0.3)
        
        # 1. Avalanche Strike (Shift + W + F)
        keyboard.press('shift')
        keyboard.press('w')
        keyboard.press('f')
        time.sleep(0.2)
        keyboard.release('f')
        keyboard.release('w')
        keyboard.release('shift')
        
        time.sleep(0.3)
        
        # 2. Boulder Crush (Shift + S + LMB)
        keyboard.press('shift')
        keyboard.press('s')
        pyautogui.mouseDown(button='left')
        time.sleep(0.8)
        pyautogui.mouseUp(button='left')
        keyboard.release('s')
        keyboard.release('shift')
        
        time.sleep(0.2)
        
        # 3. Mountain Slam (Shift + S + Q)
        keyboard.press('shift')
        keyboard.press('s')
        keyboard.press('q')
        time.sleep(1.0)
        keyboard.release('q')
        keyboard.release('s')
        keyboard.release('shift')
        
        print("✅ Avalanche Crusher concluído!")
        
    except Exception as e:
        print(f"❌ Erro: {e}")

def combo_pvp_cc():
    """Combo PvP com CC (Crowd Control)"""
    try:
        print("⚡ Executando COMBO PvP CC...")
        time.sleep(0.3)
        
        # 1. CC Setup (Shift + A/D + F para mobility)
        keyboard.press('shift')
        keyboard.press('a')
        keyboard.press('f')
        time.sleep(0.15)
        keyboard.release('f')
        keyboard.release('a')
        keyboard.release('shift')
        
        time.sleep(0.2)
        
        # 2. Grab/CC (Shift + W + LMB)
        keyboard.press('shift')
        keyboard.press('w')
        pyautogui.mouseDown(button='left')
        time.sleep(0.5)
        pyautogui.mouseUp(button='left')
        keyboard.release('w')
        keyboard.release('shift')
        
        time.sleep(0.1)
        
        # 3. Damage follow-up (Shift + Q)
        keyboard.press('shift')
        keyboard.press('q')
        time.sleep(1.2)
        keyboard.release('q')
        keyboard.release('shift')
        
        # 4. Disengage (Shift + S + F)
        time.sleep(0.2)
        keyboard.press('shift')
        keyboard.press('s')
        keyboard.press('f')
        time.sleep(0.15)
        keyboard.release('f')
        keyboard.release('s')
        keyboard.release('shift')
        
        print("✅ Combo PvP CC concluído!")
        
    except Exception as e:
        print(f"❌ Erro: {e}")

def combo_awakening_swap():
    """Combo com weapon swap para awakening"""
    try:
        print("🗡️ Executando AWAKENING COMBO...")
        time.sleep(0.3)
        
        # 1. Weapon Swap (C key)
        keyboard.press_and_release('c')
        time.sleep(0.3)
        
        # 2. Awakening skill 1 (Shift + F)
        keyboard.press('shift')
        keyboard.press('f')
        time.sleep(0.2)
        keyboard.release('f')
        keyboard.release('shift')
        
        time.sleep(0.5)
        
        # 3. Awakening skill 2 (Shift + W + LMB)
        keyboard.press('shift')
        keyboard.press('w')
        pyautogui.mouseDown(button='left')
        time.sleep(1.0)
        pyautogui.mouseUp(button='left')
        keyboard.release('w')
        keyboard.release('shift')
        
        # 4. Awakening finisher (Shift + S + Q)
        time.sleep(0.3)
        keyboard.press('shift')
        keyboard.press('s')
        keyboard.press('q')
        time.sleep(1.5)
        keyboard.release('q')
        keyboard.release('s')
        keyboard.release('shift')
        
        # 5. Swap back if needed
        time.sleep(0.5)
        keyboard.press_and_release('c')
        
        print("✅ Awakening combo concluído!")
        
    except Exception as e:
        print(f"❌ Erro: {e}")

def combo_farming_rapido():
    """Combo otimizado para farming rápido"""
    try:
        print("🚀 Executando FARMING RÁPIDO...")
        time.sleep(0.2)
        
        # Combo ultra rápido
        # F → LMB → Q em sequência rápida
        keyboard.press_and_release('f')
        time.sleep(0.1)
        
        pyautogui.click()
        time.sleep(0.1)
        
        keyboard.press_and_release('q')
        time.sleep(0.3)
        
        # Segundo ciclo se necessário
        keyboard.press('shift')
        keyboard.press_and_release('f')
        time.sleep(0.1)
        pyautogui.click()
        keyboard.release('shift')
        
        print("✅ Farming rápido concluído!")
        
    except Exception as e:
        print(f"❌ Erro: {e}")

def combo_customizado():
    """Combo personalizável - modifique conforme necessário"""
    try:
        print("🎯 Executando COMBO CUSTOMIZADO...")
        time.sleep(0.3)
        
        # CUSTOMIZE AQUI:
        # Exemplo de combo personalizado
        
        # Skill 1
        keyboard.press('shift')
        keyboard.press('w')
        keyboard.press('f')
        time.sleep(0.2)
        keyboard.release('f')
        keyboard.release('w')
        keyboard.release('shift')
        
        # Skill 2
        time.sleep(0.4)
        keyboard.press('shift')
        pyautogui.mouseDown(button='left')
        time.sleep(1.0)
        pyautogui.mouseUp(button='left')
        keyboard.release('shift')
        
        # Skill 3
        time.sleep(0.3)
        keyboard.press('shift')
        keyboard.press('a')
        keyboard.press('q')
        time.sleep(1.2)
        keyboard.release('q')
        keyboard.release('a')
        keyboard.release('shift')
        
        print("✅ Combo customizado concluído!")
        
    except Exception as e:
        print(f"❌ Erro: {e}")

def parar_macro():
    print("\n🛑 Parando macros...")
    sys.exit(0)

# Configurar atalhos para diferentes combos
keyboard.add_hotkey('shift+1', combo_basico_pve)           # Combo original
keyboard.add_hotkey('shift+2', combo_avalanche_crusher)    # Avalanche combo
keyboard.add_hotkey('shift+3', combo_pvp_cc)              # PvP combo
keyboard.add_hotkey('shift+4', combo_awakening_swap)      # Awakening combo
keyboard.add_hotkey('shift+5', combo_farming_rapido)      # Farming rápido
keyboard.add_hotkey('shift+6', combo_customizado)         # Customizável
keyboard.add_hotkey('shift+x', parar_macro)               # Parar

print("✅ Macros Guardian carregados!")
print()
print("🎮 ATALHOS DISPONÍVEIS:")
print("   Shift + 1 = Combo PvE Básico (original)")
print("   Shift + 2 = Avalanche Crusher")
print("   Shift + 3 = PvP CC Combo")
print("   Shift + 4 = Awakening Combo")
print("   Shift + 5 = Farming Rápido")
print("   Shift + 6 = Combo Customizado")
print("   Shift + X = Parar")
print()
print("🛡️ Guardian específico - Teste diferentes combos!")
print("💡 Modifique o combo_customizado() para suas necessidades")

try:
    keyboard.wait()
except KeyboardInterrupt:
    print("\n🛑 Macros interrompidos")
    sys.exit(0)


