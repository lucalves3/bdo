; ========================================
;      MACRO BDO - TIMING AJUSTÁVEL
; ========================================
; F1 = Macro rápido
; F2 = Macro normal  
; F3 = Macro lento
; F4 = Sair
; ========================================

#NoEnv
#SingleInstance Force
#Persistent

SendMode Input
SetWorkingDir %A_ScriptDir%

TrayTip, Macro BDO, F1=Rápido | F2=Normal | F3=Lento | F4=Sair, 5, 1

; Função do macro com timing personalizado
ExecutarMacro(DelayMultiplier) {
    TrayTip, Macro BDO, 🎮 Executando macro..., 2, 1
    
    ; Delay inicial
    Sleep, 300 * DelayMultiplier
    
    ; 1. Shift + F
    Send, {Shift down}
    Sleep, 10 * DelayMultiplier
    Send, {F}
    Sleep, 50 * DelayMultiplier
    Send, {Shift up}
    
    ; Aguardar
    Sleep, 800 * DelayMultiplier
    
    ; 2. Shift + Clique Esquerdo
    Send, {Shift down}
    Sleep, 10 * DelayMultiplier
    Click, down
    Sleep, 1500 * DelayMultiplier
    Click, up
    Sleep, 10 * DelayMultiplier
    Send, {Shift up}
    
    ; 3. Shift + Q
    Send, {Shift down}
    Sleep, 10 * DelayMultiplier
    Send, {Q down}
    Sleep, 1500 * DelayMultiplier
    Send, {Q up}
    Sleep, 10 * DelayMultiplier
    Send, {Shift up}
    
    TrayTip, Macro BDO, ✅ Concluído!, 2, 1
}

; F1 = Macro rápido (0.5x timing)
F1::
    ExecutarMacro(0.5)
return

; F2 = Macro normal (1x timing)
F2::
    ExecutarMacro(1.0)
return

; F3 = Macro lento (2x timing)
F3::
    ExecutarMacro(2.0)
return

; F4 = Sair
F4::
    TrayTip, Macro BDO, 🛑 Saindo..., 1, 1
    Sleep, 1000
    ExitApp
return

; Ctrl+C para sair
^c::
    ExitApp
return

; Esc para parar
Esc::
    Send, {Shift up}
    Send, {Q up}
    Send, {F up}
    Click, up
    TrayTip, Macro BDO, ⚠️ Parado!, 1, 1
return


