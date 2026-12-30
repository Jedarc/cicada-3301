# 2014 / 3: paciência é uma virtude

[Desafios](../../README.md) · passo 3 de 5 · Difícil

## Onde estamos
A nova página mostrava um número hexadecimal que crescia sozinho, com o comentário *"Patience is a virtue"*. Cerca de um dia depois, ela virou um texto hexadecimal de 3,6 MB com o comentário `761`.

## Sua missão
Descobrir o que há nesse hexadecimal e seguir até o fim. **A resposta é outro endereço `.onion`.**

## O que você tem
[`index.html.2`](../../../artefatos/2014/stage03/cu343l33nqaekrnw.onion/index.html.2), a página final. É grande: o GitHub não a mostra inteira.

## Para entender
- **Cabeçalho de arquivo:** todo JPEG começa com os bytes `FF D8` e termina com `FF D9`.
- **Inverter os bits:** XOR com `FF` troca cada 0 por 1 e vice-versa.
- **Transposição de colunas:** as letras estão certas, mas fora de ordem. Escreva em linhas de tamanho fixo e reordene as colunas.

## Ferramentas
- `python3 ferramentas/separar_imagens.py pagina.html prefixo_de_saida`
- `ferramentas/extrair_outguess.sh imagem.jpg`
- `python3 ferramentas/xor_de_mensagens.py primeira.txt segunda.txt terceira.txt saida.txt`
- `ferramentas/verificar_assinatura.sh arquivo.txt`
- `python3 ferramentas/reordenar_colunas.py 'texto' '2,1,3'`

## Dicas
<details><summary>Dica 1</summary>

Os primeiros bytes são `00 27`. Inverta os bits e veja o que eles viram.
</details>

<details><summary>Dica 2</summary>

São três imagens em sequência, e a última está de trás para a frente. Cada uma esconde uma mensagem hexadecimal. Três mensagens do mesmo tamanho pedem XOR entre elas.
</details>

<details><summary>Dica 3</summary>

O texto final usa 14 colunas.
</details>

<details><summary>Dica 4 (a ordem das colunas)</summary>

`3,9,10,2,13,14,12,5,6,8,4,1,7,11`
</details>

## Acertou?
A frase final está em inglês e termina num endereço, ao qual falta a última letra de `.onion`.

[Ver solução](SOLUCAO.md) · [Passo anterior](../02-rsa/README.md) · [Próximo passo](../04-quadrado-magico/README.md)
