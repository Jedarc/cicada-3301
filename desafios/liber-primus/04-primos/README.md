# Liber Primus / 4: os primos são sagrados

[Desafios](../../README.md) · passo 4 de 5 · Difícil

![a página "An End"](../../../artefatos/liber-primus/paginas/73.jpg)

## Onde estamos
A penúltima página não cede a nenhuma palavra-chave. A pista está em outra página do próprio livro.

## Sua missão
Decifrar a página 73. **A resposta é um texto em inglês com um hash no meio.**

## O que você tem
- [Página 73](../../../artefatos/liber-primus/paginas/73.jpg): trecho `16`
- [Página 05](../../../artefatos/liber-primus/paginas/05.jpg): trecho `2`, sem cifra. Leia primeiro.

## Para entender
Aqui a chave **não se repete**: cada runa anda uma quantidade tirada da sequência dos números primos. Uma chave que nunca se repete é uma **cifra de fluxo**.

A **função totiente** de um número conta quantos números menores que ele não têm divisor em comum com ele. Calcule o totiente de 2, 3, 5 e 7 e veja o padrão.

## Ferramentas
- `python3 ferramentas/runas.py --trecho N` e as opções de `--help`

## Dicas
<details><summary>Dica 1</summary>

A página 05 diz: os primos são sagrados, a função totiente é sagrada.
</details>

<details><summary>Dica 2</summary>

O totiente de um primo é ele menos 1. A primeira runa anda 1 (2 − 1), a segunda anda 2 (3 − 1), a terceira anda 4.
</details>

<details><summary>Dica 3</summary>

A opção é `--primos`. Há um `ᚠ` em claro, como no passo anterior.
</details>

<details><summary>Dica 4 (qual F)</summary>

O quarto.
</details>

## Acertou?
O texto fala de uma página escondida na deep web e de um dever do peregrino.

[Ver solução](SOLUCAO.md) · [Passo anterior](../03-vigenere/README.md) · [Próximo passo](../05-sem-solucao/README.md)
