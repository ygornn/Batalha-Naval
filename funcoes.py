import random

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

# NAVIOS DO JOGADOR + NAVIOS ESPECIAIS
def adicionar_navios_jogador(tabuleiro, num_lin):
    frota = {}
    ids = ["A", "T", "C", "S", "D"]

    for (nome, tamanho), nid in zip(FROTA, ids):
        print(f"\n{nome} (tamanho {tamanho})")
        while True:
            ind_linha  = verificar_int(input(f"Linha inicial  (1 a {num_lin}): ")) - 1
            ind_coluna = verificar_int(input(f"Coluna inicial (1 a 10): ")) - 1

            if ind_linha < 0 or ind_linha >= num_lin or ind_coluna < 0 or ind_coluna >= 10:
                print("Posição fora do tabuleiro.")
                continue

            if tamanho > 1:
                dir_input = input("Direção (H = horizontal / V = vertical): ").strip().upper()
                if dir_input not in ("H", "V"):
                    print("Direção inválida. Digite H ou V.")
                    continue
            else:
                dir_input = "H"

            posicoes = _posicoes_navio(ind_linha, ind_coluna, tamanho, dir_input, num_lin)

            if posicoes is None:
                print("O navio ultrapassa os limites do tabuleiro. Tente outra posição.")
                continue

            if any(tabuleiro[l][c] != "~" for l, c in posicoes):
                print("Uma ou mais posições já estão ocupadas. Tente outra posição.")
                continue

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

# ADICIONA ALEATORIAMENTE
def adicionar_navios_computador(tabuleiro, num_lin):
    frota = {}
    ids = ["A", "T", "C", "S", "D"]

    for (nome, tamanho), nid in zip(FROTA, ids):
        while True:
            linha    = random.randint(0, num_lin - 1)
            coluna   = random.randint(0, 9)
            direcao  = random.choice(["H", "V"])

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

# VERIFICAÇÃO DOS ATAQUES
def _processar_ataque(linha, coluna, tabuleiro_alvo, feedback_alvo, frota_alvo):
    cel = tabuleiro_alvo[linha][coluna]

    # Posição já atacada
    if cel in ("X", "O"):
        print("Essa posição já foi atacada!")
        return None 

    if cel == "~":
        tabuleiro_alvo[linha][coluna] = "O"
        feedback_alvo[linha][coluna]  = "O"
        print("Água! Nenhuma embarcação atingida.")
        return False 

    # Acertou uma parte de navio
    navio = frota_alvo[cel]
    navio["atingidas"].add((linha, coluna))
    tabuleiro_alvo[linha][coluna] = "X"
    feedback_alvo[linha][coluna]  = "X"

    if navio["atingidas"] == navio["posicoes"]:
        print(f"AFUNDADO! O {navio['nome']} foi destruído!")
        print(f"Embarcações inimigas restantes: {navios_vivos(frota_alvo)}")
        return True  # True = afundou, ataca de novo
    else:
        partes_restantes = navio["tamanho"] - len(navio["atingidas"])
        print(f"Acerto no {navio['nome']}! Ainda restam {partes_restantes} parte(s) para afundá-lo.")
        return False


def navios_vivos(frota):
    return sum(1 for n in frota.values() if n["atingidas"] != n["posicoes"])


def mostrar_tabuleiros(feedback_jogador, feedback_computador, frota_jogador, frota_computador):
    print("\n" + "-" * 40)
    print("TABULEIRO DO COMPUTADOR  (seu alvo)")
    print_matriz(feedback_computador)
    print(f"Embarcações restantes do computador: {navios_vivos(frota_computador)}")

    print("-" * 40)
    print("SEU TABULEIRO  (ataques recebidos)")
    print_matriz(feedback_jogador)
    print(f"Suas embarcações restantes: {navios_vivos(frota_jogador)}")
    print("-" * 40 + "\n")


def verificar_int(entrada):
    while True:
        if not str(entrada).isdigit():
            print("O tipo do dado informado não é um número.")
            entrada = input("Informe novamente o valor: ")
        else:
            return int(entrada)

def verificar_qntLinhas(entrada):
    while True:
        num_linhas = verificar_int(entrada)
        if num_linhas not in (5, 10):
            print("Valor inválido. Escolha 5 ou 10 para o tamanho do tabuleiro.")
            entrada = input("Informe novamente o valor: ")
        else:
            return num_linhas


def criar_matriz(num_lin, value="~"):
    return [[value] * 10 for _ in range(num_lin)]

def print_matriz(matriz):
    print("   " + "  ".join(str(c + 1).rjust(2) for c in range(10)))
    for i, linha in enumerate(matriz):
        celulas = "  ".join(str(cel).rjust(2) for cel in linha)
        print(f"{str(i + 1).rjust(2)} [{celulas}]")

def matriz_exemplo(num_lin):
    print("   " + "  ".join(str(c + 1).rjust(2) for c in range(10)))
    for i in range(num_lin):
        celulas = "  ".join(f"{i+1},{c+1}".rjust(3) for c in range(10))
        print(f"{str(i + 1).rjust(2)} [{celulas}]")


