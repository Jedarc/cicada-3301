[Início](../README.md) · [Desafios](../desafios/README.md)

# Registro de testes

**Quer só o resumo?** Leia [O que sabemos hoje](11-o-que-sabemos.md).

Tudo o que já tentamos nas páginas sem solução do Liber Primus, para ninguém repetir sem querer. **Nenhuma página foi aberta.** Estado em 31 de dezembro de 2026.

São 55 páginas com runas: 12.956 runas, os trechos 7 a 15 da [transcrição](../artefatos/liber-primus/transcricao-runas.txt).

## Como ler
Procurar uma chave é como testar chaves numa fechadura: se nenhuma abre, a culpa pode ser da chave ou da mão. Por isso cada busca teve dois controles:

- **Mensagem plantada:** ciframos um texto nosso com o método testado. A busca precisa achá-lo.
- **Runas sorteadas:** a busca roda também em puro sorteio. Se a página real só empata com o sorteio, o que saiu é ruído.

## O que as páginas mostram
| Medida | Páginas sem solução | Sorteio |
|---|---|---|
| Runas usadas de forma desigual | não | não |
| Runa igual à anterior | **0,66%** (86 vezes) | 3,4% |
| Blocos, períodos e trechos que se repetem | não | não |
| Primeira runa de cada linha | **fora do padrão** | normal |

