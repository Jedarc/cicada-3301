# 2013 / 1: o livro proibido

[Desafios](../../README.md) · passo 1 de 4 · Média

![a imagem de 2013](../../../artefatos/2013/gqvvmk.jpg)

## Onde estamos
Janeiro de 2013, um ano depois do primeiro enigma. Uma nova imagem aparece no 4chan: *"Olá de novo. Nossa busca por pessoas inteligentes continua. A primeira pista está escondida nesta imagem."*

## Sua missão
Extrair a pista, descobrir de que livro ela fala e aplicar o código. **A resposta é um endereço de internet.**

## O que você tem
- [`artefatos/2013/gqvvmk.jpg`](../../../artefatos/2013/gqvvmk.jpg), a imagem.
- [`artefatos/2013/livro-do-codigo.txt`](../../../artefatos/2013/livro-do-codigo.txt), o livro, um versículo por linha. **Só abra depois de tentar a charada.**

## Para entender
Você já viu **esteganografia** e **código de livro** em 2012. A diferença agora é o endereçamento: `I:2:15` significa capítulo I, versículo 2, caractere 15. Espaços não contam; pontuação conta.

## Ferramentas
- `ferramentas/extrair_outguess.sh imagem.jpg`
- `ferramentas/verificar_assinatura.sh saida/arquivo.txt`
- `python3 ferramentas/codigo_de_livro_versiculo.py livro.txt codigo.txt`

## Dicas
<details><summary>Dica 1</summary>

O método da primeira imagem é o mesmo de 2012.
</details>

<details><summary>Dica 2</summary>

"Um livro cujo estudo é proibido, ditado a uma besta." Procure um autor que se chamava de "a Grande Besta".
</details>

<details><summary>Dica 3</summary>

Aleister Crowley. O livro diz ter sido ditado a ele em 1904, no Cairo, e o comentário final proíbe o estudo.
</details>

## Acertou?
O resultado começa com `https:`. O livro não tem barra, então você verá `-` onde deveria haver `/`.

[Ver solução](SOLUCAO.md) · [Próximo passo](../02-cd/README.md)