# ATAQUE DO JOGADOR 
def ataque_jogador(feedback_computador, feedback_jogador, tabuleiro_computador, frota_computador, frota_jogador, posicoes_atacadas):
    # Jogador pode atacar de novo se afundar um navio
    while True:
        num_lin = len(tabuleiro_computador)
        print("  >>> TURNO DO JOGADOR <<<")
        while True:
            linha  = verificar_int(input(f"Linha  que deseja atacar (1 a {num_lin}): ")) - 1
            coluna = verificar_int(input( "Coluna que deseja atacar (1 a 10): "))       - 1

            if linha < 0 or linha >= num_lin or coluna < 0 or coluna >= 10:
                print(f"Posição fora do tabuleiro! Linhas: 1 a {num_lin}, Colunas: 1 a 10.")
                continue

            if (linha, coluna) in posicoes_atacadas:
                print("Você já atacou essa posição! Escolha outra.")
                continue

            break

        posicoes_atacadas.add((linha, coluna))
        resultado = _processar_ataque(linha, coluna, tabuleiro_computador, feedback_computador, frota_computador)

        # Afundou navio: ataca de novo (se ainda houver navios)
        if resultado is True and navios_vivos(frota_computador) > 0:
            print("Você pode atacar novamente!")
            mostrar_tabuleiros(feedback_jogador, feedback_computador, frota_jogador, frota_computador)
            continue
        break


# ATAQUE DO COMPUTADOR 
def ataque_computador(feedback_computador, feedback_jogador, tabuleiro_jogador, frota_computador, frota_jogador, posicoes_atacadas):
    num_lin = len(tabuleiro_jogador)
    print("  >>> TURNO DO COMPUTADOR <<<")

    # Computador pode atacar de novo se afundar um navio
    while True:
        while True:
            linha  = random.randint(0, num_lin - 1)
            coluna = random.randint(0, 9)
            if (linha, coluna) not in posicoes_atacadas:
                break

        posicoes_atacadas.add((linha, coluna))
        print(f"O computador atacou a posição ({linha + 1}, {coluna + 1}).")
        resultado = _processar_ataque(linha, coluna, tabuleiro_jogador, feedback_jogador, frota_jogador)

        if resultado is True and navios_vivos(frota_jogador) > 0:
            print("O computador ataca novamente!")
            mostrar_tabuleiros(feedback_jogador, feedback_computador, frota_jogador, frota_computador)
            continue
        break


# SORTEIO PARA QUEM IRÁ JOGAR PRIMEIRO
def sortear_primeiro_jogador():
    escolhido = random.choice(["jogador", "computador"])
    print(f"Sorteio realizado! O(a) {escolhido} começará atacando!\n")
    return escolhido


def resultado_final(frota_jogador, frota_computador):
    if navios_vivos(frota_computador) == 0:
        print("\n" + "=" * 50)
        print("  PARABÉNS, JOGADOR! Você venceu!")
        print("  Você afundou toda a frota do computador!")
        print("=" * 50)
        print("\nJogo feito por Letícia P, Júlia V. e Ygor")
        print("Obrigado por jogar Batalha Naval! Até a próxima!")
        return True

    if navios_vivos(frota_jogador) == 0:
        print("\n" + "=" * 50)
        print("  O computador afundou toda a sua frota. Você perdeu!")
        print("=" * 50)
        print("\nJogo feito por Letícia P, Júlia V. e Ygor")
        print("Obrigado por jogar Batalha Naval! Até a próxima!")
        return True

    return False


# LOOP PRINCIPAL
def iniciar_jogo(feedback_jogador, feedback_computador,
                 tabuleiro_jogador, tabuleiro_computador,
                 frota_jogador, frota_computador):

    posicoes_atacadas_jogador     = set()
    posicoes_atacadas_computador  = set()
    primeiro_jogador = sortear_primeiro_jogador()
    turno = 0

    print("\nTabuleiros iniciais (sem posições de embarcações):")
    mostrar_tabuleiros(feedback_jogador, feedback_computador, frota_jogador, frota_computador)

    while True:
        turno += 1
        print(f"\n{'#' * 50}")
        print(f"  TURNO {turno}")
        print(f"{'#' * 50}")
        #print_matriz(tabuleiro_computador)

        if primeiro_jogador == "jogador":
            ataque_jogador(feedback_computador, feedback_jogador, tabuleiro_computador, frota_computador,frota_jogador, posicoes_atacadas_computador)
            if resultado_final(frota_jogador, frota_computador):
                break
            mostrar_tabuleiros(feedback_jogador, feedback_computador, frota_jogador, frota_computador)

            ataque_computador(feedback_computador, feedback_jogador,  tabuleiro_jogador, frota_computador,frota_jogador, posicoes_atacadas_jogador)
            if resultado_final(frota_jogador, frota_computador):
                break
            mostrar_tabuleiros(feedback_jogador, feedback_computador, frota_jogador, frota_computador)

        else:
            ataque_computador(feedback_computador, feedback_jogador,  tabuleiro_jogador, frota_computador,frota_jogador, posicoes_atacadas_jogador)
            if resultado_final(frota_jogador, frota_computador):
                break
            mostrar_tabuleiros(feedback_jogador, feedback_computador, frota_jogador, frota_computador)

            ataque_jogador(feedback_computador, feedback_jogador,  tabuleiro_computador, frota_computador,frota_jogador, posicoes_atacadas_computador)
            if resultado_final(frota_jogador, frota_computador):
                break
            mostrar_tabuleiros(feedback_jogador, feedback_computador, frota_jogador, frota_computador)
