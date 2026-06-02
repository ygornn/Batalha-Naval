import funcoes as f

# def setup_jogo():
def main():
    print("Bem-vindo ao jogo de Batalha Naval!\n")
    print("Jogador, selecione a quantidade de linhas que deseja que o tabuleiro da batalha naval possua.")

    numero_linhas = f.verificar_qntLinhas(input("Digite o valor 5 ou o valor 10:"))

    print("\n"*2)
    print(f"Cada jogador terá 5 navios no tabuleiro.\n")
    print(f"Informe os índices (posição da linha e da coluna) em que deseja colocar seus navios.\n")
    print(f"Exemplo dos índices em um campo de batalha com {numero_linhas} linhas: ")  

    f.matriz_exemplo(numero_linhas)

    print("\n")

    feedback_jogador = f.criar_matriz(numero_linhas)
    tabuleiro_jogador = f.criar_matriz(numero_linhas)

    feedback_computador = f.criar_matriz(numero_linhas)
    tabuleiro_computador = f.criar_matriz(numero_linhas) #falta definir a jogada do computador com random

    tabuleiro_jogador = f.adicionar_navios_jogador(tabuleiro_jogador)
    tabuleiro_computador = f.adicionar_navios_computador(numero_linhas, tabuleiro_computador)

    print("\n"*2)
    print("Jogador, o jogo irá começar!")
    print("\n")

    f.iniciar_jogo(feedback_jogador, feedback_computador, tabuleiro_jogador, tabuleiro_computador)
main()

