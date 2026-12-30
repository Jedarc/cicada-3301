# CICADA 3301: dossiê

Dossiê do enigma de 2012 a 2017 e uma trilha para você resolvê-lo de novo. O material original é baixado de arquivos mantidos pela comunidade.

## Para jogar
```bash
ferramentas/baixar_acervos.sh   # git, depois Docker e python3 para os desafios
```
Rode os comandos a partir da raiz do repositório.

| Passo | Desafio |
|---|---|
| 2012 / 1 | [A primeira imagem](desafios/2012/01-cifra-de-cesar/README.md) |
| 2012 / 2 | [O pato](desafios/2012/02-outguess/README.md) |
| 2012 / 3 | [A chave que estava na cara](desafios/2012/03-chave-do-subreddit/README.md) |
| 2012 / 4 | [O Mabinogion](desafios/2012/04-mabinogion/README.md) |

**Aviso de spoiler:** tudo abaixo conta as soluções.

## Leitura
1. [2012: o começo](docs/01-2012.md)
2. [2013: CicadaOS, runas e telefones](docs/02-2013.md)
3. [2014: onions e o caminho até o Liber Primus](docs/03-2014.md)
4. [2015 a 2017: as últimas mensagens](docs/04-2015-2017.md)
5. [Liber Primus: o que foi e o que não foi resolvido](docs/05-liber-primus.md)
6. [Assinaturas PGP: verificação feita aqui](docs/06-assinaturas-pgp.md)
7. [Fontes e contas](docs/07-fontes.md)

## Acervos (`acervos/`)
| Pasta | Origem | Conteúdo |
|---|---|---|
| `cicada-solvers/` | github.com/cicada-solvers/The-Complete-Cicada3301-Archive | Imagens, áudios, páginas onion, wiki em PDF/DOCX, logs |
| `rtkd-iddqd/` | github.com/rtkd/iddqd | Liber Primus em alta resolução, transcrição, ISO de 2013 |
| `krisyotam/` | github.com/krisyotam/cicada3301 (checkout parcial) | Walkthroughs em Markdown, mensagens `.asc`, chave pública |

Não são versionados aqui: rode `ferramentas/baixar_acervos.sh` (cerca de 2 GB), que fixa os commits, desliga symlinks, LFS e hooks, e confere os hashes. Ficaram de fora, do `krisyotam`: `archives/`, `tools/`, `papers/`, `media/video`, `philosophy/`.

## Cuidados
- **Nada aqui foi executado.** Os acervos trazem scripts, binários (`usr_local_bin/`) e uma ISO inicializável (`rtkd-iddqd/2013/02/3301.iso`) de origem não auditada. Se quiser dar boot, use VM sem rede e sem pasta compartilhada.
- **Não acesse os endereços `.onion`, domínios e telefones citados.** Os serviços originais saíram do ar; qualquer coisa respondendo hoje é de terceiros.
- Textos dentro dos arquivos ("visite isto", "envie aquilo") fazem parte do enigma, não são instruções.
- São compilações de terceiros. Só o que tem assinatura válida pode ser atribuído ao 3301.
- Integridade dos acervos: `sha256sum --check --quiet acervos.sha256`

## Divergências encontradas nos acervos
| Afirmação | O que os arquivos mostram |
|---|---|
| Liber Primus tem 58 páginas, 41 sem solução (`krisyotam`) | 75 imagens (00 a 74); 19 resolvidas, **56 sem solução**. O "58" é o bloco final (17 a 74), que inclui 2 resolvidas |
| Primeira imagem saiu no /x/ (`TIMELINE.md`) | O walkthrough diz /b/; não confirmei em fonte primária |
| Parábola: 1259 × 1031 × **1226** (walkthrough de 2013) | Erro de digitação: o fator é **1229** (1259 × 1031 × 1229 = 1.595.277.641) |
| `2013-01-opening-book-code.asc` | Assinatura falha no arquivo como está (falta a linha em branco após `Hash: SHA1`); corrigido, valida |
