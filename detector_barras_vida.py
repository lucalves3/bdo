import cv2
import numpy as np
import pyautogui
import time

print("========================================")
print("   DETECTOR DE BARRAS DE VIDA - BDO")
print("========================================")
print("🎯 Detecta monstros pela barra de vida")
print("🔍 Análise visual em tempo real")
print("========================================")

def capturar_tela():
    """Captura a tela atual"""
    screenshot = pyautogui.screenshot()
    # Converter PIL para numpy array (OpenCV format)
    frame = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)
    return frame

def detectar_barras_vida_vermelhas(frame):
    """
    Detecta barras de vida vermelhas dos monstros
    Barras típicas no BDO: pequenas, retangulares, vermelhas
    """
    # Converter para HSV (melhor para detecção de cor)
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    
    # Range de cores para vermelho (barras de vida)
    # HSV ranges para vermelho podem ser em duas faixas
    lower_red1 = np.array([0, 120, 70])    # Vermelho baixo
    upper_red1 = np.array([10, 255, 255])
    
    lower_red2 = np.array([170, 120, 70])  # Vermelho alto
    upper_red2 = np.array([180, 255, 255])
    
    # Criar máscaras para ambas as faixas de vermelho
    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
    
    # Combinar as duas máscaras
    mask = mask1 + mask2
    
    return mask

def filtrar_barras_validas(mask):
    """
    Filtra contornos que parecem barras de vida reais
    """
    # Encontrar contornos
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    barras_validas = []
    
    for contour in contours:
        # Calcular área e dimensões
        area = cv2.contourArea(contour)
        x, y, w, h = cv2.boundingRect(contour)
        
        # Filtros para barras de vida típicas:
        # 1. Área mínima e máxima
        if area < 50 or area > 2000:
            continue
        
        # 2. Proporção (barras são mais largas que altas)
        aspect_ratio = w / h if h > 0 else 0
        if aspect_ratio < 2 or aspect_ratio > 15:  # Barras são retangulares
            continue
        
        # 3. Tamanho mínimo
        if w < 20 or h < 3:
            continue
        
        # 4. Tamanho máximo (evitar UI elements grandes)
        if w > 200 or h > 30:
            continue
        
        # Centro da barra (posição do monstro)
        center_x = x + w // 2
        center_y = y + h // 2
        
        barra_info = {
            'center': (center_x, center_y),
            'bbox': (x, y, w, h),
            'area': area,
            'aspect_ratio': aspect_ratio
        }
        
        barras_validas.append(barra_info)
    
    return barras_validas

def detectar_barras_vida_amarelas(frame):
    """
    Detecta barras de vida amarelas (monstros neutros/elite)
    """
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    
    # Range para amarelo
    lower_yellow = np.array([20, 100, 100])
    upper_yellow = np.array([30, 255, 255])
    
    mask = cv2.inRange(hsv, lower_yellow, upper_yellow)
    return mask

def contar_monstros_na_tela():
    """
    Função principal - detecta e conta monstros
    """
    # Capturar tela
    frame = capturar_tela()
    
    # Detectar barras vermelhas (monstros hostis)
    mask_red = detectar_barras_vida_vermelhas(frame)
    barras_vermelhas = filtrar_barras_validas(mask_red)
    
    # Detectar barras amarelas (monstros neutros/elite)
    mask_yellow = detectar_barras_vida_amarelas(frame)
    barras_amarelas = filtrar_barras_validas(mask_yellow)
    
    return {
        'vermelhas': barras_vermelhas,
        'amarelas': barras_amarelas,
        'total': len(barras_vermelhas) + len(barras_amarelas)
    }

