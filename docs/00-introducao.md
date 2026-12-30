<!-- navegação -->
[Início](../README.md) · **Comece aqui** · [Desafios](../desafios/README.md) · [2012](01-2012.md) · [2013](02-2013.md) · [2014](03-2014.md) · [2015–2017](04-2015-2017.md) · [Liber Primus](05-liber-primus.md) · [Fontes](07-fontes.md)

---

# Comece aqui

## A história em um minuto
Em janeiro de 2012 apareceu em um fórum da internet uma imagem preta com um texto branco: procuravam "pessoas altamente inteligentes", e havia uma mensagem escondida ali. Assinado: **3301**.

Quem seguiu a pista encontrou outra, e outra: imagens com dados escondidos, livros usados como chave, um número de telefone, um site e cartazes com QR code colados em postes de vários países. Ao fim de um mês, o 3301 avisou que tinha encontrado quem procurava.

Voltou em 2013 e em 2014. Em 2014 publicou o **Liber Primus**, um livro escrito em runas. A maior parte dele **nunca foi decifrada**. Até hoje não se sabe quem era o 3301 nem o que queria.

## Precisa saber programar?
Para os primeiros passos, só o básico de terminal. Os scripts já estão prontos; o desafio é descobrir **o que** fazer com eles.

## Vocabulário
| Termo | O que é |
|---|---|
| Esteganografia | Esconder uma mensagem dentro de outra coisa, como uma imagem, de modo que ninguém note |
| OutGuess | Programa que esconde e extrai texto em imagens JPEG |
| Cifra de César | Trocar cada letra pela que fica algumas posições adiante no alfabeto |
| Código de livro | Lista de posições (linha e caractere) em um texto combinado; sem o livro, não se lê |
| Assinatura PGP | Selo matemático que prova quem escreveu. Separa o 3301 verdadeiro dos imitadores |
| Onion | Site acessível só pela rede Tor, com endereço terminado em `.onion` |
| ISO | Imagem de um CD; dá para iniciar um computador (ou uma máquina virtual) com ela |
| Gematria Primus | Tabela do 3301 que liga 29 runas a letras e a números primos |

## Como jogar
1. Instale `git`, `python3`, `gpg` e Docker (ou Podman). Em Ubuntu: `sudo apt install git python3 gnupg docker.io`
2. Clone o repositório e entre na pasta:
   ```bash
   git clone https://github.com/Jedarc/cicada-3301.git && cd cicada-3301
   ```
3. Abra o [passo 1](../desafios/2012/01-cifra-de-cesar/README.md). Tente sozinho, abra uma dica de cada vez e só então olhe a solução.

Rode sempre os comandos a partir da raiz do repositório.

## Se quiser só ler
Siga [2012](01-2012.md), [2013](02-2013.md), [2014](03-2014.md), [2015 a 2017](04-2015-2017.md) e [Liber Primus](05-liber-primus.md). **Essas páginas contam as soluções.**

## Segurança
- Não visite os endereços `.onion`, os sites nem ligue para os telefones citados. Os originais saíram do ar; o que responder hoje é de outra pessoa.
- Para conhecer o CD de 2013, use o [boot isolado](08-iso-2013.md).

---
[2012 →](01-2012.md)
