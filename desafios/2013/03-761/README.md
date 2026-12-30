# 2013 / 3: os tweets e a música

[Desafios](../../README.md) · passo 3 de 4 · Difícil

## Onde estamos
A conta do passo 2 não postava frases: a cada poucos minutos, um robô publicava um número seguido de uma longa sequência de letras e algarismos.

## Sua missão
Transformar os tweets e a música em uma coisa só. **A resposta é uma imagem.**

## O que você tem
- [`artefatos/2013/twitter.txt`](../../../artefatos/2013/twitter.txt), os tweets reunidos.
- [`artefatos/2013/761.MP3`](../../../artefatos/2013/761.MP3), a música do CD. [Ouvir no navegador](https://jedarc.github.io/cicada-3301/#instar).

## Para entender
Cada linha é um pedaço de **hexdump**: a posição (antes dos dois-pontos) e os bytes naquela posição, escritos em base 16. Juntando os pedaços na ordem, forma-se um arquivo, mas ele parece lixo.

**XOR** combina dois arquivos byte a byte. Ele tem uma propriedade útil para cifras: aplicar a mesma chave duas vezes devolve o original. Quem tem o arquivo cifrado e a chave recupera o conteúdo.

## Ferramentas
`python3 ferramentas/xor_de_hexdump.py hexdump.txt arquivo_chave saida`

## Dicas
<details><summary>Dica 1</summary>

"A chave está por toda a sua volta." O que você ouvia enquanto procurava?
</details>

<details><summary>Dica 2</summary>

Faça XOR dos bytes montados a partir dos tweets com os bytes do `761.MP3`, desde o começo dos dois.
</details>

## Acertou?
O arquivo gerado começa como um JPEG (`ffd8ff`) e abre em qualquer visualizador. Rode `file` nele para conferir.

[Ver solução](SOLUCAO.md) · [Passo anterior](../02-cd/README.md) · [Próximo passo](../04-espacos-em-branco/README.md)
