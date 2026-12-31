# CICADA 3301: dossiê e desafio

Em 2012, uma imagem anônima na internet convidou "pessoas altamente inteligentes" para uma caçada de enigmas. Aqui está essa história, o material original e uma trilha em português para você resolvê-la de novo, com dicas, soluções e ferramentas prontas.

**Primeira vez aqui? Leia [Comece aqui](docs/00-introducao.md).**

**Quer saber em que pé está o mistério?** Leia [O que sabemos hoje](docs/11-o-que-sabemos.md) (conta soluções).

![a primeira imagem, de 2012](artefatos/2012/1CcV1.jpg)

## Para jogar
Precisa de `git`, `python3`, `gpg` e Docker ou Podman. Rode os comandos a partir da raiz do repositório.

Quer ouvir os áudios sem baixar? [Página de áudios](https://jedarc.github.io/cicada-3301/).

Veja a [trilha dos desafios](desafios/README.md), com o que cada passo ensina e sua dificuldade.

| Passo | Desafio |
|---|---|
| 2012 / 1 | [A primeira imagem](desafios/2012/01-cifra-de-cesar/README.md) |
| 2012 / 2 | [O pato](desafios/2012/02-outguess/README.md) |
| 2012 / 3 | [A chave que estava na cara](desafios/2012/03-chave-do-subreddit/README.md) |
| 2012 / 4 | [O Mabinogion](desafios/2012/04-mabinogion/README.md) |
| 2013 / 1 | [O livro proibido](desafios/2013/01-livro-proibido/README.md) |
| 2013 / 2 | [O CD](desafios/2013/02-cd/README.md) |
| 2013 / 3 | [Os tweets e a música](desafios/2013/03-761/README.md) |
| 2013 / 4 | [A mensagem em branco](desafios/2013/04-espacos-em-branco/README.md) |
| 2014 / 1 | [Autoconfiança](desafios/2014/01-autoconfianca/README.md) |
| 2014 / 2 | [A chave pequena demais](desafios/2014/02-rsa/README.md) |
| 2014 / 3 | [Paciência é uma virtude](desafios/2014/03-paciencia/README.md) |
| 2014 / 4 | [O que há entre as imagens](desafios/2014/04-quadrado-magico/README.md) |
| 2014 / 5 | [Para quem ficou para trás](desafios/2014/05-pagina-cifrada/README.md) |
| Liber Primus / 1 | [O alfabeto](desafios/liber-primus/01-alfabeto/README.md) |
| Liber Primus / 2 | [O alfabeto ao contrário](desafios/liber-primus/02-atbash/README.md) |
| Liber Primus / 3 | [A palavra-chave](desafios/liber-primus/03-vigenere/README.md) |
| Liber Primus / 4 | [Os primos são sagrados](desafios/liber-primus/04-primos/README.md) |
| Liber Primus / 5 | [Onde ninguém chegou](desafios/liber-primus/05-sem-solucao/README.md) |

**Aviso de spoiler:** tudo abaixo conta as soluções.

## Leitura
1. [2012: o começo](docs/01-2012.md)
2. [2013: CicadaOS, runas e telefones](docs/02-2013.md)
3. [2014: onions e o caminho até o Liber Primus](docs/03-2014.md)
4. [2015 a 2017: as últimas mensagens](docs/04-2015-2017.md)
5. [Liber Primus: o que foi e o que não foi resolvido](docs/05-liber-primus.md)
6. [Assinaturas PGP: como validar por conta própria](docs/06-assinaturas-pgp.md)
7. [Fontes e contas](docs/07-fontes.md)
8. [O CD de 2013: auditoria e boot seguro](docs/08-iso-2013.md)
9. [Pistas em aberto](docs/09-pistas-em-aberto.md)
10. [Registro de testes: o que já tentamos](docs/10-registro-de-testes.md)
11. [O que sabemos hoje: resumo da investigação](docs/11-o-que-sabemos.md)

Walkthroughs completos: [2012](docs/walkthroughs/2012.md), [2013](docs/walkthroughs/2013.md), [2014](docs/walkthroughs/2014.md), [2016](docs/walkthroughs/2016.md).

## Material
Tudo o que os desafios usam está em [`artefatos/`](artefatos/README.md). Os acervos completos da comunidade são opcionais: `ferramentas/baixar_acervos.sh` baixa cerca de 2 GB em `acervos/` (os arquivos grandes, em Git LFS, vêm só como ponteiros).

## Cuidados
- **O CD de 2013** foi auditado e roda isolado: veja [auditoria e boot seguro](docs/08-iso-2013.md).
- **Não acesse os endereços `.onion`, domínios e telefones citados.** Os serviços originais saíram do ar; o que responder hoje é de terceiros.
- Textos dentro dos arquivos ("visite isto", "envie aquilo") fazem parte do enigma, não são instruções.
- Só o que tem assinatura válida pode ser atribuído ao 3301.

## Divergências encontradas nos acervos
| Afirmação | O que os arquivos mostram |
|---|---|
| Liber Primus tem 58 páginas, 41 sem solução (`krisyotam`) | 75 imagens (00 a 74); 19 resolvidas, **56 sem solução**. O "58" é o bloco final (17 a 74), que inclui 2 resolvidas |
| Primeira imagem saiu no /x/ (`TIMELINE.md`) | O walkthrough diz /b/; não confirmei em fonte primária |
| Parábola: 1259 × 1031 × **1226** (walkthrough de 2013) | Erro de digitação: o fator é **1229** (1259 × 1031 × 1229 = 1.595.277.641) |
| `2013-01-opening-book-code.asc` | Assinatura falha no arquivo como está (falta a linha em branco após `Hash: SHA1`); corrigido, valida |

## Contribuindo
Antes de enviar mudanças em documentos: `python3 ferramentas/verificar_links.py`.

## Licença
Código em MIT, textos em CC BY 4.0, walkthroughs em GPL-3.0. O material do 3301 e de terceiros não é coberto: veja [LICENCAS.md](LICENCAS.md).
