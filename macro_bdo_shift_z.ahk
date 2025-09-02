; ========================================
;     MACRO BDO - SHIFT+Z (como Python)
; ========================================
; Shift+Z = Executar macro (igual ao Python)
; Shift+X = Sair
; ========================================

#NoEnv
#SingleInstance Force
#Persistent

SendMode Input
SetWorkingDir %A_ScriptDir%

TrayTip, Macro BDO, Shift+Z = Executar | Shift+X = Sair, 3, 1

; Shift+Z para executar (igual ao seu script Python)
+z::
    TrayTip, Macro BDO, 🎮 Executando macro..., 2, 1
    
    Sleep, 500
    
    ; 1. Shift + F
    Send, {Shift down}
    Sleep, 10
    Send, {F}
    Sleep, 100
    Send, {Shift up}
    
    ; Aguardar 1 segundo
    Sleep, 1000
    
    ; 2. Shift + Clique Esquerdo (2s)
    Send, {Shift down}
    Sleep, 10
    Click, down
    Sleep, 2000
    Click, up
    Sleep, 10
    Send, {Shift up}
    
    ; 3. Shift + Q (2s)
    Send, {Shift down}
    Sleep, 10
    Send, {Q down}
    Sleep, 2000
    Send, {Q up}
    Sleep, 10
    Send, {Shift up}
    
    TrayTip, Macro BDO, ✅ Macro concluído!, 2, 1
return

; Shift+X para sair
+x::
    TrayTip, Macro BDO, 🛑 Saindo..., 1, 1
    Sleep, 1000
    ExitApp
return

; Esc para emergência
Esc::
    Send, {Shift up}
    Send, {Q up}
    Send, {F up}
    Click, up
    TrayTip, Macro BDO, ⚠️ Interrompido!, 1, 1
return


