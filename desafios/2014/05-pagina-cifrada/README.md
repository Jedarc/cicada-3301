# 2014 / 5: para quem ficou para trás

[Desafios](../../README.md) · passo 5 de 5 · Média

![a página](../../../artefatos/liber-primus/paginas/08.jpg)

## Onde estamos
Mais páginas em runas apareceram. Uma delas trazia uma mensagem escondida que começa com *"For those who have fallen behind"* (para quem ficou para trás).

## Sua missão
Extrair a mensagem e decifrá-la. **A resposta é uma frase em inglês seguida de um endereço.**

## O que você tem
[`artefatos/liber-primus/paginas/08.jpg`](../../../artefatos/liber-primus/paginas/08.jpg).

## Para entender
É outra **transposição de colunas**, como no passo 3, agora com uma largura menor. Essa mensagem **não é assinada**: o que garante a origem é o caminho até ela.

## Ferramentas
- `ferramentas/extrair_outguess.sh imagem.jpg`
- `python3 ferramentas/reordenar_colunas.py 'texto' '2,1,3'`

## Dicas
<details><summary>Dica 1</summary>

A largura é 7. São 5.040 ordens possíveis: poucas para um computador testar.
</details>

<details><summary>Dica 2</summary>

A frase começa com `TOBELIEVE`.
</details>

<details><summary>Dica 3 (a ordem das colunas)</summary>

`1,7,3,6,2,5,4`
</details>

## Acertou?
A frase fala sobre acreditar e destruir possibilidades.

[Ver solução](SOLUCAO.md) · [Passo anterior](../04-quadrado-magico/README.md) · Depois: [o Liber Primus](../../liber-primus/01-alfabeto/README.md)
