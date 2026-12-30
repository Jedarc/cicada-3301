<!-- navegação -->
[Início](../../../README.md) · [Comece aqui](../../../docs/00-introducao.md) · [Desafios](../../README.md) · [2012](../../../docs/01-2012.md) · [2013](../../../docs/02-2013.md) · [2014](../../../docs/03-2014.md) · [2015–2017](../../../docs/04-2015-2017.md) · [Liber Primus](../../../docs/05-liber-primus.md) · [Fontes](../../../docs/07-fontes.md)

---

# 2012 / 4: o Mabinogion

[Desafios](../../README.md) · passo 4 de 4 · Média

## Onde estamos
Você tem a chave numérica e um texto embaralhado. O nome do subreddit escondia mais uma coisa: os usuários que postavam ali tinham apelidos que são anagramas ligados ao **Mabinogion**, uma coletânea medieval de contos do País de Gales, com histórias do Rei Arthur.

## Sua missão
Decifrar o texto e usar a lista de números do passo 2 para ler a instrução escondida nele. **A resposta é um número de telefone.**

## O que você tem
- [`artefatos/2012/02/mabinogion_transcript`](../../../artefatos/2012/02/mabinogion_transcript), o texto cifrado.
- A chave de 23 números do passo 3.
- O arquivo `saida/1CcV1.jpg.txt`, extraído no passo 2.

## Para entender
São duas camadas:
1. **Cifra com chave numérica.** É como a de César, mas cada letra tem seu próprio deslocamento, ditado pelo número correspondente da chave.
2. **Código de livro.** Cada par `linha:caractere` aponta uma letra do texto. Juntando as letras, sai a mensagem. Sem o livro certo, os números não dizem nada.

## Ferramentas
```bash
python3 ferramentas/decifrar_por_chave.py arquivo '3,1,4,1,5' > saida/livro.txt
python3 ferramentas/codigo_de_livro.py saida/livro.txt saida/1CcV1.jpg.txt
```
`3,1,4,1,5` é só um exemplo: use a sua chave.

## Dicas
<details><summary>Dica 1</summary>

A ferramenta subtrai a chave. Se o começo sair legível e falar de um rei famoso, está certo.
</details>

<details><summary>Dica 2</summary>

A chave reinicia a cada linha, e só letras consomem posições. A ferramenta já faz isso.
</details>

<details><summary>Dica 3</summary>

No código, o primeiro número é a linha e o segundo é o caractere, contando espaços e pontuação.
</details>

<details><summary>Dica 4</summary>

O começo faz sentido e o fim vira lixo? A chave está certa. Olhe os espaços duplos das linhas perto do erro: a transcrição não é perfeita.
</details>

## Acertou?
A mensagem é em inglês, começa com "Call us" e soletra os algarismos um a um.

[Ver solução](SOLUCAO.md) · [Passo anterior](../03-chave-do-subreddit/README.md) · Depois: [o que veio a seguir na história](../../../docs/01-2012.md)

---
Na história: [o que aconteceu em 2012](../../../docs/01-2012.md) (**conta as respostas**)
