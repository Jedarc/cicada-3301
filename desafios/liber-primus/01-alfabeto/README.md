# Liber Primus / 1: o alfabeto

[Desafios](../../README.md) · passo 1 de 5 · Fácil

![a última página](../../../artefatos/liber-primus/paginas/74.jpg)

## Onde estamos
Em 2014 o 3301 publicou o **Liber Primus**, um livro escrito em runas. A última página é uma das poucas sem cifra: basta saber ler o alfabeto.

## Sua missão
Ler a página 74. Faça a primeira palavra à mão e confira o resto com a ferramenta. **A resposta é um texto curto em inglês.**

## O que você tem
- [`artefatos/liber-primus/paginas/74.jpg`](../../../artefatos/liber-primus/paginas/74.jpg), a página.
- A tabela abaixo, a **Gematria Primus**: cada runa vale uma letra (ou duas) e um número primo.

| Runa | Letra | Primo | Runa | Letra | Primo | Runa | Letra | Primo |
|---|---|---|---|---|---|---|---|---|
| ᚠ | F | 2 | ᛁ | I | 31 | ᛗ | M | 71 |
| ᚢ | U | 3 | ᛄ | J | 37 | ᛚ | L | 73 |
| ᚦ | TH | 5 | ᛇ | EO | 41 | ᛝ | NG | 79 |
| ᚩ | O | 7 | ᛈ | P | 43 | ᛟ | OE | 83 |
| ᚱ | R | 11 | ᛉ | X | 47 | ᛞ | D | 89 |
| ᚳ | C, K | 13 | ᛋ | S, Z | 53 | ᚪ | A | 97 |
| ᚷ | G | 17 | ᛏ | T | 59 | ᚫ | AE | 101 |
| ᚹ | W | 19 | ᛒ | B | 61 | ᚣ | Y | 103 |
| ᚻ | H | 23 | ᛖ | E | 67 | ᛡ | IA, IO | 107 |
| ᚾ | N | 29 | | | | ᛠ | EA | 109 |

As palavras são separadas por `-` e as frases por `.`.

## Para entender
Trocar um símbolo por outro, sempre do mesmo jeito, é uma **substituição simples**. Repare que não há runa para K, Q ou V: a escrita usa C, CW e U no lugar.

## Ferramentas
- `python3 ferramentas/runas.py --listar` mostra os trechos da transcrição
- `python3 ferramentas/runas.py --trecho N`

## Dicas
<details><summary>Dica 1</summary>

A primeira runa da página é `ᛈ`. Siga a tabela até o primeiro ponto.
</details>

<details><summary>Dica 2</summary>

A última página é o último trecho da lista.
</details>

## Acertou?
O texto fala de uma cigarra no último estágio antes de virar adulta.

[Ver solução](SOLUCAO.md) · [Próximo passo](../02-atbash/README.md)
