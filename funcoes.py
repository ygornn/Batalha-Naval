#O QUE FALTA:
#implementar o desafio

import random

#IMPLEMENTAÇÃO DO DESAFIO
FROTA = [
    ("Porta-aviões",      5),
    ("Navio-tanque",      4),
    ("Contratorpedeiro",  3),
    ("Submarino",         2),
    ("Destroier",         1),
]

def _posicoes_navio(linha, coluna, tamanho, direcao, num_lin):
    posicoes = []
    for k in range(tamanho):
        l = linha + (k if direcao == "V" else 0)
        c = coluna + (k if direcao == "H" else 0)
        if l >= num_lin or c >= 10:
            return None
        posicoes.append((l, c))
    return posicoes

#NAVIOS DO JOGADOR + NAVIOS ESPECIAIS
def adicionar_navios_jogador(tabuleiro, num_lin):

    frota = {}
    ids = ["A", "T", "C", "S", "D"]  # iniciais de cada navio

    for (nome, tamanho), nid in zip(FROTA, ids):
        print(f"{nome} (tamanho {tamanho})")
        while True:
            ind_linha = verificar_int(input(f"Linha inicial  (1 a {num_lin}): ")) - 1
            ind_coluna = verificar_int(input(f"Coluna inicial (1 a 10): ")) - 1

            if ind_linha < 0 or ind_linha >= num_lin or ind_coluna < 0 or ind_coluna >= 10:
                print(f"Posição fora do tabuleiro.")
                continue

            # navios com tamanho > 1
            if tamanho > 1:
                dir_input = input("Direção (H = horizontal / V = vertical): ").strip().upper()
                if dir_input not in ("H", "V"):
                    print("Direção inválida. Digite H ou V.")
                    continue
            else:
                dir_input = "H"  # Destroier ocupa 1 célula

            posicoes = _posicoes_navio(ind_linha, ind_coluna, tamanho, dir_input, num_lin)

            if posicoes is None:
                print("O navio ultrapassa os limites do tabuleiro. Tente outra posição.")
                continue

            # Verifica sobreposição
            if any(tabuleiro[l][c] != "~" for l, c in posicoes):
                print("Uma ou mais posições já estão ocupadas. Tente outra posição.")
                continue

            # Posiciona
            for l, c in posicoes:
                tabuleiro[l][c] = nid

            frota[nid] = {
                "nome": nome,
                "tamanho": tamanho,
                "posicoes": set(posicoes),
                "atingidas": set(),
            }
            print(f"{nome} posicionado!")
            break

    return tabuleiro, frota

#ADICIONA ALEATORIAMENTE
def adicionar_navios_computador(tabuleiro, num_lin):

    frota = {}
    ids = ["A", "T", "C", "S", "D"]

    for (nome, tamanho), nid in zip(FROTA, ids):
        while True:
            linha = random.randint(0, num_lin - 1)
            coluna = random.randint(0, 9)
            direcao = random.choice(["H", "V"])

            posicoes = _posicoes_navio(linha, coluna, tamanho, direcao, num_lin)
            if posicoes is None:
                continue
            if any(tabuleiro[l][c] != "~" for l, c in posicoes):
                continue

            for l, c in posicoes:
                tabuleiro[l][c] = nid

            frota[nid] = {
                "nome": nome,
                "tamanho": tamanho,
                "posicoes": set(posicoes),
                "atingidas": set(),
            }
            break

    return tabuleiro, frota

#VERIFICAÇÃO DOS ATAQUES
def _processar_ataque(linha, coluna, tabuleiro_alvo, feedback_alvo, frota_alvo):

    cel = tabuleiro_alvo[linha][coluna]

    if cel == "~" or cel == "O":
        # Água
        tabuleiro_alvo[linha][coluna] = "O"
        feedback_alvo[linha][coluna] = "O"
        print("Água! Nenhuma embarcação atingida.")
        return False

    # Acertou uma parte de navio
    navio = frota_alvo[cel]
    navio["atingidas"].add((linha, coluna))
    tabuleiro_alvo[linha][coluna] = "X"
    feedback_alvo[linha][coluna] = "X"

    if navio["atingidas"] == navio["posicoes"]:
        # Todas as partes atingidas: navio afundado
        print(f"AFUNDADO! O {navio['nome']} foi destruído!")
        print(f"Embarcações inimigas restantes: {navios_vivos(frota_alvo)}")
        return True  # jogador ataca novamente
    else:
        partes_restantes = navio["tamanho"] - len(navio["atingidas"])
        print(f"Acerto no {navio['nome']}! Ainda restam {partes_restantes} parte(s) para afundá-lo.")
        return False


def navios_vivos(frota):

    return sum(1 for n in frota.values() if n["atingidas"] != n["posicoes"])


