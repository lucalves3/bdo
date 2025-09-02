import keyboard
import pyautogui
import time
import sys
import ctypes
import random

print("========================================")
print("   MACRO GUARDIAN AVANÇADO - BDO")
print("========================================")
print("🛡️ Sistema avançado de combos")
print("⚔️ Timing otimizado para Guardian")
print("🎯 Anti-detecção com variação")
print("========================================")

# Verificar admin
try:
    is_admin = ctypes.windll.shell32.IsUserAnAdmin()
    print(f"🔒 Admin: {'✅ SIM' if is_admin else '❌ NÃO'}")
except:
    pass

# Configurações avançadas
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.02

# Variáveis globais
combo_ativo = False
contador_combos = 0

def delay_variavel(base_delay, variacao=0.1):
    """Adiciona variação no timing para parecer mais humano"""
    delay = base_delay + random.uniform(-variacao, variacao)
    time.sleep(max(0.01, delay))

def pressionar_tecla_avancada(tecla, duracao=0.1, pre_delay=0.01, pos_delay=0.01):
    """Pressiona tecla com timing mais realista"""
    time.sleep(pre_delay)
    keyboard.press(tecla)
    delay_variavel(duracao, 0.02)
    keyboard.release(tecla)
    time.sleep(pos_delay)

def combo_guardian_leap_crusher():
    """
    Combo principal Guardian: Leap → Crusher → Finisher
    Baseado no build "Leap Crusher" mencionado nas pesquisas
    """
    global contador_combos
    contador_combos += 1
    
    try:
        print(f"⚔️ LEAP CRUSHER #{contador_combos}...")
        delay_variavel(0.3)
        
        # 1. Leap/Dash (Shift + W + F) - Mobilidade inicial
        keyboard.press('shift')
        delay_variavel(0.01)
        keyboard.press('w')
        delay_variavel(0.01)
        pressionar_tecla_avancada('f', 0.15)
        keyboard.release('w')
        keyboard.release('shift')
        
        delay_variavel(0.4, 0.1)
        
        # 2. Boulder Crush (Shift + LMB) - Main damage
        keyboard.press('shift')
        delay_variavel(0.02)
        pyautogui.mouseDown(button='left')
        delay_variavel(1.8, 0.2)  # Variação no hold time
        pyautogui.mouseUp(button='left')
        keyboard.release('shift')
        
        delay_variavel(0.2, 0.05)
        
        # 3. Mountain Slam (Shift + S + Q) - AoE finisher
        keyboard.press('shift')
        delay_variavel(0.01)
        keyboard.press('s')
        delay_variavel(0.02)
        pressionar_tecla_avancada('q', 1.5, 0.01, 0.02)
        keyboard.release('s')
        keyboard.release('shift')
        
        print(f"✅ Leap Crusher #{contador_combos} concluído!")
        
    except Exception as e:
        print(f"❌ Erro: {e}")

def combo_guardian_awakening():
    """
    Combo Awakening com Jordun
    Weapon swap → Awakening skills → Swap back
    """
    try:
        print("🗡️ AWAKENING JORDUN COMBO...")
        delay_variavel(0.2)
        
        # 1. Weapon Swap to Awakening
        pressionar_tecla_avancada('c', 0.1)
        delay_variavel(0.5, 0.1)
        
        # 2. Awakening Skill 1 (Shift + F)
        keyboard.press('shift')
        delay_variavel(0.02)
        pressionar_tecla_avancada('f', 0.2)
        keyboard.release('shift')
        
        delay_variavel(0.6, 0.1)
        
        # 3. Awakening Main Attack (Shift + W + LMB)
        keyboard.press('shift')
        keyboard.press('w')
        delay_variavel(0.02)
        pyautogui.mouseDown(button='left')
        delay_variavel(1.2, 0.15)
        pyautogui.mouseUp(button='left')
        keyboard.release('w')
        keyboard.release('shift')
        
        delay_variavel(0.4, 0.1)
        
        # 4. Awakening Finisher (Shift + S + Q)
        keyboard.press('shift')
        keyboard.press('s')
        delay_variavel(0.02)
        pressionar_tecla_avancada('q', 1.8, 0.02, 0.02)
        keyboard.release('s')
        keyboard.release('shift')
        
        delay_variavel(0.6, 0.1)
        
        # 5. Swap back to main weapon
        pressionar_tecla_avancada('c', 0.1)
        
        print("✅ Awakening combo concluído!")
        
    except Exception as e:
        print(f"❌ Erro: {e}")

def combo_guardian_pvp():
    """
    Combo PvP otimizado: Engage → CC → Damage → Disengage
    """
    try:
        print("⚡ PvP GUARDIAN COMBO...")
        delay_variavel(0.25)
        
        # 1. Engage (Shift + A + F) - Side approach
        keyboard.press('shift')
        keyboard.press('a')
        delay_variavel(0.02)
        pressionar_tecla_avancada('f', 0.18)
        keyboard.release('a')
        keyboard.release('shift')
        
        delay_variavel(0.3, 0.05)
        
        # 2. CC Attempt (Shift + W + LMB) - Grab/Stun
        keyboard.press('shift')
        keyboard.press('w')
        delay_variavel(0.02)
        pyautogui.mouseDown(button='left')
        delay_variavel(0.6, 0.1)
        pyautogui.mouseUp(button='left')
        keyboard.release('w')
        keyboard.release('shift')
        
        delay_variavel(0.15, 0.03)
        
        # 3. Damage combo (Shift + Q)
        keyboard.press('shift')
        delay_variavel(0.02)
        pressionar_tecla_avancada('q', 1.4, 0.01, 0.02)
        keyboard.release('shift')
        
        delay_variavel(0.25, 0.05)
        
        # 4. Disengage (Shift + S + F) - Retreat
        keyboard.press('shift')
        keyboard.press('s')
        delay_variavel(0.02)
        pressionar_tecla_avancada('f', 0.15)
        keyboard.release('s')
        keyboard.release('shift')
        
        print("✅ PvP combo concluído!")
        
    except Exception as e:
        print(f"❌ Erro: {e}")