- **As repetidas são a única marca da cifra.** Alguma regra evita repetir a runa anterior. A comunidade conhece isso há anos.
- **A primeira runa da linha é diagramação.** As runas largas não cabem no fim da linha e descem para a seguinte. Uma simulação só com a [largura exata das letras](#o-que-o-papel-mostra) dá o mesmo efeito (o desvio cai de z = 4,0 para −0,8). Sinal de que o texto foi cifrado antes de ser distribuído nas linhas.
- **O F não segue a regra antiga.** Nas páginas resolvidas com chave, os 14 F do texto ficaram sem cifrar. Com essa regra, aqui haveria entre 660 e 830 F; há 458, o normal de um sorteio.

## O que o papel mostra
As imagens não guardam data, mas guardam o programa. As páginas **17 a 74** têm o mesmo perfil de cor, o do Ghostscript, que converte PDF em imagem. Ou seja: **saíram de um lote só**, provavelmente de um PDF. Nesse lote estão as páginas fechadas e também a 73 e a 74, que já foram lidas. O arquivo não separa um grupo do outro.

Em um PDF, cada runa ocupa sempre a mesma largura. Com isso, um leitor nosso releu as linhas direto da imagem, com erro típico de 0,3 pixel:

| Pergunta | Resposta |
|---|---|
| A transcrição está certa? | **sim**: 555 das 594 linhas fechadas (12.225 runas) conferem, sem nenhuma runa trocada. As outras 39 ficam sobre desenhos e não foram lidas |
| Há sinais invisíveis entre as runas? | nenhum deixou espaço sobrando nessas linhas |
| A quebra de linha esconde algo? | não: o programa enche a linha e quebra. Primeiras e últimas runas não foram escolhidas |

### Sinais que faltam na transcrição
O papel tem aspas e apóstrofos que a [nossa transcrição](../artefatos/liber-primus/transcricao-runas.txt) não traz. A [comunidade já os conhecia](https://uncovering-cicada.fandom.com/wiki/Liber_Primus_Unsolved_Pages).

| Sinal | Onde, nas páginas fechadas (página/linha) |
|---|---|
| Apóstrofo | 21/8 `ᛗᛉᛁ'ᚹ`, 38/2 `ᚫᚩ'ᚣ`, 52/4 `ᛈᛖ'ᛏ`, 58/10 `ᛉᛚᛄ'ᚳ` |
| Aspas, do começo ao fim | 23/10 a 24/1, 39/4 a 39/5, 57/4 a 57/5, 57/9 a 57/11, 59/3 a 59/6, 59/6 a 60/1, 70/3 a 70/6 |
| Pontuação de frase anotada como simples separador | 22/5, 28/11, 55/2, 63/5 |

**Por que importa:** na página 14, já lida, `ᚱᚹᚾ'ᛒ` é *DON'T*. Se o texto for em inglês, a runa depois do apóstrofo deve ser S, T, D ou M. Quem achar uma solução precisa acertar as quatro. Uma chave errada acerta todas por acaso 1 vez em cada 2.800.

## Já avaliamos todos os tipos de cifra?
Não, e ninguém consegue: sempre dá para inventar mais uma. Mas muitas famílias deixam uma marca que não depende da chave. Se a marca não está nas páginas, a família inteira sai de uma vez.

| Família | Situação | Por quê |
|---|---|---|
| Troca simples de letras, Atbash, César | descartada | as letras comuns continuariam comuns |
| Só embaralhar a ordem das letras | descartada | idem |
| Palavra-chave repetida e tabelas (Vigenère, Beaufort, Trithemius, Alberti) | descartada até 3.000 runas de período fixo | o período apareceria |
| As mesmas, pulando valores da chave | descartada só para chaves curtas | com pulos, o sinal some em chaves longas |
| Rotores com alfabetos fixos | descartada até 3.000 posições | idem |
| Blocos de 2 a 5 runas (Hill, tabelas de pares) | descartada | haveria muitos blocos repetidos |
| Texto como chave: livro, iniciais ou a própria mensagem | descartada sozinha | texto tem letras preferidas, e elas vazariam |
| Runa que depende de outra cifrada, até 80 antes | descartada com tabela fixa | haveria ligação entre as duas |
| Duas camadas: livro + primos, contador, Fibonacci ou palavra | testada em parte | só com os livros e camadas da lista abaixo |
| Alfabeto embaralhado por uma palavra | testada em parte | [10.633 alfabetos](#e-se-o-alfabeto-estiver-embaralhado); com sequência conhecida e sem pulos, vale para qualquer alfabeto |
| Alfabeto que se reorganiza a cada letra (Chaocipher, baralho) | testada em parte | Chaocipher daria umas 450 repetidas; veja as simulações abaixo |
| Salt | testada em parte | veja a seguir |
| Números calculados do livro, como a soma de cada linha | em aberto | não deixam marca; só testamos os livros da lista |
| Cifras modernas (RC4, AES, hash) e chave sorteada | em aberto | o resultado parece sorteio; sem a chave não há o que ver |

Todas as famílias de "letra + chave" ainda precisariam de uma regra extra para explicar a falta de repetidas.

Para ver as marcas, ou testar um livro seu como chave:

```bash
python3 ferramentas/descartar_cifras.py
python3 ferramentas/descartar_cifras.py meu-livro.txt   # em inglês, dentro da pasta do repositório
```

## E se houver um salt?
Salt é um pedaço aleatório misturado à senha, para a mesma senha dar resultados diferentes. Ele costuma ficar à vista, no começo da mensagem.

| Hipótese | Como testamos | Resultado |
|---|---|---|
| A 1ª runa (ou a última) de cada linha, frase, palavra ou página escolhe a chave | trechos com o mesmo salt coincidiriam em 6% das posições | 3,4% a 3,5%: acaso |
| Um pedaço da página somado, colado ou intercalado à chave | 52 salts por página, 881 chaves | igual ao sorteio |
| Senha + salt passando por hash ou RC4 | 277 senhas, 21 salts por página, 7 algoritmos | igual ao sorteio |

**Limite:** um salt longo, diferente em cada página, com uma senha que não está na lista, passaria despercebido.

## Por que quase não há runas repetidas?
Cifrar um texto qualquer daria umas 446 repetidas; o livro tem 86. Simulamos várias regras, 25 vezes cada, para ver quais chegam perto.

| Regra simulada | Repetidas | Combina com o livro? |
|---|---|---|
| Chave comum, Chaocipher | 450 | não |
| Pular um valor da chave quando a runa repetiria | 16 | não |
| Pular até parar de repetir | 0 | não |
| Pular só em 4 de cada 5 vezes, ao acaso | 97 | **sim** |
| Nunca repetir, e depois espalhar 10% de runas falsas | 87 | **sim** |
| Nunca repetir, com 6 ou 7 sinais a mais que não são escritos | 80 a 89 | **sim** |
| Nunca repetir, e depois embaralhar blocos de 5 runas | 88 | não: as repetidas cairiam em posições regulares |
| Baralho sem chave: a runa usada muda de lugar | varia | quase nunca: 2 de 300 baralhos imitaram as páginas |

No baralho simulado, toda repetida viria da mesma letra do texto. As posições das 86 dentro das palavras não combinam com nenhuma letra que testamos.

- **O que sobra:** as três regras marcadas com sim deixam a mesma marca, e não dá para separá-las só pelas runas. A das runas falsas já tinha sido proposta no registro do Pastebin citado no fim da página, porque também explicaria palavras compridas demais.
- **Por que importa:** com runas falsas no meio, uma chave certa sairia do passo a cada dez runas. Por isso refizemos a busca [aceitando runas falsas](#e-se-houver-runas-falsas).

### Sinais que não são escritos
A ideia vem de [outro projeto](https://github.com/y22t19053/cicada3301). A cifra teria uns 36 sinais, dos quais só 29 são runas. Os outros não aparecem no papel, mas contam como "o anterior". Se saem ᚠ, um sinal mudo e ᚠ, a gente vê duas ᚠ seguidas. É a única das três que chega perto de 86 sem ajustar uma porcentagem.

Nela, os saltos da chave não são ao acaso: dá para prever todos. Testamos de 30 a 41 sinais, com 33 sequências e 332 palavras como chave, em cada página, e as sequências também em cada seção. São 19 milhões de tentativas. **Nenhuma abriu**, e 38 de 40 textos plantados abriram.

**Limite:** só vale para essas chaves e para texto em inglês.

## O eco de cinco em cinco
Dentro de uma mesma palavra, runas a cinco posições de distância são iguais mais vezes do que deviam. A observação é de outros projetos; refizemos a conta do zero.

| Medida | Valor |
|---|---|
| Iguais a 5 de distância, na mesma palavra | 104 em 2.105 (**4,9%**; o acaso dá 3,4%) |
| Iguais a 5 de distância, em palavras diferentes | 3,4%: acaso |
| Chance de um sorteio mostrar algo assim, contando todas as distâncias que olhamos | cerca de 1 em 90 |

- **Se fosse real,** a cifra giraria em ciclos de cinco dentro da palavra.
- **O que pesa contra:** com o alfabeto na ordem normal, as runas a cinco de distância que são *diferentes* também guardariam um rastro do inglês. Esse rastro não aparece.
- **Conclusão:** ou é sorte, ou o alfabeto da cifra está embaralhado. Só com estas páginas não dá para decidir, e [procurar esse alfabeto](#e-se-o-alfabeto-estiver-embaralhado) não deu em nada.

## E se o alfabeto estiver embaralhado?
É comum embaralhar o alfabeto com uma palavra: com CICADA, ele começaria por C, I, A, D e depois viria o resto. Também pode ser que o texto não esteja em inglês. Testamos as duas ideias juntas.

**Sem adivinhar o alfabeto.** Runas cifradas com o mesmo valor de chave formam uma troca simples de letras. Se a sequência da chave está certa, as repetições aparecem, seja qual for o alfabeto ou o idioma.

| O que testamos | Resultado |
|---|---|
| 33 sequências (primos, totiente, Fibonacci, π, quadrados...), contadas por livro, seção, página, linha, palavra e frase: 87.404 combinações | a melhor marcou 4,6; a certa marcaria de 33 a 461 |

**Limite:** só vale se a chave não perde o passo. Pulos e runas falsas que atrasam a chave escondem o sinal.

**Adivinhando a palavra.** Para cobrir esse limite, buscamos aceitando pulos e runas falsas:

| Busca | Tamanho | Textos plantados que abriram | Páginas |
|---|---|---|---|
| 10.633 alfabetos, 333 chaves, 15 modos de uso, em inglês | 44 bilhões | 45 de 60 com pulos, 27 de 60 com falsas | igual ao sorteio |
| Os mesmos, em latim | 44 bilhões | 42 e 23 de 60 | igual ao sorteio |
| Os mesmos, em inglês antigo | 44 bilhões | 42 e 22 de 60 | igual ao sorteio |
| Alfabeto normal, os 63 livros como chave, texto em latim ou inglês antigo | 3,9 trilhões, com os controles | iniciais de linha: 18 e 13 de 20; livro + primos: 4 de 20 | nada legível |

- **Cada página foi testada desde o começo da chave.** Uma chave que continua de uma página para a outra só entra no primeiro teste.
- **O ponto fraco:** com runas falsas, a busca acha menos da metade dos casos. Não achar pesa contra, mas não encerra o assunto.
- **O modelo de inglês antigo** foi treinado só com o *Beowulf*, então é o menos confiável dos três.

## Frases que somam primos
Trocando cada runa pelo seu número primo e somando, as frases já decifradas dão primos demais. Também já tinha sido notado por outros; conferimos.

| Frases | Somas ímpares | Primas | Por acaso |
|---|---|---|---|
| Todas as páginas resolvidas | 62 | **44** | 18 |
| Aviso (trecho 0) | 9 | **9** | 3 |
| Uma instrução (trecho 6) | 5 | **5** | 2 |
| Parábola (trecho 17) | 4 | **4** | 1 |
| Os dois koans (trechos 3 e 5) | 16 | 5 | 4 |

O autor montou as próprias frases para somarem primos; os koans fogem à regra. 

**O ajuste está nas frases curtas.** Contando todas as frases, com soma par ou ímpar:

| Frases | Até 7 palavras | 8 a 15 palavras |
|---|---|---|
| Páginas resolvidas, texto claro | **37 de 54** (acaso: 9) | 5 de 29 (acaso: 4) |
| Páginas resolvidas, runas ainda cifradas | 3 de 26 (acaso: cerca de 4) | no acaso |
| Páginas não resolvidas, runas cifradas | **18 de 55** (acaso: 8) | no acaso |

**Para que serve:** é um selo de qualidade. Uma decifração verdadeira deve trazer frases curtas que somam primos, e uma inventada não. Para conferir uma: `python3 ferramentas/somar_frases.py solucao.txt`.

### O excesso nas páginas não resolvidas
Outra pessoa já tinha [notado](https://github.com/dbourdeau/cyphersolver/issues/3028). Fomos atrás da causa:

| Pergunta | Resposta |
|---|---|
| Outra tabela de primos daria o mesmo? | quase nunca: 0,2% das tabelas embaralhadas |
| Está concentrado em uma parte do livro? | não: 8 de 27 na primeira metade, 10 de 28 na segunda |
| Essas frases são só letras trocadas de lugar? | não: as runas nelas são tão variadas quanto num sorteio |
| Tirar uma runa das outras frases leva a primos, como se houvesse runas falsas? | não mais que o normal: 73%, contra 63% ± 7% |
| As runas repetidas caem mais nelas? | não dá para dizer: são só 2 |

- **A favor:** o acaso daria 18 ou mais em menos de 1 a cada 1.000 vezes, e o desenho é o mesmo das páginas resolvidas: só nas frases curtas.
- **Contra:** com a [pontuação corrigida](#sinais-que-faltam-na-transcrição) surgem três frases curtas novas, e nenhuma soma primo: 18 de 58. Nas páginas resolvidas, o autor ajustou o texto claro, e a cifra desmancha as somas. Não achamos cifra que explique o excesso sobreviver aqui. Além disso, já olhamos muitas medidas, e alguma sempre se destaca.
- **Conclusão:** é a marca mais estranha depois das repetidas, mas não sabemos se é real nem o que significaria.

### As somas do próprio livro como chave
Uma mensagem assinada de 2016 diz que os números do *Liber Primus* são a direção. Testamos se as somas dizem quanto andar no alfabeto.

| Ideia | Tamanho | Textos plantados | Páginas |
|---|---|---|---|
| A soma das runas cifradas de uma palavra, linha, frase ou página decifra a próxima; ou as somas em fila, uma por runa | 6.054 combinações, com qualquer alfabeto e idioma | a certa marca de 50 a 246 | a melhor marcou 4,6 |
| Somas das páginas resolvidas em fila, uma por runa | 239 mil combinações, com qualquer alfabeto e idioma | mesmo método da linha de cima | 5,4; sem a 1ª runa de cada linha, que a diagramação altera, 4,5 |
| A soma do texto **já decifrado** da parte anterior decifra a próxima, em cadeia | 658 mil decifrações, em inglês | 16 de 16 abriram | igual ao sorteio |
| Somas em fila, das páginas resolvidas e não resolvidas, aceitando pulos e runas falsas | 192 filas, 6,9 bilhões com os controles | 16 de 20 abriram | nada passou do filtro |

**Limite:** só somas simples (primos ou posição no alfabeto) e algumas contas em cima delas. As três primeiras linhas não aceitam runas falsas.

## A página da deep web
A página 73 dá só o hash de 512 bits de uma página, sem endereço. Um hash confirma um arquivo que se tem em mãos, mas não diz onde ele está.

| Teste | Alcance | Resultado |
|---|---|---|
| Hash de tudo o que está guardado | 2.473 arquivos dos acervos e do repositório, com variações de quebra de linha e linha por linha | nenhum igual |
| Hash dos endereços `.onion` conhecidos | 23 endereços, em várias formas de escrever | nenhum igual |
| Endereço escondido no próprio hash | [teoria publicada](https://monokro.me/cicada-3301-has-the-illumination-been-concealed): os 8 primeiros sinais de cada linha formariam um `.onion` | sem apoio: a diferença que motivou a ideia aparece em 74% dos hashes sorteados, e não há cópia desse endereço nos dois sites-ponte que consultamos |
| Cópias de endereços do 3301 na Wayback Machine | 13 endereços consultados, 6 páginas baixadas | nenhum igual |

- **Algoritmos:** 18 de 512 bits. SHA-512, SHA3, Keccak, BLAKE2b, BLAKE-512, Streebog, Skein, Grøstl, JH, MD6, CubeHash, LSH, três versões do Whirlpool e três do FNV. Os que faltavam vieram do [dwh-hashkit](https://github.com/tweqx/dwh-hashkit), que lemos antes e rodamos em container sem internet. Dois arquivos com mais de 120 MB só passaram pelos seis primeiros que testamos.
- **As seis páginas da Wayback:** quatro são só um aviso do site-ponte `onion.to`. As outras duas são originais, de 7 de janeiro de 2014: a página "Patience is a virtue" com 340 e depois 402 caracteres, enquanto o texto ainda crescia. O conteúdo confere com a [cópia que temos](../artefatos/2014/stage03/cu343l33nqaekrnw.onion/index.html).
- **Outros acervos da época:** o maior que achamos, o [arquivo do Gwern](https://gwern.net/dnm-archive), é quase todo de mercados ilegais, e não baixamos. Não achamos públicos os dados das pesquisas acadêmicas de 2013.
- **O que falta olhar:** o índice da Wayback lista 10.546 arquivos de 658 endereços da rede Tor, guardados pelo `onion.to` entre 2013 e 2015. Uns 6.800 são texto. Só consultamos o índice: o conteúdo é desconhecido e pode ser ilegal.
- **Não acessamos nenhum endereço `.onion`.** Os curtos daquela época deixaram de funcionar na rede Tor em 2021. Resta alguém ter guardado uma cópia exata, byte a byte.

## E se o resultado não for texto?
Olhamos as páginas cruas e depois de aplicar primos, contador e cinco palavras-chave. Convertemos as runas em bytes de oito jeitos e procuramos começo de arquivo (imagem, zip, PDF, áudio), texto comum, endereço `.onion` e sinais de compressão. **Nada:** o maior pedaço legível tem 15 letras e sinais, e em sorteios iguais dá 16.

## Buscas de chave
| Busca | Alcance | Resultado |
|---|---|---|
| Tabela da página 32, `wisdom` do CD de 2013 | começo de cada página | igual ao sorteio |
| Palavras do livro, primos, totientes, Fibonacci e texto já aberto | 63 milhões de tentativas; aceita F em claro, pular a repetida e cifra dupla | igual ao sorteio |
| "A letra EA vale zero" | posição das 86 repetidas | não bate com o EA |
| Páginas ao contrário, primeira runa trocada com a última, trechos vermelhos como chave | 80 milhões | igual ao sorteio |
| Espelhos dos cinco pontos (páginas 24, 40 e 73) | texto e primos nos dois sentidos | igual ao sorteio |
| Dobrar o livro: cada página como chave de outra | todas com todas, nos dois sentidos | igual ao sorteio |
| Livros como chave direta | 18 textos, 71 bilhões | igual ao sorteio |
| Livros + segunda camada | 63 obras, 93 bilhões; acha 12 de cada 20 mensagens plantadas | igual ao sorteio |
| Partes dos livros: iniciais e finais de linha, iniciais de palavra, frase e parágrafo, somas | 63 obras, com e sem segunda camada, 108 bilhões; acha 19 de cada 20 plantadas com iniciais de linha e 11 de cada 20 com soma e segunda camada | igual ao sorteio |

<details><summary>As 63 obras</summary>

- **Ligadas ao 3301:** *Mabinogion*, *Livro da Lei*, *Agrippa*, ensaios de Emerson, Blake (três livros), texto já aberto do Liber Primus.
- **Kabalah e judaísmo:** *Sefer Yetzirah* (trad. Westcott), *The Kabbalah* (Ginsburg), *The Cabala* (Pick), *Hebraic Literature*, *Livro de Enoque*.
- **Ocultismo e alquimia:** Crowley (*Liber Lapidis Lazuli*), Éliphas Lévi (*História da Magia*), Waite (tarô), Pike (*Moral e Dogma*), John Dee (prefácio e diário), Blavatsky (três), rosa-cruzes (dois), *A Crucificação Gnóstica*, *O Caibalion*, *O Espelho da Alquimia*, *Nova Luz da Alquimia*, *Simbolismo Oculto da Alquimia*.
- **Filosofia e religião:** Platão (*República*, *Timeu*), Marco Aurélio, Epicteto, Plotino (vol. 1), Pitágoras (dois), Spinoza, Nietzsche (dois), Thoreau (dois), *Tao Te Ching*, *Dhammapada*, *Bhagavad Gita*, *Upanixades*, *Livro dos Mortos*, Bíblia King James.
- **Mitologia e poesia:** *Edda* poética e em prosa, *Beowulf*, *Poema Rúnico*, *Ilíada*, *Odisseia*, *Metamorfoses* (I a VII), Bulfinch, *Gilgamesh*, *Kalevala*, *A Morte de Arthur* (vol. 1), *Paraíso Perdido*, *Divina Comédia*, *Alice*.

Todas em inglês (o *Poema Rúnico* também em inglês antigo). Outra edição ou tradução pode dar chave diferente, e nas edições digitais a quebra de linha em prosa não é a do livro impresso.

</details>

## E se houver runas falsas?
Nesta busca, cada runa podia ser verdadeira, falsa ou ter pulado um valor da chave. As mensagens plantadas tinham 10% de runas falsas, e a busca as separa sozinha (`_` marca a runa descartada):

```
IN ALMOST ALL LATITUDES MEN DIG INTO TH_E EAR_TH FOR AN ECU_AC_LE TEMPERATURE
```

| Busca | Acha das mensagens plantadas | Páginas reais |
|---|---|---|
| Palavras e sequências numéricas, com e sem segunda camada, chave recomeçando a cada página | 9 de 20 | nada |
| 63 obras + segunda camada, recomeçando a cada página | 36 de 100 | nada |
| Iniciais de linha sem segunda camada, a partir de qualquer ponto | 18 de 20 | nada |
| As mesmas chaves + segunda camada, recomeçando a cada seção | 73 de 100 | nada |

- **Alcance:** 4,4 trilhões de tentativas, com as mesmas obras, partes de livros e camadas das buscas acima.
- **Nota:** uma mensagem plantada aberta fica perto de +0,9. A melhor página real deu -0,16, igual ao melhor sorteio.
- **O que isso vale:** se todas as páginas ou seções usassem um desses métodos, seria muito improvável não abrir nenhuma. Se só uma usasse, poderia ter escapado.
- **Não cobre:** proporção de runas falsas bem maior que 10%, camadas que não recomeçam na página nem na seção, ou livros fora da lista.

## E se a chave estiver nos arquivos do 3301?
Tentamos como chave os bytes de tudo o que o grupo publicou: o CD de 2013, as músicas, as imagens, os sites e o `wisdom`. São 260 MB, **em todas as posições**, e a busca aceita pulos e runas falsas.

| Chave | Alcance | Acha das plantadas | Páginas reais |
|---|---|---|---|
| Bytes dos arquivos, lidos de 9 jeitos, de frente e de trás para frente | 2,8 trilhões de tentativas | 41 de 54 com pulos, 18 de 53 com falsas | a melhor deu +0,06; um sorteio deu +0,30 |
| O sistema de dentro do CD, já descompactado (17 MB) | 183 bilhões | 40 de 54 com pulos, 25 de 54 com falsas | a melhor deu −0,09 |
| Letras, dígitos, números e assinaturas PGP das mensagens | 568 chaves, 78 bilhões | 16 de 20 | nada legível |

As 9 leituras: resto da divisão por 29 (com e sem descarte), metades do byte, só os bytes abaixo de 29, pedaços de 5 bits, de 16 bits e escala.

**Limite:** alfabeto na ordem normal e texto em inglês. No sistema do CD, deixamos de fora os trechos repetitivos, como blocos de zeros.

## Arquivos, imagens e áudio
| Teste | Alcance | Resultado |
|---|---|---|
| `wisdom` combinado (XOR) com outros arquivos | 213 artefatos | nada reconhecível |
| `wisdom` combinado com cada posição dos mesmos 260 MB | XOR, soma e subtração, nos dois sentidos | maior texto seguido: 19 sinais, acaso; o texto plantado apareceu |
| `wisdom` como arquivo cifrado com senha | 21 mil senhas, 7 cifras da época (3DES, Blowfish, CAST5, RC4, AES, DES), 1,6 milhão de tentativas | nada reconhecível |
| Sistema do CD comparado com o Tiny Core 4.7.2 oficial | todos os arquivos | [2 alterados e 6 novos](08-iso-2013.md#o-que-a-auditoria-encontrou), nada escondido |
| Começo do `560.13` sem a tabela de runas | 64.167 bytes | [a cigarra](08-iso-2013.md#a-cigarra-dentro-do-56013) e um enchimento sem falhas |
| OutGuess com 16 senhas prováveis | 11 imagens | só ruído |
| MP3Stego 1.1.19 com 28 senhas | 4 gravações | só alarmes falsos, na taxa de senhas inventadas |
| Estrutura dos MP3, frequências extremas, diferença entre canais | 4 gravações | nenhuma mensagem |
| Cópias dos desenhos do Liber Primus | corpos, trepadeiras e molduras | carimbos iguais, sem diferença escondida |

As quatro gravações foram codificadas com LAME, e o MP3Stego só esconde dados em MP3 que ele mesmo codifica.

## Quem já andou por aqui
Boa parte das medidas acima já tinha sido publicada. Vale ler antes de começar:

- [Registro de ataques no Pastebin](https://pastebin.com/ndrbx8aF) (novembro de 2026, autoria declarada: uma IA): 24,6 bilhões de chaves e 4.015 livros, sem sucesso. Mostra que nenhuma chave independente da mensagem explica a falta de repetidas. Não refizemos as contas dele.
- O eco de cinco em cinco e as frases que somam primos aparecem no mesmo registro, que credita o eco também a `murphyaidanbusiness-ux/liberprimus`.
- [Medidas do Liber Primus](https://artwaste.land/strata/liber-primus-measured/), com a contagem de repetidas.
- [Primeira runa da linha](https://github.com/FlareZ123/liber-primus/issues/2279) e a regra de [pular a chave na repetida](https://github.com/dbourdeau/cyphersolver/issues/3028).
- [Arquivo de pesquisa do LP2](https://github.com/y22t19053/cicada3301), com centenas de ataques registrados. Conclui, como nós, que a causa das repetidas não dá para identificar só pelas runas.
- [LiberPrayground](https://relikd.github.io/LiberPrayground/results), com análises por página.

## Para onde ir agora (opinião)
Chutar mais livros rende pouco. Mesmo aceitando runas falsas, nada abriu. Vale mais entender **a regra que evita repetidas** ou encontrar uma cópia antiga da página que a [página 73](05-liber-primus.md#a-pendência-mais-concreta) cita.

---
[← Pistas em aberto](09-pistas-em-aberto.md)
