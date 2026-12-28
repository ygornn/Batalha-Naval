# Batalha Naval

Jogo de Batalha Naval para terminal, escrito em Python, em que você enfrenta o computador.

## Funcionalidades

- Dois tamanhos de tabuleiro: 5x10 ou 10x10
- Posicionamento manual da sua frota, na horizontal ou na vertical
- Frota do computador posicionada aleatoriamente
- Sorteio de quem começa atacando
- Validação de entradas (valores fora do tabuleiro, navios sobrepostos e ataques repetidos)
- Turno extra para quem afundar um navio

## Como executar

É necessário ter o Python 3.6 ou superior. O projeto usa apenas a biblioteca padrão.

```bash
git clone https://github.com/ygornn/Batalha-Naval.git
cd Batalha-Naval
python index.py
```

Em alguns sistemas, use `python3` no lugar de `python`.

## Como jogar

1. Escolha o tamanho do tabuleiro digitando `5` ou `10` (número de linhas).
2. Para cada navio, informe a linha e a coluna iniciais. Para navios maiores que 1, informe também a direção: `H` (para a direita) ou `V` (para baixo).
3. No seu turno, informe a linha e a coluna que deseja atacar.
4. Vence quem afundar primeiro toda a frota adversária.

### Frota

| Navio            | Tamanho |
|------------------|:-------:|
| Porta-aviões     | 5       |
| Navio-tanque     | 4       |
| Contratorpedeiro | 3       |
| Submarino        | 2       |
| Destroier        | 1       |

### Símbolos do tabuleiro

| Símbolo | Significado                |
|:-------:|----------------------------|
| `~`     | Posição ainda não atacada  |
| `O`     | Tiro na água               |
| `X`     | Navio atingido             |

Acertar um navio não dá direito a outro ataque. O turno extra só acontece quando o navio é afundado.

Os tabuleiros exibidos durante a partida mostram apenas os ataques, não a posição dos navios.

## Estrutura do projeto

```
Batalha-Naval/
├── index.py    # Ponto de entrada: configuração e início da partida
└── funcoes.py  # Regras do jogo, tabuleiros, ataques e validações
```

## Autores

Feito por Letícia P, Júlia V. e Ygor.
