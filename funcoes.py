#O QUE FALTA:
#tenho que verificar que os navios não podem ser colocados na mesma posição
#tenho que verificar que a quantidade de navios do computador seja igual a do jogador, nunca menor
#fazer função para os acertos nas jogadas
#fazer função para os erros nas jogadas
#fazer função para randomizar quem começará atacando (computador ou jogador)

import random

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
        
# def verificar_qntNavios(entrada):
#     while True:
#         num_linhas = verificar_int(entrada)
#         if(num_linhas < 5 or num_linhas > 49):
#             print("A quantidade de navios informada não é válida.")
#             num_linhas = verificar_int(input("Escolha um valor no intervalo de 5 e 50."))
#         else:
#             return num_linhas

def criar_matriz(num_lin, value = "o"):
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

def adicionar_navios_jogador(matriz_jogador):
    #I have to add a verification to catch if the number digited is valid
    for i in range(5):
        ind_linha = verificar_int(input(f"Informe o índice da linha em que o navio {i + 1} será colocado: "))
        ind_coluna = verificar_int(input(f"Informe o índice da coluna em que o navio {i + 1} será colocado: "))
        matriz_jogador[ind_linha - 1][ind_coluna - 1] = "navio"
    return matriz_jogador

def adicionar_navios_computador(num_lin, matriz_computador):
    for i in range(5):
        linha = random.randint(0, num_lin - 1)
        coluna = random.randint(0, 9)
        matriz_computador[linha][coluna] = "navio"
    return matriz_computador

def contar_navios(matriz):
    navios = 0
    for i in range(len(matriz)):
        navios += matriz[i].count("navio")
    return navios

def mostrar_feedback(feedback_jogador, feedback_computador, matriz_jogador, matriz_computador):

    print("Tabuleiro do Computador")
    print_matriz(feedback_computador)
    print("-"*50)
    print(f"Embarcações restantes: {contar_navios(matriz_computador)}")
    print("\n")

    print("Tabuleiro do Jogador")
    print_matriz(feedback_jogador)
    print("-"*50)
    print(f"Embarcações restantes: {contar_navios(matriz_jogador)}")
    #print(matriz_computador)

def ataque_jogador(feedback_computador, matriz_computador):

    print("Turno do Jogador:")
    linha = verificar_int(input("Informe o índice da linha que deseja atacar: ")) - 1
    coluna = verificar_int(input("Informe o índice da coluna que deseja atacar: ")) - 1

    print("\n")
    if(matriz_computador[linha][coluna] == "navio"):
        print("Parabéns! Você acertou um navio do computador!")
        matriz_computador[linha][coluna] = "X"
        feedback_computador[linha][coluna] = "X"

    elif(matriz_computador[linha][coluna] == "o"):
        print("Você não acertou nenhuma embarcação nessa jogada.")
        matriz_computador[linha][coluna] = "0"
        feedback_computador[linha][coluna] = "0"
    else:
        print("Você já atacou essa posição!")

    return matriz_computador

def ataque_computador(feedback_jogador, matriz_jogador):
    print("\n")

    print("Turno do Computador:")
    linha = random.randint(0, len(matriz_jogador) -1)
    coluna = random.randint(0, 9)
    print(f"O computador atacou a linha com o índice: {linha + 1}")
    print(f"O computador atacou a coluna com o índice: {coluna + 1}\n")

    if(matriz_jogador[linha][coluna] == "navio"):
        print("O computador acertou um navio do jogador!")
        matriz_jogador[linha][coluna] = "X"
        feedback_jogador[linha][coluna] = "X"

    elif(matriz_jogador[linha][coluna] == "o"):
        print("O computador não acertou nenhuma embarcação nessa jogada.")
        matriz_jogador[linha][coluna] = "0"
        feedback_jogador[linha][coluna] = "0"
    
    return feedback_jogador

def iniciar_jogo(feedback_jogador, feedback_computador, matriz_jogador, matriz_computador):
    turno = 0
    while True:
        #Eu tenho que randomizar quem iniciará atacando/ I have to fix the display feedback
        mostrar_feedback(feedback_jogador, feedback_computador, matriz_jogador, matriz_computador)
        turno += 1
        print("\n")
        print("#"*100)
        print(f"\n{turno}° turno\n")
        print_matriz(matriz_computador)
        print_matriz(matriz_jogador)
        ataque_jogador(feedback_computador, matriz_computador)
        mostrar_feedback(feedback_jogador, feedback_computador, matriz_jogador, matriz_computador)
        ataque_computador(feedback_jogador, matriz_jogador)

        resultado = resultado_final(matriz_jogador, matriz_computador)

        decisao = ""
        if(resultado):
            print("Placar final: ")
            print(f"Navios jogador: {contar_navios(matriz_jogador)}")
            print(f"Navios computador: {contar_navios(matriz_computador)}")
            
            decisao = input("Jogador, você deseja jogar novamente? (S/N):").lower()

        if(decisao == "n"):
            print("\nJogo feito por Letícia P, Júlia V. e Ygor")
            print("Obrigado por jogar nosso jogo!")
            break
        #if(decisao == "S"):
            


def resultado_final(matriz_jogador, matriz_computador):
    if (contar_navios(matriz_computador) == 0):
        print("Parabéns Jogador, você venceu :)))))))))")
        print("Você arrasar todas as embarcações do computador!\n")
        return True
    
    if(contar_navios(matriz_jogador) == 0):
        print("O computador derrubou todas as suas embarcações Jogador.")
        print("O computador venceu o jogo :(\n")
        return True

# def resetar_jogo():
    