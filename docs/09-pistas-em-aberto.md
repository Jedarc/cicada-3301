[Início](../README.md) · [Desafios](../desafios/README.md)

# Pistas em aberto

Detalhes do material que ainda não levaram a lugar nenhum. Cada um separa **o que se vê** (dá para conferir nos arquivos) do **que não se sabe**. Estado em dezembro de 2026.

## O coro que volta
A abertura de [*The Instar Emergence*](../artefatos/2013/761.MP3) (2013) reaparece no começo e no fim de [*Interconnectedness*](<../artefatos/2014/3301 - Interconnectedness.mp3>) (2014). É um canto de cigarras, o inseto que dá nome ao grupo. Para ouvir sem baixar: [página de áudios](https://jedarc.github.io/cicada-3301/).

- **Medido:** a semelhança dos primeiros segundos entre as duas músicas é 0,41 (1,00 seria cópia exata), contra 0,02 com um áudio sem relação.
- **Não se sabe:** a espécie, de onde veio a gravação e se há algo além de uma assinatura sonora.

## Os cinco pontos
Três páginas do Liber Primus trazem o mesmo conjunto de cinco pontos, em posições diferentes.

![os cinco pontos das páginas 24, 40 e 73, o quarto espelhamento e os quatro sobrepostos](imagens/cinco-pontos.png)

- **Visto:** a [página 40](../artefatos/liber-primus/paginas/40.jpg) é a [24](../artefatos/liber-primus/paginas/24.jpg) de cabeça para baixo; a [73](../artefatos/liber-primus/paginas/73.jpg) é a 24 virada de lado. A diferença é de 1 ou 2 pixels.
- **Visto:** a quarta combinação (os dois espelhos juntos) não foi encontrada em nenhuma página.
- **Não se sabe:** o significado. A comunidade já [registrou os símbolos espelhados](https://uncovering-cicada.fandom.com/wiki/Symbols/Drawing/Art_of_Liber_Primus).

## A tabela da página 32
A [página 32](../artefatos/liber-primus/paginas/32.jpg) tem 16 números, um deles em vermelho. Começando nele e andando em espiral, cada número é a distância entre **3301** e um primo.

| Na espiral | 1º | 2º | 3º | 4º | 5º | 6º | 7º | 8º |
|---|---|---|---|---|---|---|---|---|
| Posição do primo | 1 | 2 | 3 | 4 | 6 | 9 | 14 | 22 |
| Primo | 2 | 3 | 5 | 7 | 13 | 23 | 43 | 79 |
| 3301 − primo | 3299 | 3298 | 3296 | 3294 | 3288 | 3278 | 3258 | 3222 |

| Na espiral | 9º | 10º | 11º | 12º | 13º | 14º | 15º | 16º |
|---|---|---|---|---|---|---|---|---|
| Posição do primo | 35 | 56 | 90 | 145 | 234 | 378 | 611 | 988 |
| Primo | 149 | 263 | 463 | 829 | 1481 | 2593 | 4507 | 7817 |
| \|3301 − primo\| | 3152 | 3038 | 2838 | 2472 | 1820 | 708 | 1206 | 4516 |

A posição é um número de Fibonacci (0, 1, 2, 3, 5, 8, 13…) mais 1. Nos dois últimos o primo passa de 3301, por isso vale a diferença sem sinal.

- **Já conhecido** pela comunidade, que a chama de [página 15](https://uncovering-cicada.fandom.com/wiki/Onion_7:_numbers_on_page_15) ([outra análise](https://github.com/deynesdev/liber-primus-research)).
- **Não se sabe:** para que serve.

## Sabedoria e tolice
O [CD de 2013](08-iso-2013.md) guarda dois arquivos em `tmp/`: `wisdom` (sabedoria) e `folly` (tolice).

- **Visto:** têm 3368 bytes, são **idênticos** e parecem dados aleatórios (entropia 7,94 de 8). SHA-256 começa com `7e5ec097728197f5`.
- **Não se sabe:** o que são. Podem estar cifrados, ser uma chave ou só enchimento.

## Os primos que faltam
No servidor de 2013, o comando `primes` [pulava todos os primos entre 71 e 1229](walkthroughs/2013.md#primes), e dois números vinham com um espaço a mais.

- **Não se sabe:** se foi intencional.

## Desenhos do Liber Primus
| Desenho | Onde ver |
|---|---|
| Árvores | páginas [25](../artefatos/liber-primus/paginas/25.jpg) a [31](../artefatos/liber-primus/paginas/31.jpg); também a [49](../artefatos/liber-primus/paginas/49.jpg) e a [72](../artefatos/liber-primus/paginas/72.jpg) |
| Corpo deitado, repetido e espelhado | [14](../artefatos/liber-primus/paginas/14.jpg), [16](../artefatos/liber-primus/paginas/16.jpg), [39](../artefatos/liber-primus/paginas/39.jpg) |
| Sinais parecidos com escrita cuneiforme | [50](../artefatos/liber-primus/paginas/50.jpg) a [56](../artefatos/liber-primus/paginas/56.jpg) |
| Tabelas de códigos | [66](../artefatos/liber-primus/paginas/66.jpg) a [68](../artefatos/liber-primus/paginas/68.jpg) |
| Trepadeiras | [57](../artefatos/liber-primus/paginas/57.jpg) a [72](../artefatos/liber-primus/paginas/72.jpg) |

Uma árvore tênue, parecida com a das páginas 49 e 72, aparece ao clarear [esta imagem de 2016](../artefatos/2016/4gq25.jpg). As cópias repetidas do corpo, das trepadeiras e das molduras são carimbos iguais: não achamos diferenças escondidas entre elas.

## O que já testamos sem resultado
Registrado para ninguém repetir sem mudar a abordagem.

| Teste | Alcance | Resultado |
|---|---|---|
| Sequência da tabela como chave | 54 páginas sem solução, começo de cada uma | igual a chave sorteada |
| `wisdom` como chave das runas | idem | igual a chave sorteada |
| `wisdom` combinado (XOR) com outros arquivos | 213 artefatos | nada reconhecível |
| OutGuess com 16 senhas prováveis | 11 imagens | só ruído |
| MP3Stego 1.1.19 com 28 senhas | 4 gravações | só alarmes falsos, na taxa de senhas inventadas |
| Estrutura dos MP3, frequências extremas, diferença entre canais | 4 gravações | nenhuma mensagem |

As quatro gravações foram codificadas com LAME, e o MP3Stego só esconde dados em MP3 que ele mesmo codifica. Os testes de chave foram simples: descartam o uso direto, não variações.

---
[← O CD de 2013](08-iso-2013.md)
