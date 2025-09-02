import keyboard
import pyautogui
import time
import sys
import ctypes
import threading

print("========================================")
print("           MACRO BDO")
print("========================================")
print("Atalho: Shift + Z")
print("Para parar: Shift + X ou Ctrl + C")
print("========================================")

# Verifica se está rodando como administrador
def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

if not is_admin():
    print("⚠️  AVISO: Não está rodando como administrador")
    print("💡 Se o macro não funcionar no jogo, execute como administrador")
    print()

# Configurações de segurança do pyautogui
pyautogui.FAILSAFE = True  # Move o mouse para o canto superior esquerdo para parar
pyautogui.PAUSE = 0.1  # Pausa entre comandos

# Variáveis globais para modo automático
modo_automatico = False
thread_automatica = None
contador_combos = 0

# Variáveis globais para modo cavalo
modo_cavalo = False
thread_cavalo = None
contador_cavalo = 0

def executar_macro():
    global contador_combos
    contador_combos += 1
    
    try:
        print(f"🎮 Executando macro #{contador_combos}...")
        print("🔥 Certifique-se de que o jogo está em foco!")
        
        # Aguarda um pouco para dar tempo de focar no jogo
        time.sleep(0.1)
        
        # Shift + F (método mais direto)
        print("1. Shift + F")
        keyboard.press_and_release('shift+f')
        
        time.sleep(1)  # Espera 1 segundo

        # print("1.2. Shift + Fluxo da extinsão")
        # pyautogui.mouseDown(button='left')
        # time.sleep(0.5)
        # pyautogui.mouseUp(button='left')
        
        # Shift + Clique Esquerdo (segura por 2s)
        print("2. Shift + Clique Esquerdo (2s)")
        keyboard.press('shift')
        pyautogui.mouseDown(button='left')
        time.sleep(1)
        pyautogui.mouseUp(button='left')
        pyautogui.mouseDown(button='left')
        time.sleep(0.5)
        pyautogui.mouseUp(button='left')
        keyboard.release('shift')
        
        # Shift + Q (segura por 2s) - método alternativo
        print("3. Shift + Q (2s)")
        keyboard.press('shift')
        time.sleep(0.1)  # Pequena pausa
        keyboard.press('q')
        time.sleep(3)
        keyboard.release('q')
        time.sleep(0.1)  # Pequena pausa
        keyboard.release('shift')

        # Shift + Clique Direito (segura por 2s)
        print("4. Shift + Clique Direito (2s)")
        keyboard.press('shift')
        pyautogui.mouseDown(button='right')
        time.sleep(4)
        pyautogui.mouseUp(button='right')
        keyboard.release('shift')


        # Shift + D (saltos laterais aleatórios: 2, 3 ou 4)
        import random
        num_saltos = random.choice([2, 3, 4])
        print(f"4. Shift + D ({num_saltos} saltos)")
        keyboard.press('shift')
        for i in range(num_saltos):
            keyboard.press('d')
            time.sleep(2)
            keyboard.release('d')
        keyboard.release('shift')
        
        print("✅ Macro concluído!")
        
    except Exception as e:
        print(f"❌ Erro ao executar macro: {e}")

def executar_cavalo():
    """Sequência para manter cavalo correndo - padrão repetitivo otimizado"""
    global contador_cavalo
    contador_cavalo += 1
    
    try:
        print(f"🐎 Executando sequência de cavalo #{contador_cavalo}...")
        print("🔥 Certifique-se de que o jogo está em foco!")
        
        # Manter Shift pressionado durante toda a sequência
        keyboard.press('shift')
        
        # 1. W inicial para começar a correr
        print("1. Shift + W (iniciar corrida)")
        keyboard.press('w')
        time.sleep(0.3)
        keyboard.release('w')
        
        # Padrão repetitivo (3 ciclos para manter velocidade)
        for ciclo in range(1):
            print(f"   Ciclo {ciclo + 1}/1:")
            
            # F + W simultâneos por 2 segundos
            print(f"   -> F + W (2s)")
            keyboard.press('f')
            keyboard.press('w')
            time.sleep(2)
            keyboard.release('f')
            keyboard.release('w')
            
            # S + D muito rápido
            print(f"   -> S + D (rápido)")
            keyboard.press('s')
            keyboard.press('d')
            time.sleep(0.1)  # Muito rápido
            keyboard.release('s')
            keyboard.release('d')

            print(f"   -> F + W (2s)")
            keyboard.press('f')
            keyboard.press('w')
            time.sleep(2)
            keyboard.release('f')
            keyboard.release('w')
            
            # S + D muito rápido
            print(f"   -> S + D (rápido)")
            keyboard.press('s')
            keyboard.press('a')
            time.sleep(0.1)  # Muito rápido
            keyboard.release('s')
            keyboard.release('a')
        
        # Liberar Shift no final
        # keyboard.release('shift')
        
        print("✅ Sequência de cavalo concluída!")
        
    except Exception as e:
        print(f"❌ Erro ao executar sequência de cavalo: {e}")
        # Garantir que todas as teclas sejam liberadas em caso de erro
        try:
            keyboard.release('shift')
            keyboard.release('f')
            keyboard.release('w')
            keyboard.release('s')
            keyboard.release('d')
        except:
            pass


