[Início](../README.md)

# Os desafios

Aqui você refaz o caminho dos participantes, na mesma ordem e com as mesmas pistas. Cada passo entrega o que o próximo precisa. Comece por 2012.

Várias pistas vêm assinadas: veja [como validar uma assinatura PGP](../docs/06-assinaturas-pgp.md#validar-por-conta-própria).

## 2012
| Passo | Desafio | Você vai aprender | Dificuldade | Precisa de |
|---|---|---|---|---|
| 1 | [A primeira imagem](2012/01-cifra-de-cesar/README.md) | Arquivos escondem texto; cifra de César | Fácil | `python3` |
| 2 | [O pato](2012/02-outguess/README.md) | Esteganografia | Fácil | Docker ou Podman |
| 3 | [A chave que estava na cara](2012/03-chave-do-subreddit/README.md) | Assinatura digital; sistemas de numeração | Difícil | Docker ou Podman, `gpg` |
| 4 | [O Mabinogion](2012/04-mabinogion/README.md) | Cifra com chave numérica; código de livro | Média | `python3` |

## 2013
| Passo | Desafio | Você vai aprender | Dificuldade | Precisa de |
|---|---|---|---|---|
| 1 | [O livro proibido](2013/01-livro-proibido/README.md) | Código de livro por capítulo e versículo | Média | Docker ou Podman, `python3` |
| 2 | [O CD](2013/02-cd/README.md) | Máquina virtual e identificações de um MP3 | Fácil | Docker ou Podman, `ffmpeg` |
| 3 | [Os tweets e a música](2013/03-761/README.md) | Hexdump e XOR | Difícil | `python3` |
| 4 | [A mensagem em branco](2013/04-espacos-em-branco/README.md) | Binário e ASCII | Média | Docker ou Podman, `gpg`, `python3` |

## 2014
| Passo | Desafio | Você vai aprender | Dificuldade | Precisa de |
|---|---|---|---|---|
| 1 | [Autoconfiança](2014/01-autoconfianca/README.md) | Código de livro por parágrafo, sentença e palavra | Média | Docker ou Podman, `gpg`, `python3` |
| 2 | [A chave pequena demais](2014/02-rsa/README.md) | RSA e fatoração | Média | Docker ou Podman, `gpg`, `python3` |
| 3 | [Paciência é uma virtude](2014/03-paciencia/README.md) | Bits invertidos, XOR e transposição | Difícil | Docker ou Podman, `gpg`, `python3` |
| 4 | [O que há entre as imagens](2014/04-quadrado-magico/README.md) | Dados escondidos depois do fim de um arquivo | Média | `xxd` |
| 5 | [Para quem ficou para trás](2014/05-pagina-cifrada/README.md) | Transposição de colunas | Média | Docker ou Podman, `python3` |

## Liber Primus
| Passo | Desafio | Você vai aprender | Dificuldade | Precisa de |
|---|---|---|---|---|
| 1 | [O alfabeto](liber-primus/01-alfabeto/README.md) | Ler as runas | Fácil | `python3` |
| 2 | [O alfabeto ao contrário](liber-primus/02-atbash/README.md) | Atbash e deslocamento | Fácil | `python3` |
| 3 | [A palavra-chave](liber-primus/03-vigenere/README.md) | Vigenère e palpite de texto | Difícil | `python3` |
| 4 | [Os primos são sagrados](liber-primus/04-primos/README.md) | Cifra de fluxo e totiente | Difícil | `python3` |
| 5 | [Onde ninguém chegou](liber-primus/05-sem-solucao/README.md) | Estatística e hipóteses | Em aberto | `python3` |

## Como cada página funciona
- **Onde estamos:** o que aconteceu até ali.
- **Sua missão:** o que descobrir e que cara a resposta tem.
- **Dicas:** fechadas. Abra uma por vez, na ordem.
- **SOLUCAO.md:** o caminho completo, com os comandos.

Antes de começar: [prepare o ambiente](../docs/00-introducao.md#como-jogar). Os comandos rodam sempre a partir da raiz do repositório, e o que você extrair vai para a pasta `saida/`.

A solução de cada passo refaz o que precisar dos anteriores, então dá para parar e voltar depois.

---
[Começar o passo 1 →](2012/01-cifra-de-cesar/README.md)
