<!-- navegação -->
[Início](../README.md) · [Comece aqui](00-introducao.md) · [Desafios](../desafios/README.md) · [2012](01-2012.md) · [2013](02-2013.md) · [2014](03-2014.md) · [2015–2017](04-2015-2017.md) · **Liber Primus** · [Fontes](07-fontes.md)

---

# Liber Primus

## Onde está
- [75 páginas, 00 a 74](../artefatos/liber-primus/paginas/). O bloco final, 17 a 74, é numerado de 0 a 57 em algumas fontes
- [Transcrição mestre em runas](../artefatos/liber-primus/transcricao-runas.txt)
- [Texto claro conhecido](../artefatos/liber-primus/texto-claro.txt)
- [Texto claro em português](../artefatos/liber-primus/texto-claro-pt.txt) (tradução nossa, não oficial: para resolver, use o inglês, porque gematria e chaves não sobrevivem à tradução)

![página 00, o aviso](../artefatos/liber-primus/paginas/00.jpg)

## Estado
| Páginas | Situação |
|---|---|
| 00 a 16 | Resolvidas |
| 17 a 72 | **Sem solução** (56 páginas) |
| 73 ("An End") e 74 ("Parable") | Resolvidas |

## Gematria Primus: 29 runas, 29 primeiros primos
`F=2 U=3 TH=5 O=7 R=11 C/K=13 G=17 W=19 H=23 N=29 I=31 J=37 EO=41 P=43 X=47 S/Z=53 T=59 B=61 E=67 M=71 L=73 NG=79 OE=83 D=89 A=97 AE=101 Y=103 IA=107 EA=109`

## Técnicas que funcionaram
- Transliteração direta.
- Atbash (alfabeto invertido), com ou sem deslocamento.
- Vigenère sobre as 29 runas, com chaves tiradas do próprio texto (ex.: `DIVINITY`, `FIRFUMFERENFE`), com algumas runas F deixadas em claro.
- Página 73: fluxo `totiente(primo_n) = primo_n − 1`, módulo 29.

As próprias páginas avisam: "THE PRIMES ARE SACRED. THE TOTIENT FUNCTION IS SACRED."

## A pendência mais concreta
A página 73 diz que existe na deep web uma página cujo hash é:

```
36367763ab73783c7af284446c59466b4cd653239a311cb7116d4618dee09a8425893dc7500b464fdaf1672d7bef5e891c6e2274568926a49fb4f45132c2a8b4
```

São 512 bits. O algoritmo não é informado, e a página nunca foi encontrada.

## Por onde atacar (opinião)
- O texto cifrado das páginas não resolvidas é estatisticamente quase uniforme, com pouquíssimas runas repetidas em sequência. Isso aponta para cifra de fluxo longa ou autokey, não Vigenère de chave curta. Análise de frequência sozinha não vai render.
- Hipóteses baratas de automatizar: fluxos derivados de primos e totiente com deslocamentos e reinícios por seção; crib dragging com o vocabulário das páginas resolvidas.
- A comunidade já tentou muita coisa em força bruta. Registre o que testar, para não repetir.

---
[← 2015–2017](04-2015-2017.md) · [Assinaturas PGP →](06-assinaturas-pgp.md)
