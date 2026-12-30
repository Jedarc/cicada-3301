[Início](../README.md) · [Desafios](../desafios/README.md)

# Assinaturas PGP

Pense num lacre. O 3301 "lacrava" cada mensagem com uma chave que só ele tinha. Se o lacre confere, a mensagem é dele e ninguém mudou nada.

## Validar por conta própria

Um comando, na raiz do repositório:

```bash
ferramentas/verificar_assinatura.sh artefatos/pgp/messages/2017-04-final-warning.asc
```

| Apareceu | Quer dizer |
|---|---|
| `VÁLIDA` | É do 3301 e não foi alterada. Vale só o texto mostrado abaixo da linha |
| `NÃO VERIFICADA` | Foi alterada, é de outra pessoa ou não está assinada |

Para conferir outra mensagem, troque o caminho do arquivo. Só é preciso ter o `gpg` (`sudo apt install gnupg`).

### A chave do 3301
Cada chave tem uma "impressão digital" (*fingerprint*). Esta é a do 3301:

```
6D85 4CD7 9333 22A6 01C3  286D 181F 01E5 7A35 090F
```

O nome "Cicada 3301" qualquer pessoa pode usar; a impressão digital, não. Para não confiar só neste repositório, compare com [o servidor de chaves do Ubuntu](https://keyserver.ubuntu.com/pks/lookup?search=0x6D854CD7933322A601C3286D181F01E57A35090F&fingerprint=on&op=index) e com as [fontes](07-fontes.md).

<details>
<summary><b>Quero fazer na mão, sem o script</b></summary>

```bash
export GNUPGHOME="$(mktemp -d)"   # chaveiro temporário, separado do seu
gpg --import artefatos/pgp/key/cicada-3301-public-key.asc
gpg --fingerprint                 # tem que ser igual à impressão acima
LC_ALL=C gpg --verify artefatos/pgp/messages/2017-04-final-warning.asc
```

- `Good signature`: a mensagem confere. O `WARNING` sobre chave não certificada é normal.
- `BAD signature`: o texto foi alterado.
- `No public key`: foi assinada por outra chave.

Para ver só o trecho assinado, sem o que possa ter sido colado em volta:

```bash
gpg --output - --decrypt artefatos/pgp/messages/2017-04-final-warning.asc
```

Ao terminar, apague o chaveiro temporário:

```bash
gpgconf --kill all
rm -rf "$GNUPGHOME"
unset GNUPGHOME
```
</details>

<details>
<summary><b>Quero ver uma assinatura falhar</b></summary>

Troque um número numa cópia e confira de novo:

```bash
mkdir -p saida
sed 's/3301/3302/' artefatos/pgp/messages/2017-04-final-warning.asc > saida/adulterada.asc
ferramentas/verificar_assinatura.sh saida/adulterada.asc
```

Há também um caso real: [`2013-01-opening-book-code.asc`](../artefatos/pgp/messages/2013-01-opening-book-code.asc) falha porque a cópia perdeu uma linha em branco. A mesma mensagem, extraída direto da imagem no [desafio do livro proibido](../desafios/2013/01-livro-proibido/README.md), é válida.
</details>

## O que já foi verificado aqui

| Resultado | Qtd | Observação |
|---|---|---|
| Válida | 34 | De 2012-01-05 a 2017-04-04 |
| Inválida | 2 | Cópias em transcrições: o código de livro de 2013 sem a linha em branco (o original valida) e uma em `people who didnt share their info.txt`, que não se recuperou |
| Outra chave / sem chave | 3 | Inclui uma [falsificação assumida de 2012](../artefatos/2012/falsificacao-troll.txt) e o e-mail "vazado" de 2013 |

Alguns arquivos em [`artefatos/pgp/messages/`](../artefatos/pgp/messages) repetem a mesma mensagem com nomes diferentes.

---
[← Liber Primus](05-liber-primus.md) · [Fontes →](07-fontes.md)
