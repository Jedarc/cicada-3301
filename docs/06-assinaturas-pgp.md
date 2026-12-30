[Início](../README.md) · [Desafios](../desafios/README.md)

# Assinaturas PGP

O 3301 assinava as mensagens com PGP para que ninguém pudesse se passar por ele. Você não precisa confiar neste repositório: dá para conferir cada uma na sua máquina.

A assinatura responde a duas perguntas: **quem** escreveu (só quem tem a chave privada consegue assinar) e **se o texto mudou** depois (um caractere diferente já invalida). Ela não diz se o conteúdo é verdadeiro nem quem é a pessoa por trás da chave.

## Chave
[`cicada-3301-public-key.asc`](../artefatos/pgp/key/cicada-3301-public-key.asc)

```
rsa4096, criada em 2012-01-05
6D85 4CD7 9333 22A6 01C3  286D 181F 01E5 7A35 090F
Cicada 3301 (845145127)
```

## Validar por conta própria
Rode os comandos a partir da raiz do repositório, no mesmo terminal.

### 1. Instalar o GnuPG
Já vem na maioria das distribuições Linux. Para conferir: `gpg --version`. Se faltar: `sudo apt install gnupg`.

### 2. Criar um chaveiro descartável
Assim a chave do 3301 não se mistura com as suas.

```bash
export GNUPGHOME="$(mktemp -d)"
```

### 3. Importar a chave e conferir o fingerprint
```bash
gpg --import artefatos/pgp/key/cicada-3301-public-key.asc
gpg --fingerprint
```

O fingerprint tem que ser **exatamente** o do quadro acima. Não basta o nome: qualquer pessoa pode criar uma chave chamada "Cicada 3301". Também não confie só na cópia deste repositório: compare com [o servidor de chaves do Ubuntu](https://keyserver.ubuntu.com/pks/lookup?search=0x6D854CD7933322A601C3286D181F01E57A35090F&fingerprint=on&op=index) e com os walkthroughs e posts listados em [Fontes](07-fontes.md).

### 4. Verificar uma mensagem
```bash
LC_ALL=C gpg --verify artefatos/pgp/messages/2017-04-final-warning.asc
```

(`LC_ALL=C` mantém as respostas em inglês, como na tabela abaixo.)

| Resposta | O que significa |
|---|---|
| `Good signature from "Cicada 3301 (845145127)"` | Assinada por essa chave e sem alteração |
| `WARNING: This key is not certified with a trusted signature!` | Esperado: você não assinou a chave como confiável. Por isso o passo 3 importa |
| `BAD signature` | O texto é diferente do que foi assinado |
| `Can't check signature: No public key` | Assinada por outra chave: não é do 3301 |

### 5. Ler só o que foi assinado
Um arquivo pode ter texto antes ou depois do bloco assinado, e esse texto pode ser de qualquer pessoa. Este comando mostra apenas o trecho coberto pela assinatura:

```bash
gpg --output - --decrypt artefatos/pgp/messages/2017-04-final-warning.asc
```

### 6. Ver uma falha acontecer
Troque um número numa cópia e verifique de novo:

```bash
sed 's/3301/3302/' artefatos/pgp/messages/2017-04-final-warning.asc > "$GNUPGHOME/adulterada.asc"
LC_ALL=C gpg --verify "$GNUPGHOME/adulterada.asc"
```

O resultado é `BAD signature`.

Há um caso real no repositório: [`2013-01-opening-book-code.asc`](../artefatos/pgp/messages/2013-01-opening-book-code.asc) falha porque a cópia perdeu a linha em branco depois de `Hash:`. A mesma mensagem, extraída direto da imagem (veja o [desafio do livro proibido](../desafios/2013/01-livro-proibido/README.md)), é válida.

### 7. Verificar todas de uma vez
```bash
for message in artefatos/pgp/messages/*.asc; do
  echo "== $message"
  LC_ALL=C gpg --verify "$message" 2>&1 | grep -E 'Good|BAD|made'
done
```

### 8. Apagar o chaveiro
```bash
gpgconf --kill all
rm -rf "$GNUPGHOME"
unset GNUPGHOME
```

### Atalho
[`ferramentas/verificar_assinatura.sh`](../ferramentas/verificar_assinatura.sh) faz os passos 2 a 5 e 8 de uma vez, e só aceita a chave do 3301:

```bash
ferramentas/verificar_assinatura.sh artefatos/pgp/messages/2017-04-final-warning.asc
```

Mensagens escondidas em imagens precisam ser extraídas antes, com [`ferramentas/extrair_outguess.sh`](../ferramentas/extrair_outguess.sh).

## O que já foi verificado aqui
Blocos `PGP SIGNED MESSAGE` de arquivos de texto (até 3 MB, extensões `.asc .txt .out .outguess .decoded .dec .decrypted`), deduplicados por conteúdo:

| Resultado | Qtd | Observação |
|---|---|---|
| Válida | 34 | De 2012-01-05 a 2017-04-04 |
| Inválida (`BADSIG`) | 2 | Ambas em transcrições. Uma é o código de livro de 2013 sem a linha em branco (o original valida). A outra, em `people who didnt share their info.txt`, não se recuperou com correções de espaço: trate como não autenticada |
| Outra chave / sem chave | 3 | Inclui uma [falsificação assumida de 2012](../artefatos/2012/falsificacao-troll.txt) e o e-mail "vazado" de 2013 |

A assinatura cobre só o conteúdo entre os marcadores. Texto ao redor, no mesmo arquivo, não está autenticado.

Os rótulos de alguns arquivos em [`artefatos/pgp/messages/`](../artefatos/pgp/messages) repetem a mesma mensagem com nomes diferentes (por exemplo, `onion-welcome`, `final-message` e `liber-primus-release` de 2014).

---
[← Liber Primus](05-liber-primus.md) · [Fontes →](07-fontes.md)