# Função de teste para debug
def testar_teclas():
    print("🧪 Testando teclas individuais...")
    print("Pressione Shift+T para testar. Em 3 segundos vai pressionar 'f'")
    time.sleep(3)
    keyboard.press_and_release('f')
    print("✅ Teste concluído!")

def modo_automatico_loop():
    """Loop do modo automático que executa combos em intervalos"""
    global modo_automatico
    
    while modo_automatico:
        try:
            executar_macro()
            # Aguarda 5 segundos entre cada execução
            for i in range(20):  # 5 segundos = 50 * 0.1
                if not modo_automatico:  # Verifica se foi desativado
                    break
                time.sleep(0.1)
        except Exception as e:
            print(f"❌ Erro no modo automático: {e}")
            break

def modo_cavalo_loop():
    """Loop do modo cavalo que executa sequências em intervalos"""
    global modo_cavalo
    
    while modo_cavalo:
        try:
            executar_cavalo()
            # Aguarda 1 segundo entre cada execução (para continuidade)
            for i in range(1):  # 1 segundo = 10 * 0.1
                if not modo_cavalo:  # Verifica se foi desativado
                    break
                time.sleep(0.1)
        except Exception as e:
            print(f"❌ Erro no modo cavalo: {e}")
            break

def ativar_modo_automatico():
    """Ativa o modo automático"""
    global modo_automatico, thread_automatica
    
    if not modo_automatico:
        modo_automatico = True
        print("🔄 MODO AUTOMÁTICO ATIVADO!")
        print("💡 Executará o combo a cada 3 segundos")
        print("💡 Use Shift+2 para desativar")
        
        # Inicia thread para modo automático
        thread_automatica = threading.Thread(target=modo_automatico_loop, daemon=True)
        thread_automatica.start()
    else:
        print("⚠️ Modo automático já está ativo!")

def desativar_modo_automatico():
    """Desativa o modo automático (apenas pausa, não finaliza)"""
    global modo_automatico
    
    if modo_automatico:
        modo_automatico = False
        print("⏸️ MODO AUTOMÁTICO PAUSADO!")
        print("✅ Voltou ao modo manual")
        print("💡 Use Shift+1 para reativar ou Shift+X para sair")
    else:
        print("💡 Modo automático já está inativo")

def toggle_modo_cavalo():
    """Toggle do modo cavalo - ativa/desativa"""
    global modo_cavalo, thread_cavalo
    
    if not modo_cavalo:
        # Ativar modo cavalo
        modo_cavalo = True
        print("🐎 MODO CAVALO ATIVADO!")
        print("💡 Executará padrão repetitivo para manter velocidade máxima")
        print("💡 Use Shift+3 ou Ctrl+3 para desativar")
        
        # Inicia thread para modo cavalo
        thread_cavalo = threading.Thread(target=modo_cavalo_loop, daemon=True)
        thread_cavalo.start()
    else:
        # Desativar modo cavalo
        modo_cavalo = False
        print("⏸️ MODO CAVALO DESATIVADO!")
        print("✅ Voltou ao modo manual")
        print("💡 Use Shift+3 para reativar")

def parar_modo_cavalo():
    """Para apenas o modo cavalo (sem toggle)"""
    global modo_cavalo
    
    if modo_cavalo:
        modo_cavalo = False
        print("🛑 MODO CAVALO PARADO!")
        print("✅ Cavalo parou de correr")
        print("💡 Use Shift+3 para reativar")
        
        # Liberar teclas específicas do cavalo
        try:
            keyboard.release('shift')
            keyboard.release('f')
            keyboard.release('w')
            keyboard.release('s')
            keyboard.release('d')
        except:
            pass
    else:
        print("💡 Modo cavalo já está inativo")

def mostrar_status():
    """Mostra informações sobre o status atual"""
    global modo_automatico, contador_combos, modo_cavalo, contador_cavalo
    
    print(f"\n📊 STATUS DO MACRO:")
    print(f"   Combos executados: {contador_combos}")
    print(f"   Sequências de cavalo: {contador_cavalo}")
    print(f"   Modo automático: {'✅ ATIVO' if modo_automatico else '❌ INATIVO'}")
    print(f"   Modo cavalo: {'✅ ATIVO' if modo_cavalo else '❌ INATIVO'}")
    print(f"   Administrador: {'✅ SIM' if is_admin() else '❌ NÃO'}")

