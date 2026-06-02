import funcoes as f

#def setup_jogo():
def main():
    #adicionado personalização no cabeçalho e em demais linhas para o usúario
    print("=" * 60)
    print("     BEM-VINDO AO JOGO DE BATALHA NAVAL!")
    print("=" * 60)

    print("Selecione o tamanho do tabuleiro:")
    numero_linhas = f.verificar_qntLinhas(input("  Digite 5 (5x10) ou 10 (10x10): "))

    qnt_navios = 5 ##quantidade fixa não permite que o usúario altere
    print(f"\nCada jogador terá 5 navios.")

    f.matriz_exemplo(numero_linhas)

    print(f"\nJogador, posicione seus 5 navios:")
    tabuleiro_jogador    = f.criar_matriz(numero_linhas)
    tabuleiro_computador = f.criar_matriz(numero_linhas)

    tabuleiro_jogador    = f.adicionar_navios_jogador(tabuleiro_jogador, qnt_navios)
    tabuleiro_computador = f.adicionar_navios_computador(numero_linhas, tabuleiro_computador, qnt_navios)

    feedback_jogador    = f.criar_matriz(numero_linhas)
    feedback_computador = f.criar_matriz(numero_linhas)

    print("\nTodos os navios foram posicionados. O jogo vai começar!")

    #loop
    f.iniciar_jogo(
        feedback_jogador,
        feedback_computador,
        tabuleiro_jogador,
        tabuleiro_computador
    )

main()