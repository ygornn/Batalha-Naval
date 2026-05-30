import funcoes as f

def iniciar_jogo(feedback_jogador, feedback_computador, tabuleiro_jogador, tabuleiro_computador):
    while True:
        print("\n"*2)
        print("Jogador, agora o jogo irá começar!")
        print("\n")

        print("Tabuleiro do Computador")
        f.print_matriz(feedback_computador)
        print("-"*60)
        print(f"Embarcações restantes: {f.contar_navios(tabuleiro_computador)}")
        #Para determinar a quantidade de embarcações restantes eu preciso percorrer cada linha da minha matriz
        print("\n")

        print("Tabuleiro do Jogador")
        f.print_matriz(feedback_jogador)
        print("-"*60)
        print(f"Embarcações restantes: {f.contar_navios(tabuleiro_jogador)}")
        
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

    iniciar_jogo(feedback_jogador, feedback_computador, tabuleiro_jogador, tabuleiro_computador)

main()