def combo_farming_otimizado():
    """
    Combo rápido para farming - máxima eficiência
    """
    try:
        print("🌾 FARMING OTIMIZADO...")
        delay_variavel(0.15)
        
        # Ciclo rápido 1
        pressionar_tecla_avancada('f', 0.1, 0.01, 0.05)
        pyautogui.click()
        delay_variavel(0.1, 0.02)
        pressionar_tecla_avancada('q', 0.3, 0.01, 0.05)
        
        # Micro delay
        delay_variavel(0.2, 0.05)
        
        # Ciclo rápido 2 com shift
        keyboard.press('shift')
        pressionar_tecla_avancada('f', 0.08, 0.01, 0.02)
        keyboard.release('shift')
        
        delay_variavel(0.1, 0.02)
        pyautogui.click()
        
        print("✅ Farming otimizado concluído!")
        
    except Exception as e:
        print(f"❌ Erro: {e}")

def combo_auto_mode():
    """Modo automático que alterna entre combos"""
    global combo_ativo
    
    if not combo_ativo:
        return
    
    try:
        # Escolhe combo aleatório para variar
        combo_choice = random.randint(1, 3)
        
        if combo_choice == 1:
            combo_guardian_leap_crusher()
        elif combo_choice == 2:
            combo_farming_otimizado()
        else:
            combo_guardian_leap_crusher()  # Padrão
            
        # Agenda próxima execução
        if combo_ativo:
            # Delay variável entre 3-7 segundos
            delay_time = random.uniform(3000, 7000)
            keyboard.call_later(combo_auto_mode, delay=delay_time/1000)
            
    except Exception as e:
        print(f"❌ Erro no modo auto: {e}")

def toggle_auto_mode():
    """Liga/desliga modo automático"""
    global combo_ativo
    combo_ativo = not combo_ativo
    
    if combo_ativo:
        print("🔄 MODO AUTOMÁTICO ATIVADO!")
        print("💡 Será executado a cada 3-7 segundos")
        combo_auto_mode()  # Inicia primeira execução
    else:
        print("🛑 Modo automático DESATIVADO")

def parar_tudo():
    """Para tudo e solta teclas"""
    global combo_ativo
    combo_ativo = False
    
    # Soltar todas as teclas
    keyboard.release('shift')
    keyboard.release('w')
    keyboard.release('a')
    keyboard.release('s')
    keyboard.release('d')
    keyboard.release('f')
    keyboard.release('q')
    keyboard.release('c')
    pyautogui.mouseUp(button='left')
    
    print("🛑 TUDO PARADO!")

def mostrar_status():
    """Mostra status atual"""
    print(f"\n📊 STATUS:")
    print(f"   Combos executados: {contador_combos}")
    print(f"   Modo automático: {'✅ ATIVO' if combo_ativo else '❌ INATIVO'}")
    print(f"   Admin: {'✅ SIM' if ctypes.windll.shell32.IsUserAnAdmin() else '❌ NÃO'}")

# Configurar atalhos
keyboard.add_hotkey('shift+1', combo_guardian_leap_crusher)  # Combo principal
keyboard.add_hotkey('shift+2', combo_guardian_awakening)     # Awakening
keyboard.add_hotkey('shift+3', combo_guardian_pvp)          # PvP
keyboard.add_hotkey('shift+4', combo_farming_otimizado)     # Farming
keyboard.add_hotkey('shift+a', toggle_auto_mode)            # Auto mode
keyboard.add_hotkey('shift+s', mostrar_status)              # Status
keyboard.add_hotkey('shift+x', parar_tudo)                  # Parar tudo
keyboard.add_hotkey('esc', parar_tudo)                      # Emergency stop

print("✅ MACRO GUARDIAN AVANÇADO CARREGADO!")
print()
print("🎮 ATALHOS:")
print("   Shift + 1 = 🗡️  Leap Crusher (principal)")
print("   Shift + 2 = ⚔️  Awakening Jordun")
print("   Shift + 3 = ⚡ PvP Combo")
print("   Shift + 4 = 🌾 Farming Otimizado")
print("   Shift + A = 🔄 Auto Mode (liga/desliga)")
print("   Shift + S = 📊 Status")
print("   Shift + X = 🛑 Parar Tudo")
print("   Esc       = 🚨 Emergência")
print()
print("🛡️ GUARDIAN ESPECÍFICO com timing otimizado!")
print("🎯 Anti-detecção com delays variáveis")
print("💡 Teste diferentes combos conforme a situação")

try:
    keyboard.wait()
except KeyboardInterrupt:
    parar_tudo()
    sys.exit(0)


