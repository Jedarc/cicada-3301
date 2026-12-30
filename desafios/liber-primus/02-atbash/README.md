# Liber Primus / 2: o alfabeto ao contrário

[Desafios](../../README.md) · passo 2 de 5 · Fácil

![a primeira página em runas](../../../artefatos/liber-primus/paginas/01.jpg)

## Onde estamos
A primeira página em runas, lida direto, não forma palavras. O alfabeto foi trocado.

## Sua missão
Decifrar a página 01 e depois a história das páginas 06 a 09. **As duas respostas são textos em inglês.**

## O que você tem
- [Página 01](../../../artefatos/liber-primus/paginas/01.jpg)
- Páginas [06](../../../artefatos/liber-primus/paginas/06.jpg), [07](../../../artefatos/liber-primus/paginas/07.jpg), [08](../../../artefatos/liber-primus/paginas/08.jpg) e [09](../../../artefatos/liber-primus/paginas/09.jpg)

Na transcrição, elas são os trechos `0` e `3`.

## Para entender
**Atbash** é escrever o alfabeto de trás para a frente: a primeira letra vira a última, a segunda vira a penúltima. Aqui o alfabeto tem 29 runas.

Um **deslocamento** (como na cifra de César) pode vir por cima: depois de inverter, anda-se algumas posições.

## Ferramentas
- `python3 ferramentas/runas.py --trecho N --atbash`
- `python3 ferramentas/runas.py --trecho N --atbash --deslocamento 1`

## Dicas
<details><summary>Dica 1</summary>

A página 01 usa só o Atbash.
</details>

<details><summary>Dica 2</summary>

A história usa Atbash e mais um deslocamento. São só 29 possíveis: teste todos.
</details>

<details><summary>Dica 3 (como testar todos)</summary>

```bash
for deslocamento in $(seq 0 28); do
  echo "$deslocamento: $(python3 ferramentas/runas.py --trecho 3 --atbash --deslocamento $deslocamento | head -c 60)"
done
```
</details>

## Acertou?
A página 01 é um aviso ao leitor. A história é sobre um aluno que não sabe responder quem é.

[Ver solução](SOLUCAO.md) · [Passo anterior](../01-alfabeto/README.md) · [Próximo passo](../03-vigenere/README.md)