def mostrar_tabuleiros(feedback_jogador, feedback_computador, frota_jogador, frota_computador):
    print("\n" + "=" * 60)
    print(" TABULEIRO DO COMPUTADOR  (seu alvo)")
    print("=" * 60)
    print_matriz(feedback_computador)
    print(f"  Embarcações intactas do computador: {navios_vivos(frota_computador)}")

    print("\n" + "=" * 60)
    print("SEU TABULEIRO  (ataques recebidos)")
    print("=" * 60)
    print_matriz(feedback_jogador)
    print(f"Suas embarcações intactas: {navios_vivos(frota_jogador)}")
    print("=" * 60 + "\n")


def verificar_int(entrada):
    while True:
        if not entrada.isdigit():
            print("O tipo do dado informado não é um número.")
            entrada = input("Informe novamente o valor: ")
        else:
            return int(entrada)

def verificar_qntLinhas(entrada):
    while True:
        num_linhas = verificar_int(entrada)
        if num_linhas != 5 and num_linhas != 10:
            print("Valor inválido. Escolha 5 ou 10 para o tamanho do tabuleiro.")
            entrada = input("Informe novamente o valor: ")
        else:
            return num_linhas


def criar_matriz(num_lin, value="~"):
    return [[value] * 10 for _ in range(num_lin)]

def print_matriz(matriz):
    # Cabeçalho
    print("   " + "  ".join(str(c + 1).rjust(2) for c in range(10)))
    for i, linha in enumerate(matriz):
        # Formata as celulas
        celulas = "  ".join(str(cel).rjust(2) for cel in linha)
        print(f"{str(i + 1).rjust(2)} [{celulas}]")


def matriz_exemplo(num_lin):

    print("   " + "  ".join(str(c + 1).rjust(2) for c in range(10)))
    for i in range(num_lin):
        celulas = "  ".join(f"{i+1},{c+1}".rjust(3) for c in range(10))
        print(f"{str(i + 1).rjust(2)} [{celulas}]")


# def adicionar_navios_jogador(tabuleiro_jogador, qnt_navios):
#     num_lin = len(tabuleiro_jogador)
#     for i in range(qnt_navios):
#         while True:
#             ind_linha  = verificar_int(input(f"\nNavio {i + 1} — Linha  (1 a {num_lin}): "))
#             ind_coluna = verificar_int(input(f"Navio {i + 1} — Coluna (1 a 10): "))
#
#             if ind_linha < 1 or ind_linha > num_lin or ind_coluna < 1 or ind_coluna > 10:
#                 print(f"Posição fora do tabuleiro! Linhas: 1 a {num_lin}, Colunas: 1 a 10.")
#                 continue
#             #verificação para não repetir o mesmo local so barco
#             if tabuleiro_jogador[ind_linha - 1][ind_coluna - 1] == "navio":
#                 print("Já existe um navio nessa posição. Escolha outra.")
#                 continue
#
#             tabuleiro_jogador[ind_linha - 1][ind_coluna - 1] = "navio"
#             print(f" Navio {i + 1} posicionado em ({ind_linha}, {ind_coluna}).")
#             break
#
#     return tabuleiro_jogador

# Definido RANDOM do computador
# def adicionar_navios_computador(num_lin, tabuleiro_computador, qnt_navios):
#     navios_colocados = 0
#     while navios_colocados < qnt_navios:
#         linha  = random.randint(0, num_lin - 1)
#         coluna = random.randint(0, 9)
#         if tabuleiro_computador[linha][coluna] != "navio":
#             tabuleiro_computador[linha][coluna] = "navio"
#             navios_colocados += 1
#     return tabuleiro_computador


def contar_navios(matriz):
    return sum(linha.count("navio") for linha in matriz)


def mostrar_tabuleiros(feedback_jogador, feedback_computador, tabuleiro_jogador, tabuleiro_computador):

    #computador
    print("TABULEIRO DO COMPUTADOR  (seu alvo)")
    print_matriz(feedback_computador)
    print(f"Embarcações restantes do computador: {contar_navios(tabuleiro_computador)}")

    #jogador
    print("SEU TABULEIRO  (ataques recebidos)")
    print_matriz(feedback_jogador)
    print(f"Suas embarcações restantes: {contar_navios(tabuleiro_jogador)}")

