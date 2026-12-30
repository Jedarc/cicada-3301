<!-- navegação -->
[Início](../../../README.md) · [Comece aqui](../../../docs/00-introducao.md) · [Desafios](../../README.md) · [2012](../../../docs/01-2012.md) · [2013](../../../docs/02-2013.md) · [2014](../../../docs/03-2014.md) · [2015–2017](../../../docs/04-2015-2017.md) · [Liber Primus](../../../docs/05-liber-primus.md) · [Fontes](../../../docs/07-fontes.md)

---

# 2012 / 1: a primeira imagem

[Desafios](../../README.md) · passo 1 de 4 · Fácil

![a imagem postada no 4chan](../../../artefatos/2012/1CcV1.jpg)

## Onde estamos
Janeiro de 2012. Esta imagem aparece no 4chan, um fórum de postagens anônimas, sem explicação. Ela diz: *"Procuramos pessoas altamente inteligentes. Para encontrá-las, criamos um teste. Há uma mensagem escondida nesta imagem. Encontre-a, e ela o levará ao caminho até nós."*

## Sua missão
Achar a mensagem escondida. **A resposta é um endereço de internet.**

## O que você tem
- [`artefatos/2012/1CcV1.jpg`](../../../artefatos/2012/1CcV1.jpg), a própria imagem.

## Para entender
Um arquivo `.jpg` é uma sequência de bytes. O visualizador desenha a parte que descreve a imagem e ignora o resto, então dá para anexar texto ali sem mudar nada na tela. Você pode ler os bytes como texto:

```bash
tail -c 200 artefatos/2012/1CcV1.jpg    # mostra os últimos 200 bytes
```

O que aparecer pode não ser legível de cara.

## Ferramentas
`python3 ferramentas/cifra_de_cesar.py 'texto' [deslocamento]`

## Dicas
<details><summary>Dica 1</summary>

Olhe o final do arquivo. Há uma frase atribuída a alguém.
</details>

<details><summary>Dica 2</summary>

Quem assina a frase é um imperador romano. Que cifra leva o nome da família dele?
</details>

<details><summary>Dica 3</summary>

"Claudius" foi o quarto imperador. O número importa. Sem o deslocamento, a ferramenta lista os 26 possíveis.
</details>

## Acertou?
Você deve reconhecer o começo de um endereço de um site de hospedagem de imagens. Símbolos como `>` e `3` também foram deslocados.

[Ver solução](SOLUCAO.md) · [Próximo passo](../02-outguess/README.md)

---
Na história: [o que aconteceu em 2012](../../../docs/01-2012.md) (**conta as respostas**)
