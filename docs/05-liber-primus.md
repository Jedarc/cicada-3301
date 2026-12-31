[Início](../README.md) · [Desafios](../desafios/README.md)

# Liber Primus

## Quer resolver em vez de ler?
[Desafios do Liber Primus](../desafios/README.md#liber-primus): das primeiras runas até as páginas que ninguém decifrou. O resto desta página conta as soluções.

## Onde está
- [75 páginas, 00 a 74](../artefatos/liber-primus/paginas/). O bloco final, 17 a 74, é numerado de 0 a 57 em algumas fontes
- [Transcrição mestre em runas](../artefatos/liber-primus/transcricao-runas.txt), [conferida com as imagens](10-registro-de-testes.md#o-que-o-papel-mostra). Ela não traz as aspas e os apóstrofos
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

## Como as páginas resolvidas foram abertas
Ninguém precisou descobrir o alfabeto: a tabela da Gematria Primus foi entregue pelo próprio 3301 [em 2013](02-2013.md). Com ela, qualquer página vira letras. O trabalho é desfazer a cifra que vem por cima, e não há um método único.

| Páginas | Cifra | O que ela faz | O que denuncia ou abre |
|---|---|---|---|
| 05, 10 a 13, 16, 74 | nenhuma | cada runa já é a letra certa | basta transliterar e sai inglês |
| 01 | **Atbash** | alfabeto de trás para a frente: a primeira runa vale a última | não tem chave: é só tentar |
| 06 a 09 | Atbash e deslocamento de 3 | inverte e anda 3 posições | são 29 deslocamentos possíveis: dá para testar todos |
| 03, 04 | **Vigenère**, chave `DIVINITY` | cada posição anda o tanto que a letra da chave manda, e a chave se repete | adivinhar o começo (`WELCOME`) revela a chave |
| 14, 15 | Vigenère, chave `FIRFUMFERENFE` | o mesmo | a frequência das letras lembrava inglês, mas não fechava |
| 73 | **fluxo de primos** | a 1ª runa anda 2−1, a 2ª 3−1, a 3ª 5−1, e assim por diante | a página 05 avisa: os primos e a função totiente são sagrados |

O Atbash é antigo: nasceu no alfabeto hebraico e o nome junta as primeiras e as últimas letras dele. A Vigenère é do século 16. A função totiente de um primo é o próprio primo menos 1.

**O que está registrado e o que é reconstrução.** As [notas de quem resolvia na época](https://github.com/cicada-solvers/The-Complete-Cicada3301-Archive/blob/8300e9a242257934c91fcc4fc315b70632c25e01/2014/additional%20docs/Titanpads%20from%20time%20of%20solving/The%20complete%20story%20of%20onion%206.txt) contam o caso das páginas 14 e 15: a contagem de letras batia com o inglês, menos em algumas, e isso levou primeiro a suspeitar de outra cifra. A chave é *circumference* com F no lugar de C, e duas runas F ficaram sem cifra, o que atrapalhou. Para as outras páginas não encontrei registro de como a ideia surgiu; a última coluna mostra um caminho que funciona hoje, e você pode refazê-lo nos [desafios](../desafios/README.md#liber-primus).

## Por que as outras resistem
Nas páginas 17 a 72 não se sabe qual é o método, e o texto quase não dá pistas.

- **As letras ficam niveladas.** Em um texto, algumas letras aparecem muito mais que outras, e as cifras simples preservam esse desequilíbrio. Ali as 29 runas aparecem quase na mesma proporção, como em um sorteio. Isso descarta Atbash, deslocamento e substituição, e torna improvável uma chave curta.
- **A chave parece longa ou sem repetição.** Se for aleatória e não estiver escondida em lugar nenhum, decifrar é impossível, com qualquer computador.
- **As runas F multiplicam as tentativas.** Se algumas ficaram sem cifra, como nas páginas resolvidas, cada hipótese de chave precisa testar também quais pular.
- **Não há como saber se você está perto.** Um método quase certo pode produzir o mesmo lixo que um totalmente errado.

Há uma brecha: uma runa repetida duas vezes seguidas deveria aparecer em 3,4% dos casos, e na maioria desses trechos aparece em 0,5% a 1%. O acaso não faz isso, então o método provavelmente evita repetir a runa anterior. Ninguém explicou como. Para medir você mesmo: `python3 ferramentas/estatisticas_runas.py`.

## Ler e decifrar as runas
[`ferramentas/runas.py`](../ferramentas/runas.py) translitera a transcrição e aplica Atbash, deslocamento, Vigenère e o fluxo de primos.

```bash
python3 ferramentas/runas.py --listar        # os trechos da transcrição
python3 ferramentas/runas.py --trecho 7      # um trecho sem solução, transliterado
python3 ferramentas/runas.py --trecho 0 --atbash --chave SUACHAVE   # teste uma hipótese
```

<details><summary>Como reproduzir cada trecho já resolvido (spoiler)</summary>

| Trecho | Conteúdo | Comando: `python3 ferramentas/runas.py ...` |
|---|---|---|
| 0 | Um aviso | `--trecho 0 --atbash` |
| 1 | Boas-vindas | `--trecho 1 --chave DIVINITY --f-em-claro 4,5,6,7,10,11,14,18,20,21,25` |
| 2 | Um pouco de sabedoria | `--trecho 2` |
| 3 | Primeiro koan | `--trecho 3 --atbash --deslocamento 3` |
| 4 | A perda da divindade | `--trecho 4` |
| 5 | Segundo koan | `--trecho 5 --chave FIRFUMFERENFE --f-em-claro 2,3` |
| 6 | Uma instrução | `--trecho 6` |
| 16 | Um fim | `--trecho 16 --primos --f-em-claro 4` |
| 17 | Parábola | `--trecho 17` |

A saída usa a grafia das runas: não há runa para K, Q ou V, e uma runa só vale `ING` ou `NG`. Por isso aparecem `LICE` (like), `CWESTIAN` (question) e `THNGS` (things).

</details>

Os trechos 7 a 15 seguem sem solução. O trecho 10 tem só algumas runas no meio de números.

## A pendência mais concreta
A página 73 diz que existe na deep web uma página cujo hash é:

```
36367763ab73783c7af284446c59466b4cd653239a311cb7116d4618dee09a8425893dc7500b464fdaf1672d7bef5e891c6e2274568926a49fb4f45132c2a8b4
```

São 512 bits. O algoritmo não é informado, e a página nunca foi encontrada.

## Por onde atacar (opinião)
- Comece pelo resumo: [o que sabemos hoje](11-o-que-sabemos.md).
- Procure a regra que evita runas repetidas. Um livro ou o próprio texto como chave, sozinhos, já estão descartados.
- Hipóteses baratas de automatizar: fluxos derivados de primos e totiente com deslocamentos e reinícios por seção; crib dragging com o vocabulário das páginas resolvidas.
- A comunidade já tentou muita coisa em força bruta. Veja o [registro de testes](10-registro-de-testes.md) antes de começar.
- Desenhos e a tabela da página 32: [pistas em aberto](09-pistas-em-aberto.md).

---
[← 2015–2017](04-2015-2017.md) · [Assinaturas PGP →](06-assinaturas-pgp.md)