#ATAQUES COMP VS HUMANO
def ataque_jogador(feedback_computador, tabuleiro_computador):
    num_lin = len(tabuleiro_computador)
    #personalização
    print("  >>> TURNO DO JOGADOR <<<")

    while True:
        linha  = verificar_int(input(f"Linha  que deseja atacar (1 a {num_lin}): ")) - 1
        coluna = verificar_int(input( "Coluna que deseja atacar (1 a 10): "))      - 1

        if linha < 0 or linha >= num_lin or coluna < 0 or coluna >= 10:
            print(f"Posição fora do tabuleiro! Linhas: 1 a {num_lin}, Colunas: 1 a 10.")
            continue

        if tabuleiro_computador[linha][coluna] in ("X", "O"):
            print("Você já atacou essa posição! Escolha outra.")
            continue

        break

    if tabuleiro_computador[linha][coluna] == "navio":
        tabuleiro_computador[linha][coluna] = "X"
        feedback_computador[linha][coluna]  = "X"
        restantes = contar_navios(tabuleiro_computador)
        print(f"ACERTO! Você afundou uma embarcação do computador!")
        print(f"Embarcações restantes do computador: {restantes}")
    else:
        tabuleiro_computador[linha][coluna] = "O"
        feedback_computador[linha][coluna]  = "O"
        print("Água! Você não acertou nenhuma embarcação nessa jogada.")



def ataque_computador(feedback_jogador, tabuleiro_jogador, frota_jogador, posicoes_atacadas):
    num_lin = len(tabuleiro_jogador)
    #personalização
    print("  >>> TURNO DO COMPUTADOR <<<")

    while True:
        linha  = random.randint(0, num_lin - 1)
        coluna = random.randint(0, 9)
        if (linha, coluna) not in posicoes_atacadas:
            posicoes_atacadas.add((linha, coluna))
            break

    print(f"O computador atacou a posição ({linha + 1}, {coluna + 1}).")
    afundou = _processar_ataque(linha, coluna, tabuleiro_jogador, feedback_jogador, frota_jogador)

    if tabuleiro_jogador[linha][coluna] == "navio":
        tabuleiro_jogador[linha][coluna] = "X"
        feedback_jogador[linha][coluna]  = "X"
        restantes = contar_navios(tabuleiro_jogador)
        print(f"ACERTO! O computador afundou uma de suas embarcações!")
        print(f"Suas embarcações restantes: {restantes}")
    else:
        tabuleiro_jogador[linha][coluna] = "O"
        feedback_jogador[linha][coluna]  = "O"
        print("Água! O computador não acertou nenhuma embarcação sua.")


#ADICIONADO SORTEIO PARA QUEM IRÁ JOGAR PRIMEIRO
def sortear_primeiro_jogador():
    escolhido = random.choice(["jogador", "computador"])
    print(f"Sorteio realizado! O(a) {escolhido} começará atacando!\n")
    return escolhido



def resultado_final(frota_jogador, frota_computador):

    if navios_vivos(frota_computador) == 0:
        print("  PARABÉNS, JOGADOR! Você venceu!")
        print("Você afundou toda a frota do computador!")
        return True

    if navios_vivos(frota_jogador) == 0:
        print("O computador afundou toda a sua frota. Você perdeu!")
        return True

    return False


#LOOP PRINCIPAL
def iniciar_jogo(feedback_jogador, feedback_computador,
                 tabuleiro_jogador, tabuleiro_computador,
                 frota_jogador, frota_computador):
    posicoes_atacadas_jogador = set()
    posicoes_atacadas_computador = set()
    primeiro_jogador = sortear_primeiro_jogador()
    turno = 0

    print("\nTabuleiros iniciais (sem posições de embarcações):")
    mostrar_tabuleiros(feedback_jogador, feedback_computador, frota_jogador, frota_computador)

    while True:
        turno += 1
        print(f"\n{'#' * 60}")
        print(f"  TURNO {turno}")
        print(f"{'#' * 60}")

        if primeiro_jogador == "jogador":
            ataque_jogador(feedback_computador, tabuleiro_computador, frota_computador, posicoes_atacadas_jogador)
            if resultado_final(frota_jogador, frota_computador):
                break
            mostrar_tabuleiros(feedback_jogador, feedback_computador, frota_jogador, frota_computador)

            ataque_computador(feedback_jogador, tabuleiro_jogador, frota_jogador, posicoes_atacadas_computador)
            if resultado_final(frota_jogador, frota_computador):
                break
            mostrar_tabuleiros(feedback_jogador, feedback_computador, frota_jogador, frota_computador)

        else:
            ataque_computador(feedback_jogador, tabuleiro_jogador, frota_jogador, posicoes_atacadas_computador)
            if resultado_final(frota_jogador, frota_computador):
                break
            mostrar_tabuleiros(feedback_jogador, feedback_computador, frota_jogador, frota_computador)

            ataque_jogador(feedback_computador, tabuleiro_computador, frota_computador, posicoes_atacadas_jogador)
            if resultado_final(frota_jogador, frota_computador):
                break
            mostrar_tabuleiros(feedback_jogador, feedback_computador, frota_jogador, frota_computador)

    # print("\nJogo feito por Letícia P, Júlia V. e Ygor")
    # print("Obrigado por jogar Batalha Naval! Até a próxima!")
