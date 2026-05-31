import funcoes as f

# def setup_jogo():

def iniciar_jogo(feedback_jogador, feedback_computador, tabuleiro_jogador, tabuleiro_computador):
    turno = 0
    while True:
        #Eu tenho que randomizar quem iniciará atacando/ I have to fix the display feedback
        f.mostrar_feedback(feedback_jogador, feedback_computador, tabuleiro_jogador, tabuleiro_computador)
        turno += 1
        print("\n")
        print("#"*130)
        print(f"\n{turno}° turno\n")
        f.ataque_jogador(feedback_computador, tabuleiro_computador)
        f.mostrar_feedback(feedback_jogador, feedback_computador, tabuleiro_jogador, tabuleiro_computador)
        f.ataque_computador(feedback_jogador, tabuleiro_jogador)
      
def main():
    print("#"*25)
    print("Bem-vindo ao jogo de Batalha Naval!\n")
    print("Jogador, selecione a quantidade de linhas que deseja que o tabuleiro da batalha naval possua.")

    numero_linhas = f.verificar_qntLinhas(input("Digite o valor 5 ou o valor 10:"))

    print("\n"*7)
    print("Decida quantos navios poderão ser colocados no campo de batalha. Lembre-se que o valor mínimo é de 5 navios.")

    numero_navios = f.verificar_qntNavios(input("Digite um valor entre 5 e 49:"))

    print("\n"*7)
    print(f"Você decidiu colocar {numero_navios} navios no tabuleiro.\n")
    print(f"Informe os índices (posição da linha e da coluna) em que deseja colocar seus navios.\n")
    print(f"Exemplo dos índices em um campo de batalha com {numero_linhas} linhas: ")  

    f.matriz_exemplo(numero_linhas)

    print("\n")

    feedback_jogador = f.criar_matriz(numero_linhas)
    tabuleiro_jogador = f.criar_matriz(numero_linhas)

    feedback_computador = f.criar_matriz(numero_linhas)
    tabuleiro_computador = f.criar_matriz(numero_linhas) #falta definir a jogada do computador com random

    tabuleiro_jogador = f.adicionar_navios_jogador(numero_navios, tabuleiro_jogador)
    tabuleiro_computador = f.adicionar_navios_computador(numero_navios, numero_linhas, tabuleiro_computador)

    print("\n"*2)
    print("Jogador, o jogo irá começar!")
    print("\n")

    iniciar_jogo(feedback_jogador, feedback_computador, tabuleiro_jogador, tabuleiro_computador)

main()

