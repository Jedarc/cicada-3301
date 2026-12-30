# 2014 / 1: autoconfiança

[Desafios](../../README.md) · passo 1 de 5 · Média

![a imagem de 2014](../../../artefatos/2014/stage01/zN4h51m.jpg)

## Onde estamos
Janeiro de 2014. No terceiro ano seguido, o 3301 publica uma imagem: *"Olá. Epifania está sobre vocês. Sua peregrinação começou."*

## Sua missão
Extrair a pista, descobrir de que texto ela fala e aplicar o código. **A resposta é um endereço `.onion`** (da rede Tor).

## O que você tem
- [`artefatos/2014/stage01/zN4h51m.jpg`](../../../artefatos/2014/stage01/zN4h51m.jpg), a imagem.
- [`artefatos/2014/self-reliance.txt`](../../../artefatos/2014/self-reliance.txt), o texto, um parágrafo por linha. **Só abra depois de tentar a charada.**

## Para entender
É um **código de livro** com quatro números: `3:3:13:5` quer dizer parágrafo 3, sentença 3, palavra 13, letra 5. Um caractere sozinho na linha entra direto no resultado.

## Ferramentas
- `ferramentas/extrair_outguess.sh imagem.jpg`
- `ferramentas/verificar_assinatura.sh saida/arquivo.txt`
- `python3 ferramentas/codigo_de_livro_paragrafo.py livro.txt codigo.txt`

## Dicas
<details><summary>Dica 1</summary>

O começo é o mesmo de sempre: há uma mensagem escondida na imagem.
</details>

<details><summary>Dica 2</summary>

"A obra de um homem reservado, que desejava transcender; confiava em si mesmo, para produzir de dentro." Procure um ensaísta do movimento transcendentalista.
</details>

<details><summary>Dica 3</summary>

O ensaio é *Self-Reliance* (Autoconfiança), de Ralph Waldo Emerson, de 1841.
</details>

## Acertou?
O resultado tem 16 caracteres antes de `.onion`.

[Ver solução](SOLUCAO.md) · [Próximo passo](../02-rsa/README.md)
