#ver = verificar
#Não é uma boa prática colocar inputs dentro de funções 
def verificar_int(entrada):
    while True:
        if (not entrada.isdigit()):
            print("O tipo do dado informado não é um número.")
            entrada = input("Informe novamente o valor: ")    
        else:
            return int(entrada)
    
def verificar_qntLinhas(entrada):
    while True:
        num_linhas = verificar_int(entrada)
        if(num_linhas != 5 and num_linhas != 10):
            print("A quantidade de linhas informada não é válida. Escolha o valor 5 ou o valor 10 para o tamanho do tabuleiro.")
            num_linhas = verificar_int(input("Informe novamente o valor: "))
        else:
            return num_linhas
        
def verificar_qntNavios(entrada):
    while True:
        num_linhas = verificar_int(entrada)
        if(num_linhas < 5 or num_linhas > 49):
            print("A quantidade de navios informada não é válida.")
            num_linhas = verificar_int(input("Escolha um valor no intervalo de 5 e 50."))
        else:
            return num_linhas


def cria_matriz(num_lin, value = "o"):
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
        ind_linha = verificar_int(input(f"Informe o índice da linha em que o navio {i + 1} será colocado: "))
        ind_coluna = verificar_int(input(f"Informe o índice da coluna em que o navio {i + 1} será colocado: "))
        matriz_jogada_jogador[ind_linha - 1][ind_coluna - 1] = "navio"

def count_navios(matriz):
    count = 0
    for linha in range(len(matriz)):
        for coluna in range(10):
            if(coluna == "navio"):
                count += 1
    return count
#def ataque_jogador(linha, coluna):


#tenho que verificar que os navios não podem ser colocados na mesma posição
#fazer função para os acertos nas jogadas
#fazer função para os erros nas jogadas