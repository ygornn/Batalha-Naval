#ver = verificar
def input_int():
    val = input("Informe o valor: ")
    if (not val.isdigit()):
        print("O valor do dado informado não é um número.")
        val = input("Digite novamente o valor: ")
    else:
        return int(val)
    
def ver_quantidade_linhas():
    input_usuario = input_int()
    
    if(input_usuario != 5 and input_usuario != 10):
        print("A quantidade de linhas do tabuleiro informada é inválida.")
        input_usuario = input("Selecione novamente a quantidade de linhas do tabuleiro (digite o valor 5 ou o valor 10): ")

    return input_usuario

def ver_quantidade_navios():
    input_usuario = input_int()

    if(input_usuario < 5 or input_usuario > 50):
        print("A quantidade de embarcações informada é inválida.")
        input_usuario = input("Informe um valor de embarcações entre 5 e 49")

    return input_usuario

def cria_matriz(num_lin, value = f"o"):
    matriz = []
    for linhas in range(num_lin):
        matriz.append([])
        for colunas in range(10):
            matriz[linhas].append(value)
    return matriz

def print_matriz(matriz):
    for i, values in enumerate(matriz):
        print(values)

def matriz_exemplo(num_lin):
    matriz = []
    for linhas in range(num_lin):
        matriz.append([])
        for colunas in range(10):
            matriz[linhas].append(f"({linhas + 1}, {colunas + 1})")
        print(matriz[linhas])

def cria_jogada(num_navios, matriz_jogada_jogador):
    for i in range(num_navios):
        print(f"Informe o índice da linha em que o navio {i + 1} será colocado: ")
        ind_linha = input_int() - 1

        print(f"Informe o índice da coluna em que o navio {i + 1} será colocado: ")
        ind_coluna = input_int() - 1
        matriz_jogada_jogador[ind_linha][ind_coluna] = "navio"
    #trocar esse método de inserção de elementos dentro da matriz pelo uso do método split, já que isso melhorará a execução do jogo

#def ataque_jogador(linha, coluna):


#tenho que verificar que os navios não podem ser colocados na mesma posição
#fazer função para os acertos nas jogadas
#fazer função para os erros nas jogadas