def parar_tudo():
    """Para tudo - modo automático, modo cavalo e sai"""
    global modo_automatico, modo_cavalo
    
    modo_automatico = False
    modo_cavalo = False
    print("\n🛑 FINALIZANDO APLICAÇÃO...")
    print("💡 Aguarde...")
    
    # Soltar teclas do macro (inclui W, S, D da sequência do cavalo)
    try:
        keyboard.release('shift')
        keyboard.release('q')
        keyboard.release('f')
        keyboard.release('w')
        keyboard.release('s')
        keyboard.release('d')
        keyboard.release('1')
        keyboard.release('2')
        keyboard.release('3')
        keyboard.release('4')
        keyboard.release('z')
        keyboard.release('x')
        keyboard.release('t')
        pyautogui.mouseUp(button='left')
        pyautogui.mouseUp(button='right')
    except:
        pass
    
    time.sleep(0.5)
    print("👋 Até mais!")
    sys.exit(0)

def parada_emergencia():
    """Parada de emergência - libera tudo imediatamente"""
    global modo_automatico, modo_cavalo
    
    modo_automatico = False
    modo_cavalo = False
    print("\n🚨 PARADA DE EMERGÊNCIA!")
    
    # Liberar teclas do macro (inclui W, S, D para sequência do cavalo)
    teclas_para_liberar = ['shift', 'ctrl', 'alt', 'q', 'f', 'w', 's', 'd', '1', '2', '3', '4', 'z', 'x', 't']
    for tecla in teclas_para_liberar:
        try:
            keyboard.release(tecla)
        except:
            pass
    
    # Liberar mouse
    try:
        pyautogui.mouseUp(button='left')
        pyautogui.mouseUp(button='right')
    except:
        pass
    
    print("✅ Todas as teclas liberadas!")
    print("💡 Aplicação ainda rodando - use Shift+X para sair")

# Configura os atalhos
keyboard.add_hotkey('shift+z', executar_macro)         # Executar macro uma vez
keyboard.add_hotkey('shift+1', ativar_modo_automatico) # Ativar modo automático
keyboard.add_hotkey('shift+2', desativar_modo_automatico) # Desativar modo automático (apenas pausa)
keyboard.add_hotkey('shift+3', toggle_modo_cavalo)     # Toggle modo cavalo (ativar/desativar)
keyboard.add_hotkey('ctrl+3', parar_modo_cavalo)       # Parar apenas modo cavalo
keyboard.add_hotkey('shift+4', mostrar_status)         # Mostrar status
keyboard.add_hotkey('shift+t', testar_teclas)          # Atalho de teste
keyboard.add_hotkey('shift+x', parar_tudo)             # Parar tudo e SAIR
keyboard.add_hotkey('esc', parada_emergencia)          # Parada de emergência (libera teclas)

print("✅ Macro carregado e pronto!")
print()
print("🎮 ATALHOS DISPONÍVEIS:")
print("   Shift + Z = 🎯 Executar macro uma vez")
print("   Shift + 1 = 🔄 ATIVAR modo automático")
print("   Shift + 2 = ⏸️  PAUSAR modo automático (não sai)")
print("   Shift + 3 = 🐎 TOGGLE modo cavalo (liga/desliga)")
print("   Ctrl  + 3 = 🛑 PARAR modo cavalo (só para)")
print("   Shift + 4 = 📊 Mostrar status")
print("   Shift + T = 🧪 Testar tecla individual") 
print("   Shift + X = 🛑 FINALIZAR aplicação (sair)")
print("   Esc       = 🚨 Emergência (libera teclas)")
print()
print("🎯 SEQUÊNCIA DO MACRO:")
print("   1. Shift + F")
print("   2. Shift + Clique Esquerdo (2s)")
print("   3. Shift + Q (2s)")
print("   4. Shift + Clique Direito (2s)")
print()
print("🐎 SEQUÊNCIA DO CAVALO:")
print("   1. Shift + W (iniciar corrida)")
print("   2. PADRÃO REPETITIVO (10x):")
print("      • F + W (2 segundos)")
print("      • S + D (0.5 segundos)")
print("   3. Shift mantido entre ciclos")
print()
print("🔄 MODO AUTOMÁTICO:")
print("   • Shift + 1 para ATIVAR")
print("   • Shift + 2 para PAUSAR (não finaliza)")
print("   • Shift + X para FINALIZAR aplicação") 
print("   • Executa o combo a cada 1 segundo")
print("   • Use Shift + 4 para ver quantos combos foram executados")
print()
print("🐎 MODO CAVALO:")
print("   • Shift + 3 para ATIVAR/DESATIVAR (toggle)")
print("   • Ctrl + 3 para PARAR cavalo (só para, não ativa)")
print("   • Executa padrão repetitivo para manter velocidade")
print("   • Cada ciclo: F+W (2s) → S+D (0.5s) → repete 10x")
print("   • Shift mantido entre ciclos para continuidade")
print("   • Use Shift + 4 para ver quantas sequências foram executadas")
print()
print("💡 DICAS:")
print("   • Mova o mouse para o canto superior esquerdo para parada de emergência")
print("   • O jogo DEVE estar em FOCO quando usar o macro")
print("   • Execute como administrador se não funcionar no jogo")

try:
    # Mantém o script em execução
    keyboard.wait()
except KeyboardInterrupt:
    modo_automatico = False
    modo_cavalo = False
    print("\n🛑 Macro interrompido pelo usuário")
    sys.exit(0)