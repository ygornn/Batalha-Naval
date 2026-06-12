import funcoes as f

#def setup_jogo():
def main():
    #Personalização
    print("=" * 50)
    print("     BEM-VINDO AO JOGO DE BATALHA NAVAL!")
    print("=" * 50)
    # Tamanho do tabuleiro
    print("\nSelecione o tamanho do tabuleiro:")
    numero_linhas = f.verificar_qntLinhas(input("Digite 5 (5x10) ou 10 (10x10): "))

    # Frota
    print("\nA frota de cada jogador é composta por:")
    for nome, tamanho in f.FROTA:
        print(f"- {nome}: {tamanho} posição")

    # EXemplos
    print(f"\nExemplo de índices do tabuleiro {numero_linhas}x10:")
    f.matriz_exemplo(numero_linhas)

    print(f"\nJogador, posicione sua frota:")
    tabuleiro_jogador    = f.criar_matriz(numero_linhas)
    tabuleiro_computador = f.criar_matriz(numero_linhas)

    tabuleiro_jogador,    frota_jogador    = f.adicionar_navios_jogador(tabuleiro_jogador, numero_linhas)
    tabuleiro_computador, frota_computador = f.adicionar_navios_computador(tabuleiro_computador, numero_linhas)

    feedback_jogador    = f.criar_matriz(numero_linhas)
    feedback_computador = f.criar_matriz(numero_linhas)

    print("\nTodos os navios foram posicionados. O jogo vai começar!")

    f.iniciar_jogo(
        feedback_jogador,
        feedback_computador,
        tabuleiro_jogador,
        tabuleiro_computador,
        frota_jogador,
        frota_computador
    )
    
main()
