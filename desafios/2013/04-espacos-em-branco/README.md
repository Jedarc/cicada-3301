# 2013 / 4: a mensagem em branco

[Desafios](../../README.md) · passo 4 de 4 · Média

## Onde estamos
Você montou uma tabela de runas. Como a primeira imagem de cada ano, ela guarda algo.

## Sua missão
Extrair a mensagem escondida e conseguir lê-la. **A resposta é um endereço.**

## O que você tem
- A imagem gerada no passo 3, ou [`artefatos/2013/gematria-primus.jpg`](../../../artefatos/2013/gematria-primus.jpg).

## Para entender
Espaço e tab parecem iguais na tela, mas são bytes diferentes. Dois símbolos distintos bastam para escrever qualquer coisa: é o **binário**. Cada grupo de 8 bits forma um caractere na tabela **ASCII**.

## Ferramentas
- `ferramentas/extrair_outguess.sh imagem.jpg`
- `ferramentas/verificar_assinatura.sh saida/arquivo.txt`
- `python3 ferramentas/espacos_para_texto.py mensagem.asc`
- `cat -A arquivo` mostra os tabs como `^I`.

## Dicas
<details><summary>Dica 1</summary>

A mensagem extraída parece vazia, mas tem assinatura. O que foi assinado?
</details>

<details><summary>Dica 2</summary>

Espaço vale 0 e tab vale 1.
</details>

## Acertou?
O texto é um convite e termina com um endereço `.onion`, da rede Tor. **Não o visite.**

[Ver solução](SOLUCAO.md) · [Passo anterior](../03-761/README.md) · Depois: [o que veio a seguir na história](../../../docs/02-2013.md)
