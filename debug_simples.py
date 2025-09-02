import keyboard
import pyautogui
import time
import sys
import ctypes

print("========================================")
print("    DIAGNÓSTICO SIMPLES - MACRO BDO")
print("========================================")

def verificar_admin():
    try:
        is_admin = ctypes.windll.shell32.IsUserAnAdmin()
        print(f"🔒 Executando como Admin: {'✅ SIM' if is_admin else '❌ NÃO'}")
        if not is_admin:
            print("💡 DICA: Execute como administrador se não funcionar")
        return is_admin
    except:
        print("❌ Erro ao verificar permissões")
        return False

def teste_keyboard():
    print("\n🧪 TESTANDO MÉTODO KEYBOARD:")
    print("Em 3 segundos vou pressionar 'F' usando keyboard...")
    print("🔥 FOQUE NO JOGO AGORA!")
    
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

def teste_pyautogui():
    print("\n🧪 TESTANDO MÉTODO PYAUTOGUI:")
    print("Em 3 segundos vou pressionar 'F' usando pyautogui...")
    print("🔥 FOQUE NO JOGO AGORA!")
    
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

def teste_windows_api():
    print("\n🧪 TESTANDO WINDOWS API:")
    print("Em 3 segundos vou pressionar 'F' usando Windows API...")
    print("🔥 FOQUE NO JOGO AGORA!")
    
    for i in range(3, 0, -1):
        print(f"   {i}...")
        time.sleep(1)
    
    try:
        user32 = ctypes.windll.user32
        # F key = 0x46
        user32.keybd_event(0x46, 0, 0, 0)  # Press
        time.sleep(0.1)
        user32.keybd_event(0x46, 0, 2, 0)  # Release (KEYEVENTF_KEYUP = 2)
        print("✅ Windows API keybd_event executado")
        return True
    except Exception as e:
        print(f"❌ Erro: {e}")
        return False

def teste_macro_completo():
    print("\n🎮 TESTANDO MACRO COMPLETO:")
    print("Em 5 segundos vou executar o macro completo...")
    print("🔥 FOQUE NO JOGO E PREPARE-SE!")
    
    for i in range(5, 0, -1):
        print(f"   {i}...")
        time.sleep(1)
    
    try:
        print("Executando: Shift + F")
        keyboard.press('shift')
        keyboard.press('f')
        time.sleep(0.1)
        keyboard.release('f')
        keyboard.release('shift')
        
        time.sleep(1)
        
        print("Executando: Shift + Clique Esquerdo (2s)")
        keyboard.press('shift')
        pyautogui.mouseDown(button='left')
        time.sleep(2)
        pyautogui.mouseUp(button='left')
        keyboard.release('shift')
        
        print("Executando: Shift + Q (2s)")
        keyboard.press('shift')
        keyboard.press('q')
        time.sleep(2)
        keyboard.release('q')
        keyboard.release('shift')
        
        print("✅ Macro completo executado!")
        return True
    except Exception as e:
        print(f"❌ Erro no macro: {e}")
        return False

def verificar_problemas_comuns():
    print("\n🔍 PROBLEMAS COMUNS NO BDO:")
    print("1. ❌ XIGNCODE3 (Anti-cheat do BDO)")
    print("   - Bloqueia automação de teclas")
    print("   - Solução: Usar métodos de baixo nível")
    print()
    print("2. ❌ Jogo não está em foco")
    print("   - Clique na janela do jogo antes de usar")
    print("   - Alt+Tab para o jogo")
    print()
    print("3. ❌ Modo janela vs tela cheia")
    print("   - Teste em modo janela primeiro")
    print("   - Alguns métodos não funcionam em tela cheia")
    print()
    print("4. ❌ Permissões insuficientes")
    print("   - Execute como administrador")
    print("   - Antivírus pode bloquear")

def menu():
    verificar_admin()
    
    while True:
        print("\n" + "="*40)
        print("MENU DE TESTES:")
        print("1. Testar keyboard (método atual)")
        print("2. Testar pyautogui")
        print("3. Testar Windows API")
        print("4. Testar macro completo")
        print("5. Ver problemas comuns")
        print("6. Executar todos os testes")
        print("0. Sair")
        print("="*40)
        
        try:
            escolha = input("Escolha (0-6): ").strip()
            
            if escolha == '1':
                teste_keyboard()
            elif escolha == '2':
                teste_pyautogui()
            elif escolha == '3':
                teste_windows_api()
            elif escolha == '4':
                teste_macro_completo()
            elif escolha == '5':
                verificar_problemas_comuns()
            elif escolha == '6':
                print("\n🔄 EXECUTANDO TODOS OS TESTES:")
                teste_keyboard()
                time.sleep(2)
                teste_pyautogui()
                time.sleep(2)
                teste_windows_api()
                time.sleep(2)
            elif escolha == '0':
                print("Saindo...")
                break
            else:
                print("❌ Opção inválida!")
        except KeyboardInterrupt:
            print("\nSaindo...")
            break

if __name__ == "__main__":
    menu()


