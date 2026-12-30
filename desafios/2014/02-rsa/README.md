# 2014 / 2: a chave pequena demais

[Desafios](../../README.md) · passo 2 de 5 · Média

![a imagem 1033](../../../artefatos/2014/1033.jpg)

## Onde estamos
O endereço do passo anterior mostrava só esta imagem, chamada `1033.jpg`.

## Sua missão
Extrair a mensagem e decifrá-la. **A resposta é outro endereço `.onion`.**

## O que você tem
[`artefatos/2014/1033.jpg`](../../../artefatos/2014/1033.jpg).

## Para entender
**RSA** é uma cifra de duas chaves. O `n` público é o produto de dois primos secretos, `p` e `q`. Quem consegue **fatorar** `n` descobre `p` e `q` e decifra a mensagem. Com chaves atuais isso é inviável; aqui o `n` tem só 432 bits, pequeno o bastante para ser fatorado.

## Ferramentas
- `ferramentas/extrair_outguess.sh imagem.jpg`
- `ferramentas/verificar_assinatura.sh saida/arquivo.txt`
- `python3 ferramentas/decifrar_rsa.py mensagem.txt p q`

## Dicas
<details><summary>Dica 1</summary>

A mensagem extraída traz `e`, `n` e um bloco cifrado.
</details>

<details><summary>Dica 2</summary>

Você precisa de `p` e `q`. Programas como o CADO-NFS e o YAFU fatoram um número desse tamanho em algumas horas num computador comum.
</details>

<details><summary>Dica 3 (os fatores, para não esperar)</summary>

```
p = 97513779050322159297664671238670850085661086043266591739338007321
q = 77506098606928780021829964781695212837195959082370473820509360759
```
</details>

## Acertou?
O resultado termina em `.onion`.

[Ver solução](SOLUCAO.md) · [Passo anterior](../01-autoconfianca/README.md) · [Próximo passo](../03-paciencia/README.md)
