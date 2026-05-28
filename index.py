import funcoes

print("#"*25)
print("Bem-vindo ao jogo de Batalha Naval!\n")
print("Jogador, selecione a quantidade de linhas que deseja que o tabuleiro da batalha naval possua (digite o valor 5 ou o valor 10)")
numero_linhas = funcoes.ver_quantidade_linhas()
print("\n"*7)
print("Decida quantos navios poderão ser colocados no campo de batalha. Lembre-se que o valor mínimo é de 5 navios.")

numero_navios = funcoes.ver_quantidade_navios()
print("\n"*7)
print(f"Você decidiu colocar {numero_navios} navios no tabuleiro.\n")
print(f"Informe os índices (posição da linha e da coluna) em que deseja colocar seus navios.\n")
print(f"Exemplo dos índices em um campo de batalha com {numero_linhas} linhas: ")  

funcoes.matriz_exemplo(numero_linhas)
print("\n")

feedback_jogador = funcoes.cria_matriz(numero_linhas)
tabuleiro_jogador = funcoes.cria_matriz(numero_linhas)

feedback_computador = funcoes.cria_matriz(numero_linhas)
tabuleiro_computador = funcoes.cria_matriz(numero_linhas) #falta definir a jogada do computador com random

funcoes.cria_jogada(numero_navios, jogada_jogador)
print("\n"*7)
print("Jogador, agora o jogo irá começar!")

print("Tabuleiro do Computador")
funcoes.print_matriz(feedback_computador)

print("Tabuleiro do Jogador")
funcoes.print_matriz(feedback_jogador)

