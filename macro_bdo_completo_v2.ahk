; ========================================
;    MACRO BDO - COMPLETO (AutoHotkey v2)
; ========================================
; F1 = Executar uma vez
; F2 = Modo automático
; F3 = Parar automático  
; F5 = Status
; F12 = Sair
; ========================================

; Configurações
SendMode("Input")
A_MaxHotkeysPerInterval := 200

; Variáveis globais
global MacroAtivo := false
global ContadorExecucoes := 0
global TimerMacro := ""

; Mostrar instruções iniciais
MsgBox("🎮 MACRO BDO CARREGADO!`n`n" .
       "ATALHOS:`n" .
       "• F1 = Executar macro uma vez`n" .
       "• F2 = Modo automático (repete)`n" .
       "• F3 = Parar modo automático`n" .
       "• F5 = Mostrar status`n" .
       "• F12 = Sair`n`n" .
       "SEQUÊNCIA:`n" .
       "1. Shift + F`n" .
       "2. Aguarda 1 segundo`n" .
       "3. Shift + Clique Esquerdo (2s)`n" .
       "4. Shift + Q (2s)`n`n" .
       "Boa sorte no BDO! 🗡️", "Macro BDO - Instruções")

TrayTip("✅ Macro carregado!", "F1=Executar | F12=Sair", 1)

; Função principal do macro
ExecutarMacroBDO() {
    global ContadorExecucoes
    ContadorExecucoes++
    
    TrayTip("🎮 Executando macro #" . ContadorExecucoes, "Aguarde...", 1)
    
    ; Aguardar para focar no jogo
    Sleep(300)
    
    ; ========== SEQUÊNCIA 1: Shift + F ==========
    Send("{Shift down}")
    Sleep(15)
    Send("{F}")
    Sleep(80)
    Send("{Shift up}")
    
    ; Aguardar 1 segundo
    Sleep(1000)
    
    ; ========== SEQUÊNCIA 2: Shift + Clique ==========
    Send("{Shift down}")
    Sleep(15)
    Click("down")
    Sleep(2000)  ; Segura por 2 segundos
    Click("up")
    Sleep(15)
    Send("{Shift up}")
    
    ; ========== SEQUÊNCIA 3: Shift + Q ==========
    Send("{Shift down}")
    Sleep(15)
    Send("{Q down}")
    Sleep(2000)  ; Segura por 2 segundos
    Send("{Q up}")
    Sleep(15)
    Send("{Shift up}")
    
    TrayTip("✅ Macro #" . ContadorExecucoes . " concluído!", "Sucesso", 1)
}

; Função para modo automático
MacroAutomatico() {
    global MacroAtivo
    if (MacroAtivo) {
        ExecutarMacroBDO()
    }
}

; F1 = Executar macro uma vez
F1:: {
    ExecutarMacroBDO()
}

; F2 = Modo automático
F2:: {
    global MacroAtivo, TimerMacro
    if (!MacroAtivo) {
        MacroAtivo := true
        TrayTip("🔄 Modo automático ATIVADO!", "Repetindo a cada 10 segundos", 1)
        TimerMacro := SetTimer(MacroAutomatico, 10000)  ; A cada 10 segundos
    }
}

; F3 = Parar modo automático
F3:: {
    global MacroAtivo, TimerMacro
    if (MacroAtivo) {
        MacroAtivo := false
        if (TimerMacro) {
            TimerMacro.Delete()
        }
        TrayTip("🛑 Modo automático PARADO!", "Execução manual disponível", 1)
    }
}

; F5 = Mostrar status
F5:: {
    global MacroAtivo, ContadorExecucoes
    StatusMsg := "📊 STATUS DO MACRO:`n`n" .
                 "Execuções: " . ContadorExecucoes . "`n" .
                 "Modo automático: " . (MacroAtivo ? "✅ ATIVO" : "❌ INATIVO") . "`n" .
                 "Script: ✅ RODANDO"
    
    MsgBox(StatusMsg, "Status - Macro BDO")
}

; F12 = Sair
F12:: {
    result := MsgBox("Deseja realmente sair do macro?", "Sair - Macro BDO", "YesNo")
    if (result = "Yes") {
        TrayTip("👋 Saindo...", "Até mais!", 1)
        Sleep(2000)
        ExitApp()
    }
}

; Ctrl+Shift+Q = Sair (alternativo)
^+q:: {
    ExitApp()
}

; Esc = Parada de emergência
Esc:: {
    global MacroAtivo, TimerMacro
    
    ; Soltar todas as teclas
    Send("{Shift up}")
    Send("{Q up}")
    Send("{F up}")
    Send("{Ctrl up}")
    Send("{Alt up}")
    Click("up")
    
    ; Parar modo automático se estiver ativo
    if (MacroAtivo) {
        MacroAtivo := false
        if (TimerMacro) {
            TimerMacro.Delete()
        }
    }
    
    TrayTip("⚠️ PARADA DE EMERGÊNCIA!", "Tudo interrompido", 1)
}

; Ctrl+R = Recarregar script
^r:: {
    TrayTip("🔄 Recarregando...", "Aguarde", 1)
    Sleep(1000)
    Reload()
}


