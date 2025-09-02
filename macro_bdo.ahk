; ========================================
;           MACRO BDO - AutoHotkey
; ========================================
; Criado para contornar XIGNCODE3
; F1 = Executar macro
; F2 = Sair
; ========================================

#NoEnv
#SingleInstance Force
#Persistent

; Configurações
SendMode Input
SetWorkingDir %A_ScriptDir%

; Mostrar mensagem inicial
TrayTip, Macro BDO, F1 = Executar | F2 = Sair, 3, 1

; Atalho F1 para executar macro
F1::
    ; Verificar se o jogo está em foco
    WinGetActiveTitle, ActiveWindow
    
    ; Mostrar que o macro está executando
    TrayTip, Macro BDO, Executando macro..., 2, 1
    
    ; Aguardar um pouco para focar no jogo
    Sleep, 500
    
    ; Sequência 1: Shift + F
    Send, {Shift down}
    Sleep, 10
    Send, {F}
    Sleep, 100
    Send, {Shift up}
    
    ; Aguardar 1 segundo
    Sleep, 1000
    
    ; Sequência 2: Shift + Clique Esquerdo (2s)
    Send, {Shift down}
    Sleep, 10
    Click, down
    Sleep, 2000
    Click, up
    Sleep, 10
    Send, {Shift up}
    
    ; Sequência 3: Shift + Q (2s)
    Send, {Shift down}
    Sleep, 10
    Send, {Q down}
    Sleep, 2000
    Send, {Q up}
    Sleep, 10
    Send, {Shift up}
    
    ; Mostrar conclusão
    TrayTip, Macro BDO, Macro concluído!, 2, 1
return

; F2 para sair
F2::
    TrayTip, Macro BDO, Saindo..., 1, 1
    Sleep, 1000
    ExitApp
return

; Ctrl+Shift+Q para sair (alternativo)
^+q::
    ExitApp
return

; Esc para parar qualquer execução
Esc::
    Send, {Shift up}
    Send, {Q up}
    Send, {F up}
    Click, up
    TrayTip, Macro BDO, Execução interrompida, 1, 1
return


