# 2012 / 3: a chave que estava na cara

[Desafios](../../README.md) · passo 3 de 4 · Difícil

![cabeçalho do subreddit](../../../artefatos/2012/UMa-nedknxEIvArh.png)

## Onde estamos
O texto do passo 2 aponta para um **subreddit** (uma comunidade do site Reddit) chamado `a2e7j6ic78h0j`. Lá havia:
- a faixa de símbolos acima, no cabeçalho;
- o nome completo da página, `a2e7j6ic78h0j7eiejd0120`;
- duas imagens, publicadas como "Welcome" e "Problems?";
- várias postagens com texto embaralhado, ilegível.

## Sua missão
Descobrir a chave que desembaralha o texto. **A resposta é uma sequência de 23 números.** Você vai usá-la no passo 4.

## O que você tem
- [`artefatos/2012/KXLOP.jpg`](../../../artefatos/2012/KXLOP.jpg), a imagem "Welcome".
- [`artefatos/2012/8D7hN.jpg`](../../../artefatos/2012/8D7hN.jpg), a imagem "Problems?".
- [`artefatos/2012/02/mabinogion_transcript`](../../../artefatos/2012/02/mabinogion_transcript), o texto embaralhado.
- A faixa de símbolos e o nome da página.

## Para entender
A partir daqui o 3301 passa a usar **assinatura PGP**. Ele tem uma chave secreta, que gera um selo sobre cada mensagem, e uma chave pública, que qualquer pessoa usa para conferir o selo. Se alguém forjar ou alterar o texto, a conferência falha. Na época, isso separava as pistas verdadeiras das armadilhas de imitadores.

## Ferramentas
- `ferramentas/extrair_outguess.sh imagem.jpg`
- `ferramentas/verificar_assinatura.sh saida/arquivo.txt` mostra se foi o 3301 e exibe só o texto assinado.

## Dicas
<details><summary>Dica 1</summary>

As duas imagens têm mensagens escondidas, como no passo 2. Extraia e confira a assinatura de ambas.
</details>

<details><summary>Dica 2</summary>

"A chave sempre esteve diante dos seus olhos." Que sistema de numeração aparece no cabeçalho?
</details>

<details><summary>Dica 3</summary>

São numerais maias, que contam em base 20: um ponto vale 1, uma barra vale 5, a concha vale 0. Agora olhe quais letras o nome da página usa: nenhuma passa de `j`.
</details>

## Acertou?
A sequência começa com `10, 2, 14`. Confira o restante na solução.

[Ver solução](SOLUCAO.md) · [Passo anterior](../02-outguess/README.md) · [Próximo passo](../04-mabinogion/README.md)
