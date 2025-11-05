function mostrar_vencedor () {
    basic.pause(1000)
    radio.sendString("vit" + simbolo)
    texto_vitoria[0] = " " + simbolo + " "
    basic.showString(texto_vitoria[0].charAt(0))
    basic.pause(3000)
    control.reset()
}
input.onButtonPressed(Button.A, function () {
    basic.showIcon(IconNames.No)
    simbolo = "X"
    ind_j = 0
    ind_k = 0
    rotina1()
})
radio.onReceivedString(function (receivedString) {
    ind_j = parseFloat(receivedString.charAt(0))
    ind_k = parseFloat(receivedString.charAt(1))
    simbolo = receivedString.charAt(2)
    rotina1()
})
input.onButtonPressed(Button.B, function () {
    basic.showString("O")
    simbolo = "O"
    ind_j = 0
    ind_k = 0
    rotina1()
})
function mostrar_empate () {
    basic.pause(1000)
    radio.sendString("emp")
    basic.showString(texto_empate[0].charAt(0))
    basic.pause(3000)
    control.reset()
}
function rotina1 () {
    cont_jogada += 1
    tabuleiro[ind_j][ind_k] = simbolo
    // checa linha
    // checa coluna
    // diagonal principal
    // diagonal secundaria
    if (tabuleiro[ind_j][0] == simbolo && tabuleiro[ind_j][1] == simbolo && tabuleiro[ind_j][2] == simbolo) {
        mostrar_vencedor()
    } else if (tabuleiro[0][ind_k] == simbolo && tabuleiro[1][ind_k] == simbolo && tabuleiro[2][ind_k] == simbolo) {
        mostrar_vencedor()
    } else if (tabuleiro[0][0] == simbolo && tabuleiro[1][1] == simbolo && tabuleiro[2][2] == simbolo) {
        mostrar_vencedor()
    } else if (tabuleiro[0][2] == simbolo && tabuleiro[1][1] == simbolo && tabuleiro[2][0] == simbolo) {
        mostrar_vencedor()
    } else if (cont_jogada == 9) {
        mostrar_empate()
    } else {
    	
    }
}
let simbolo = ""
let ind_k = 0
let ind_j = 0
let texto_empate: string[] = []
let texto_vitoria: string[] = []
let tabuleiro: string[][] = []
let cont_jogada = 0
cont_jogada = 0
tabuleiro = [["", "", ""], ["", "", ""], ["", "", ""]]
texto_vitoria = ["", "VEN", "CEU"]
texto_empate = ["DEU", "VE ", "LHA"]
ind_j = 0
ind_k = 0
simbolo = ""
radio.setGroup(42)
