<!-- navegação -->
[Início](../../../README.md) · [Comece aqui](../../../docs/00-introducao.md) · [Desafios](../../README.md) · [2012](../../../docs/01-2012.md) · [2013](../../../docs/02-2013.md) · [2014](../../../docs/03-2014.md) · [2015–2017](../../../docs/04-2015-2017.md) · [Liber Primus](../../../docs/05-liber-primus.md) · [Fontes](../../../docs/07-fontes.md)

---

# 2012 / 2: o pato

[Desafios](../../README.md) · passo 2 de 4 · Fácil

![o pato de madeira](../../../artefatos/2012/m9sYK.jpg)

## Onde estamos
O endereço do passo 1 leva a esta imagem: um pato de madeira e a frase *"Ops, só há iscas por aqui. Parece que você não consegue adivinhar como extrair a mensagem."* (no original: **"Looks like you can't guess how to get the message out"**).

## Sua missão
Descobrir onde está a mensagem de verdade e extraí-la. **A resposta é um texto com um endereço e uma longa lista de números.**

## O que você tem
- [`artefatos/2012/m9sYK.jpg`](../../../artefatos/2012/m9sYK.jpg), o pato.
- [`artefatos/2012/1CcV1.jpg`](../../../artefatos/2012/1CcV1.jpg), a imagem do passo anterior.

## Para entender
**Esteganografia** é esconder uma mensagem dentro de outra coisa. Aqui o texto não está anexado no fim do arquivo: está diluído nos dados que formam a própria imagem, em alterações que o olho não percebe. Só a ferramenta certa consegue recuperar.

## Ferramentas
`ferramentas/extrair_outguess.sh imagem.jpg` roda o programa de extração em um container sem rede. O resultado vai para `saida/`. Na primeira vez, baixa a imagem base, então demora um pouco.

## Dicas
<details><summary>Dica 1</summary>

Releia a frase em inglês e junte duas palavras dela.
</details>

<details><summary>Dica 2</summary>

OutGuess é o nome do programa. O pato é um desvio, como ele mesmo diz. Qual outra imagem você tem?
</details>

## Acertou?
O arquivo em `saida/` é legível, menciona um "book code" e termina assinado por `3301`. **Guarde-o:** você vai precisar da lista de números no passo 4.

[Ver solução](SOLUCAO.md) · [Passo anterior](../01-cifra-de-cesar/README.md) · [Próximo passo](../03-chave-do-subreddit/README.md)

---
Na história: [o que aconteceu em 2012](../../../docs/01-2012.md) (**conta as respostas**)
