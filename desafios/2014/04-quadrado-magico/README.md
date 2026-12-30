# 2014 / 4: o que há entre as imagens

[Desafios](../../README.md) · passo 4 de 5 · Média

![a página](../../../artefatos/liber-primus/paginas/05.jpg)

## Onde estamos
No endereço seguinte, um participante achou exposta a página de status do servidor. Nela havia um hexadecimal que, convertido, dava este arquivo.

## Sua missão
O arquivo tem mais coisa do que a imagem mostrada. **A resposta é um quadrado de números e a soma que todas as suas linhas têm em comum.**

## O que você tem
[`artefatos/liber-primus/paginas/05.jpg`](../../../artefatos/liber-primus/paginas/05.jpg) (673.066 bytes).

## Para entender
Um JPEG termina em `FF D9`. O que vem depois é ignorado pelo visualizador de imagens, então dá para esconder qualquer coisa ali.

## Ferramentas
`dd` (recortar um pedaço de um arquivo), `rev` (inverter uma linha) e `xxd` (converter hexadecimal).

## Dicas
<details><summary>Dica 1</summary>

No fim do arquivo está a mesma imagem de novo, escrita de trás para a frente. O segredo está no meio.
</details>

<details><summary>Dica 2</summary>

São 357 bytes, a partir da posição `0x521e4`.
</details>

<details><summary>Dica 3</summary>

O pedaço é um hexadecimal de trás para a frente.
</details>

## Acertou?
É um quadrado mágico de 5 × 5, e a soma é um número que você já viu.

[Ver solução](SOLUCAO.md) · [Passo anterior](../03-paciencia/README.md) · [Próximo passo](../05-pagina-cifrada/README.md)
