import keyboard
import pyautogui
import time
import sys
import ctypes
import threading
import cv2
import numpy as np

print("========================================")
print("   MACRO BDO - COM AUTO-TARGETING")
print("========================================")
print("🎯 Detecção automática de monstros")
print("🛡️ Baseado em barras de vida")
print("========================================")

# Verificar se está executando como admin
try:
    is_admin = ctypes.windll.shell32.IsUserAnAdmin()
    print(f"🔒 Admin: {'✅ SIM' if is_admin else '❌ NÃO'}")
except:
    pass

# Configurações
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.05

# Variáveis globais
modo_automatico = False
thread_automatica = None
contador_combos = 0
targeting_ativo = True  # Se deve usar auto-targeting

def detectar_barras_vida():
    """Detecta barras de vida vermelhas na tela"""
    try:
        # Capturar tela
        screenshot = pyautogui.screenshot()
        frame = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)
        
        # Converter para HSV
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        # Range para vermelho (barras de vida)
        lower_red1 = np.array([0, 120, 70])
        upper_red1 = np.array([10, 255, 255])
        lower_red2 = np.array([170, 120, 70])
        upper_red2 = np.array([180, 255, 255])
        
        # Máscaras
        mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
        mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
        mask = mask1 + mask2
        
        # Encontrar contornos
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        barras_validas = []
        for contour in contours:
            area = cv2.contourArea(contour)
            x, y, w, h = cv2.boundingRect(contour)
            
            # Filtros para barras de vida
            if 50 < area < 2000:  # Área válida
                aspect_ratio = w / h if h > 0 else 0
                if 2 < aspect_ratio < 15 and w > 20 and h > 3:  # Formato de barra
                    center = (x + w // 2, y + h // 2)
                    barras_validas.append({
                        'center': center,
                        'area': area,
                        'bbox': (x, y, w, h)
                    })
        
        return barras_validas
        
    except Exception as e:
        print(f"❌ Erro na detecção: {e}")
        return []

def escolher_melhor_alvo(barras):
    """Escolhe o melhor alvo baseado na distância do mouse"""
    if not barras:
        return None
    
    mouse_x, mouse_y = pyautogui.position()
    
    melhor_barra = None
    menor_distancia = float('inf')
    
    for barra in barras:
        center_x, center_y = barra['center']
        distancia = ((center_x - mouse_x) ** 2 + (center_y - mouse_y) ** 2) ** 0.5
        
        if distancia < menor_distancia:
            menor_distancia = distancia
            melhor_barra = barra
    
    return melhor_barra

def mover_mouse_para_alvo(target_pos, suave=True):
    """Move o mouse para o alvo"""
    try:
        if suave:
            # Movimento suave (mais humano)
            pyautogui.moveTo(target_pos[0], target_pos[1], duration=0.2)
        else:
            # Movimento instantâneo
            pyautogui.moveTo(target_pos[0], target_pos[1])
    except Exception as e:
        print(f"❌ Erro ao mover mouse: {e}")

def executar_macro():
    global contador_combos, targeting_ativo
    contador_combos += 1
    
    try:
        print(f"🎮 Executando macro #{contador_combos}...")
        
        # AUTO-TARGETING
        if targeting_ativo:
            print("🎯 Procurando alvos...")
            barras = detectar_barras_vida()
            
            if barras:
                melhor_alvo = escolher_melhor_alvo(barras)
                if melhor_alvo:
                    print(f"🎯 Alvo encontrado em {melhor_alvo['center']}")
                    mover_mouse_para_alvo(melhor_alvo['center'])
                else:
                    print("⚠️ Nenhum alvo válido")
            else:
                print("❌ Nenhum monstro detectado")
        
        # COMBO ORIGINAL
        # Shift + F
        print("1. Shift + F")
        keyboard.press_and_release('shift+f')
        
        time.sleep(1)
        
        # Shift + Clique Esquerdo
        print("2. Shift + Clique Esquerdo")
        keyboard.press('shift')
        pyautogui.mouseDown(button='left')
        time.sleep(1)
        pyautogui.mouseUp(button='left')
        pyautogui.mouseDown(button='left')
        time.sleep(0.5)
        pyautogui.mouseUp(button='left')
        keyboard.release('shift')
        
        # Shift + Q
        print("3. Shift + Q")
        keyboard.press('shift')
        keyboard.press('q')
        time.sleep(2)
        keyboard.release('q')
        keyboard.release('shift')
        
        # Shift + Clique Direito
        print("4. Shift + Clique Direito")
        keyboard.press('shift')
        pyautogui.mouseDown(button='right')
        time.sleep(2)
        pyautogui.mouseUp(button='right')
        keyboard.release('shift')
        
        # Shift + D
        print("5. Shift + D")
        keyboard.press('shift')
        keyboard.press('d')
        time.sleep(2)
        keyboard.release('d')
        keyboard.press('d')
        time.sleep(2)
        keyboard.release('d')
        keyboard.release('shift')
        
        print("✅ Macro concluído!")
        
    except Exception as e:
        print(f"❌ Erro ao executar macro: {e}")

def toggle_targeting():
    """Liga/desliga o auto-targeting"""
    global targeting_ativo
    targeting_ativo = not targeting_ativo
    
    status = "ATIVADO" if targeting_ativo else "DESATIVADO"
    print(f"🎯 Auto-targeting {status}!")

def testar_deteccao():
    """Testa a detecção de monstros"""
    print("🧪 Testando detecção de monstros...")
    
    barras = detectar_barras_vida()
    print(f"📊 Detectados {len(barras)} monstros")
    
    if barras:
        melhor_alvo = escolher_melhor_alvo(barras)
        if melhor_alvo:
            print(f"🎯 Melhor alvo em: {melhor_alvo['center']}")
            print("💡 Movendo mouse para demonstração...")
            mover_mouse_para_alvo(melhor_alvo['center'])

def modo_automatico_loop():
    """Loop do modo automático"""
    global modo_automatico
    
    while modo_automatico:
        try:
            executar_macro()
            # Aguarda entre execuções
            for i in range(10):  # 1 segundo = 10 * 0.1
                if not modo_automatico:
                    break
                time.sleep(0.1)
        except Exception as e:
            print(f"❌ Erro no modo automático: {e}")
            break

def ativar_modo_automatico():
    """Ativa o modo automático"""
    global modo_automatico, thread_automatica
    
    if not modo_automatico:
        modo_automatico = True
        print("🔄 MODO AUTOMÁTICO ATIVADO!")
        print("💡 Executará o combo a cada 1 segundo")
        print("💡 Use Shift+2 para desativar")
        
        thread_automatica = threading.Thread(target=modo_automatico_loop, daemon=True)
        thread_automatica.start()
    else:
        print("⚠️ Modo automático já está ativo!")

def desativar_modo_automatico():
    """Desativa o modo automático"""
    global modo_automatico
    
    if modo_automatico:
        modo_automatico = False
        print("⏸️ MODO AUTOMÁTICO PAUSADO!")
        print("✅ Voltou ao modo manual")
    else:
        print("💡 Modo automático já está inativo")

def mostrar_status():
    """Mostra status do sistema"""
    global modo_automatico, contador_combos, targeting_ativo
    
    print(f"\n📊 STATUS DO MACRO:")
    print(f"   Combos executados: {contador_combos}")
    print(f"   Modo automático: {'✅ ATIVO' if modo_automatico else '❌ INATIVO'}")
    print(f"   Auto-targeting: {'✅ ATIVO' if targeting_ativo else '❌ INATIVO'}")
    print(f"   Administrador: {'✅ SIM' if ctypes.windll.shell32.IsUserAnAdmin() else '❌ NÃO'}")

def parar_tudo():
    """Para tudo e sai"""
    global modo_automatico
    modo_automatico = False
    print("\n🛑 FINALIZANDO APLICAÇÃO...")
    sys.exit(0)

# Configurar atalhos
keyboard.add_hotkey('shift+z', executar_macro)         # Executar macro uma vez
keyboard.add_hotkey('shift+1', ativar_modo_automatico) # Ativar modo automático
keyboard.add_hotkey('shift+2', desativar_modo_automatico) # Desativar modo automático
keyboard.add_hotkey('shift+3', mostrar_status)         # Mostrar status
keyboard.add_hotkey('shift+4', toggle_targeting)       # Liga/desliga targeting
keyboard.add_hotkey('shift+5', testar_deteccao)        # Testar detecção
keyboard.add_hotkey('shift+x', parar_tudo)             # Sair

print("✅ Macro com Auto-Targeting carregado!")
print()
print("🎮 ATALHOS DISPONÍVEIS:")
print("   Shift + Z = 🎯 Executar macro com targeting")
print("   Shift + 1 = 🔄 ATIVAR modo automático")
print("   Shift + 2 = ⏸️  PAUSAR modo automático")
print("   Shift + 3 = 📊 Mostrar status")
print("   Shift + 4 = 🎯 Liga/desliga auto-targeting")
print("   Shift + 5 = 🧪 Testar detecção de monstros")
print("   Shift + X = 🛑 FINALIZAR aplicação")
print()
print("🎯 AUTO-TARGETING:")
print("   • Detecta barras de vida vermelhas")
print("   • Move mouse para o monstro mais próximo")
print("   • Use Shift+4 para ativar/desativar")
print("   • Use Shift+5 para testar a detecção")
print()
print("💡 IMPORTANTE:")
print("   • Instale OpenCV: pip install opencv-python")
print("   • Execute como administrador")
print("   • Teste primeiro com Shift+5")

try:
    keyboard.wait()
except KeyboardInterrupt:
    modo_automatico = False
    print("\n🛑 Macro interrompido pelo usuário")
    sys.exit(0)


