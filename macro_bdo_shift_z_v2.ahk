; ========================================
;   MACRO BDO - AutoHotkey v2 (Shift+Z)
; ========================================
; Shift+Z = Executar macro
; Shift+X = Sair
; ========================================

; Configurações
SendMode("Input")
A_MaxHotkeysPerInterval := 200

; Notificação inicial
TrayTip("Macro BDO carregado!", "Shift+Z = Executar | Shift+X = Sair", 1)

; Função principal do macro
ExecutarMacro() {
    TrayTip("🎮 Executando macro...", "Aguarde a conclusão", 1)
    
    ; Aguardar para dar tempo de focar no jogo
    Sleep(500)
    
    ; ========== 1. Shift + F ==========
    Send("{Shift down}")
    Sleep(10)
    Send("{F}")
    Sleep(100)
    Send("{Shift up}")
    
    ; Aguardar 1 segundo
    Sleep(1000)
    
    ; ========== 2. Shift + Clique Esquerdo (2s) ==========
    Send("{Shift down}")
    Sleep(10)
    Click("down")
    Sleep(2000)  ; Segura por 2 segundos
    Click("up")
    Sleep(10)
    Send("{Shift up}")
    
    ; ========== 3. Shift + Q (2s) ==========
    Send("{Shift down}")
    Sleep(10)
    Send("{Q down}")
    Sleep(2000)  ; Segura por 2 segundos
    Send("{Q up}")
    Sleep(10)
    Send("{Shift up}")
    
    TrayTip("✅ Macro concluído!", "Sequência executada com sucesso", 1)
}

; Shift+Z para executar (igual ao Python)
+z:: {
    ExecutarMacro()
}

; Shift+X para sair
+x:: {
    TrayTip("🛑 Saindo...", "Macro finalizado", 1)
    Sleep(1000)
    ExitApp()
}

; Esc para parada de emergência
Esc:: {
    ; Soltar todas as teclas pressionadas
    Send("{Shift up}")
    Send("{Q up}")
    Send("{F up}")
    Click("up")
    TrayTip("⚠️ Interrompido!", "Parada de emergência executada", 1)
}

; Ctrl+C para sair alternativo
^c:: {
    ExitApp()
}


