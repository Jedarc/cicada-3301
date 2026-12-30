# Liber Primus / 3: a palavra-chave

[Desafios](../../README.md) · passo 3 de 5 · Difícil

![a página de boas-vindas](../../../artefatos/liber-primus/paginas/03.jpg)

## Onde estamos
Atbash e deslocamento não abrem as páginas 03 e 04. Agora cada runa anda um número diferente de posições, ditado por uma palavra-chave.

## Sua missão
Descobrir a palavra-chave das páginas 03 e 04 e decifrá-las. Depois faça o mesmo com as páginas 14 e 15. **As respostas são textos em inglês.**

## O que você tem
- Páginas [03](../../../artefatos/liber-primus/paginas/03.jpg) e [04](../../../artefatos/liber-primus/paginas/04.jpg): trecho `1`
- Páginas [14](../../../artefatos/liber-primus/paginas/14.jpg) e [15](../../../artefatos/liber-primus/paginas/15.jpg): trecho `5`

## Para entender
Na **cifra de Vigenère**, a chave se repete por cima do texto e cada letra da chave diz quanto aquela posição andou.

Se você **adivinhar** como o texto começa, a conta se inverte e a chave aparece. Esse palpite se chama *crib*.

Há uma armadilha: **algumas runas `ᚠ` (F) não foram cifradas**. Elas aparecem como F no texto original e não gastam letra da chave. Quando uma delas é tratada como cifrada, o texto vira lixo daquele ponto em diante.

## Ferramentas
- `python3 ferramentas/runas.py --trecho N --palpite "TEXTO"` mostra a chave que o palpite exigiria
- `python3 ferramentas/runas.py --trecho N --chave PALAVRA`
- `--f-em-claro 2,5` deixa sem cifra o 2º e o 5º `ᚠ` do trecho

## Dicas
<details><summary>Dica 1 (o palpite)</summary>

Um livro que recebe o leitor pode começar dando as boas-vindas.
</details>

<details><summary>Dica 2 (o resto do palpite)</summary>

Teste `"WELCOME WELCOME PILGRIM"`. A chave aparece repetida.
</details>

<details><summary>Dica 3 (os F das páginas 03 e 04)</summary>

Vá avançando: rode com a chave, ache onde o texto estraga e marque o `ᚠ` daquele ponto. A lista completa é `4,5,6,7,10,11,14,18,20,21,25`.
</details>

<details><summary>Dica 4 (a chave das páginas 14 e 15)</summary>

O livro fala muito em *circumference*. A chave é essa palavra com toda letra C trocada por F, e os F em claro são `2,3`.
</details>

## Acertou?
O primeiro texto saúda um peregrino. O segundo é a história de uma voz dentro da cabeça.

[Ver solução](SOLUCAO.md) · [Passo anterior](../02-atbash/README.md) · [Próximo passo](../04-primos/README.md)