def visualizar_deteccao(salvar_imagem=False):
    """
    Função para debug - mostra o que está sendo detectado
    """
    print("🔍 Iniciando visualização da detecção...")
    print("💡 Pressione 'q' para sair")
    
    frame = capturar_tela()
    height, width = frame.shape[:2]
    
    # Detectar barras
    mask_red = detectar_barras_vida_vermelhas(frame)
    barras_vermelhas = filtrar_barras_validas(mask_red)
    
    # Desenhar retângulos nas barras detectadas
    frame_debug = frame.copy()
    
    for barra in barras_vermelhas:
        x, y, w, h = barra['bbox']
        center = barra['center']
        
        # Desenhar retângulo verde em volta da barra
        cv2.rectangle(frame_debug, (x, y), (x + w, y + h), (0, 255, 0), 2)
        
        # Desenhar ponto no centro
        cv2.circle(frame_debug, center, 5, (0, 0, 255), -1)
        
        # Mostrar informações
        info_text = f"A:{int(barra['area'])}"
        cv2.putText(frame_debug, info_text, (x, y-5), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
    
    # Mostrar contador
    contador_text = f"Monstros detectados: {len(barras_vermelhas)}"
    cv2.putText(frame_debug, contador_text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    
    if salvar_imagem:
        cv2.imwrite('deteccao_debug.png', frame_debug)
        print("💾 Imagem salva como 'deteccao_debug.png'")
    
    # Redimensionar para caber na tela
    if width > 1200:
        scale = 1200 / width
        new_width = int(width * scale)
        new_height = int(height * scale)
        frame_debug = cv2.resize(frame_debug, (new_width, new_height))
    
    cv2.imshow('Detecção de Barras de Vida', frame_debug)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    
    return len(barras_vermelhas)

def escolher_melhor_alvo(barras):
    """
    Escolhe o melhor alvo baseado em critérios
    """
    if not barras:
        return None
    
    # Pegar posição atual do mouse como referência
    mouse_x, mouse_y = pyautogui.position()
    
    # Calcular distâncias e escolher o mais próximo
    melhor_barra = None
    menor_distancia = float('inf')
    
    for barra in barras:
        center_x, center_y = barra['center']
        distancia = ((center_x - mouse_x) ** 2 + (center_y - mouse_y) ** 2) ** 0.5
        
        if distancia < menor_distancia:
            menor_distancia = distancia
            melhor_barra = barra
    
    return melhor_barra

def testar_deteccao_continua():
    """
    Teste contínuo da detecção
    """
    print("🔄 Iniciando detecção contínua...")
    print("💡 Pressione Ctrl+C para parar")
    
    try:
        while True:
            resultado = contar_monstros_na_tela()
            
            print(f"📊 Monstros detectados: {resultado['total']} "
                  f"(Vermelhos: {len(resultado['vermelhas'])}, "
                  f"Amarelos: {len(resultado['amarelas'])})")
            
            # Se há monstros, mostrar posição do melhor alvo
            if resultado['vermelhas']:
                melhor_alvo = escolher_melhor_alvo(resultado['vermelhas'])
                if melhor_alvo:
                    x, y = melhor_alvo['center']
                    print(f"🎯 Melhor alvo em: ({x}, {y})")
            
            time.sleep(1)  # Atualizar a cada segundo
            
    except KeyboardInterrupt:
        print("\n🛑 Detecção interrompida")

if __name__ == "__main__":
    print("🎮 OPÇÕES DE TESTE:")
    print("1 - Visualizar detecção (uma foto)")
    print("2 - Detecção contínua")
    print("3 - Salvar imagem com detecção")
    
    try:
        opcao = input("Escolha (1-3): ").strip()
        
        if opcao == "1":
            count = visualizar_deteccao()
            print(f"✅ Detectados {count} monstros")
        elif opcao == "2":
            testar_deteccao_continua()
        elif opcao == "3":
            count = visualizar_deteccao(salvar_imagem=True)
            print(f"✅ Detectados {count} monstros e imagem salva")
        else:
            print("❌ Opção inválida")
            
    except Exception as e:
        print(f"❌ Erro: {e}")
        input("Pressione Enter para sair...")


