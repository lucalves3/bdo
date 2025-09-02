; ========================================
;        MACRO BDO - VERSÃO COMPLETA
; ========================================
; Com todas as funcionalidades e opções
; ========================================

#NoEnv
#SingleInstance Force
#Persistent
#MaxHotkeysPerInterval 200

SendMode Input
SetWorkingDir %A_ScriptDir%

; Variáveis globais
MacroAtivo := false
ContadorExecucoes := 0

; Mostrar janela de instruções ao iniciar
MsgBox, 64, Macro BDO - Instruções, 
(
🎮 MACRO BDO CARREGADO!

ATALHOS DISPONÍVEIS:
• F1 = Executar macro uma vez
• F2 = Modo automático (repete)
• F3 = Parar modo automático
• F5 = Mostrar status
• F12 = Sair

SEQUÊNCIA DO MACRO:
1. Shift + F
2. Aguarda 1 segundo
3. Shift + Clique Esquerdo (2s)
4. Shift + Q (2s)

Boa sorte no BDO! 🗡️
)

TrayTip, Macro BDO, ✅ Carregado! F1=Executar | F12=Sair, 3, 1

; Função principal do macro
ExecutarMacroBDO() {
    global ContadorExecucoes
    ContadorExecucoes++
    
    TrayTip, Macro BDO, 🎮 Executando macro #%ContadorExecucoes%..., 2, 1
    
    ; Aguardar para focar no jogo
    Sleep, 300
    
    ; ========== SEQUÊNCIA 1: Shift + F ==========
    Send, {Shift down}
    Sleep, 15
    Send, {F}
    Sleep, 80
    Send, {Shift up}
    
    ; Aguardar 1 segundo
    Sleep, 1000
    
    ; ========== SEQUÊNCIA 2: Shift + Clique ==========
    Send, {Shift down}
    Sleep, 15
    Click, down
    Sleep, 2000  ; Segura por 2 segundos
    Click, up
    Sleep, 15
    Send, {Shift up}
    
    ; ========== SEQUÊNCIA 3: Shift + Q ==========
    Send, {Shift down}
    Sleep, 15
    Send, {Q down}
    Sleep, 2000  ; Segura por 2 segundos
    Send, {Q up}
    Sleep, 15
    Send, {Shift up}
    
    TrayTip, Macro BDO, ✅ Macro #%ContadorExecucoes% concluído!, 2, 1
}

; F1 = Executar macro uma vez
F1::
    ExecutarMacroBDO()
return

; F2 = Modo automático (repete a cada 10 segundos)
F2::
    if (!MacroAtivo) {
        MacroAtivo := true
        TrayTip, Macro BDO, 🔄 Modo automático ATIVADO!, 3, 1
        SetTimer, MacroAutomatico, 10000  ; A cada 10 segundos
    }
return

; F3 = Parar modo automático
F3::
    if (MacroAtivo) {
        MacroAtivo := false
        SetTimer, MacroAutomatico, Off
        TrayTip, Macro BDO, 🛑 Modo automático PARADO!, 2, 1
    }
return

; Timer para modo automático
MacroAutomatico:
    if (MacroAtivo) {
        ExecutarMacroBDO()
    }
return

; F5 = Mostrar status
F5::
    StatusMsg := "📊 STATUS DO MACRO:`n"
    StatusMsg .= "Execuções: " . ContadorExecucoes . "`n"
    StatusMsg .= "Modo automático: " . (MacroAtivo ? "✅ ATIVO" : "❌ INATIVO") . "`n"
    StatusMsg .= "Script: ✅ RODANDO"
    
    MsgBox, 64, Status - Macro BDO, %StatusMsg%
return

; F12 = Sair
F12::
    MsgBox, 36, Sair - Macro BDO, Deseja realmente sair do macro?
    IfMsgBox Yes
    {
        TrayTip, Macro BDO, 👋 Saindo... Até mais!, 2, 1
        Sleep, 2000
        ExitApp
    }
return

; Ctrl+Shift+Q = Sair (alternativo)
^+q::
    ExitApp
return

; Esc = Parada de emergência
Esc::
    ; Soltar todas as teclas
    Send, {Shift up}
    Send, {Q up}
    Send, {F up}
    Send, {Ctrl up}
    Send, {Alt up}
    Click, up
    
    ; Parar modo automático se estiver ativo
    if (MacroAtivo) {
        MacroAtivo := false
        SetTimer, MacroAutomatico, Off
    }
    
    TrayTip, Macro BDO, ⚠️ PARADA DE EMERGÊNCIA!, 2, 1
return

; Reload script com Ctrl+R
^r::
    TrayTip, Macro BDO, 🔄 Recarregando script..., 1, 1
    Sleep, 1000
    Reload
return


