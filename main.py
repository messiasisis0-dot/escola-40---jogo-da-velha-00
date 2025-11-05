def mostrar_vencedor():
    basic.pause(1000)
    radio.send_string("vit" + simbolo)
    textovitoria[2][1] = simbolo
    basic.show_string("" + (textovitoria[0][0]))
    basic.pause(3000)
    control.reset()

def on_button_pressed_a():
    global simbolo, indX, indY
    basic.show_icon(IconNames.NO)
    simbolo = "X"
    indX = 0
    indY = 0
    rotina1()
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_received_string(receivedString):
    global indX, indY, simbolo
    indX = parse_float(receivedString.char_at(0))
    indY = parse_float(receivedString.char_at(1))
    simbolo = receivedString.char_at(2)
    rotina1()
radio.on_received_string(on_received_string)

def on_button_pressed_b():
    global simbolo, indX, indY
    basic.show_string("O")
    simbolo = "O"
    indX = 0
    indY = 0
    rotina1()
input.on_button_pressed(Button.B, on_button_pressed_b)

def mostrar_empate():
    basic.pause(1000)
    radio.send_string("emp")
    basic.show_string("" + (textovitoria[0][0]))
    basic.pause(3000)
    control.reset()
def rotina1():
    global contjogada, indX, indY
    contjogada += 1
    tabuleiro[indX][indY] = simbolo
    if tabuleiro[indX][0] == simbolo and tabuleiro[indX][1] == simbolo and tabuleiro[indX][2] == simbolo:
        mostrar_vencedor()
    elif tabuleiro[0][indY] == simbolo and tabuleiro[1][indY] == simbolo and tabuleiro[2][indY] == simbolo:
        mostrar_vencedor()
    elif tabuleiro[0][0] == simbolo and tabuleiro[1][1] == simbolo and tabuleiro[2][2] == simbolo:
        mostrar_vencedor()
    elif tabuleiro[0][2] == simbolo and tabuleiro[1][1] == simbolo and tabuleiro[2][0] == simbolo:
        mostrar_vencedor()
    elif contjogada == 9:
        mostrar_empate()
    else:
        indX = 0
        indY = 0
simbolo = ""
indY = 0
indX = 0
textovitoria: List[List[str]] = []
tabuleiro: List[List[str]] = []
contjogada = 0
contjogada = 0
tabuleiro = [[" ", " ", " "], [" ", " ", " "], [" ", " ", " "]]
textovitoria = [["N", "E", "R"], ["W", "I", "N"], [" ", " ", " "]]
textoempate = [[" ", " ", " "], ["T", "I", "E"], [" ", " ", " "]]
indX = 0
indY = 0
simbolo = ""
radio.set_group(42)