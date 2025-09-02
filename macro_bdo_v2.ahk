; ========================================
;     MACRO BDO - AutoHotkey v2
; ========================================
; F1 = Executar macro
; F2 = Sair
; ========================================

; Configurações
SendMode("Input")
A_MaxHotkeysPerInterval := 200

; Mostrar notificação inicial
TrayTip("Macro BDO carregado!", "F1 = Executar | F2 = Sair", 1)

; Função do macro
ExecutarMacro() {
    TrayTip("Executando macro...", "🎮 Aguarde", 1)
    
    ; Aguardar para focar no jogo
    Sleep(500)
    
    ; 1. Shift + F
    Send("{Shift down}")
    Sleep(10)
    Send("{F}")
    Sleep(100)
    Send("{Shift up}")
    
    ; Aguardar 1 segundo
    Sleep(1000)
    
    ; 2. Shift + Clique Esquerdo (2s)
    Send("{Shift down}")
    Sleep(10)
    Click("down")
    Sleep(2000)
    Click("up")
    Sleep(10)
    Send("{Shift up}")
    
    ; 3. Shift + Q (2s)
    Send("{Shift down}")
    Sleep(10)
    Send("{Q down}")
    Sleep(2000)
    Send("{Q up}")
    Sleep(10)
    Send("{Shift up}")
    
    TrayTip("Macro concluído!", "✅ Sucesso", 1)
}

; F1 para executar macro
F1:: {
    ExecutarMacro()
}

; F2 para sair
F2:: {
    TrayTip("Saindo...", "👋 Até mais!", 1)
    Sleep(1000)
    ExitApp()
}

; Esc para parada de emergência
Esc:: {
    Send("{Shift up}")
    Send("{Q up}")
    Send("{F up}")
    Click("up")
    TrayTip("Interrompido!", "⚠️ Parada de emergência", 1)
}


