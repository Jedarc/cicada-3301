<!-- navegação -->
[Início](../README.md) · [Comece aqui](00-introducao.md) · [Desafios](../desafios/README.md) · [2012](01-2012.md) · [2013](02-2013.md) · [2014](03-2014.md) · [2015–2017](04-2015-2017.md) · [Liber Primus](05-liber-primus.md) · [Fontes](07-fontes.md)

---

# Assinaturas PGP

## Chave
[`cicada-3301-public-key.asc`](../artefatos/pgp/key/cicada-3301-public-key.asc)

```
rsa4096, criada em 2012-01-05
6D85 4CD7 9333 22A6 01C3  286D 181F 01E5 7A35 090F
Cicada 3301 (845145127)
```

O fingerprint coincide com o retornado por `keyserver.ubuntu.com` e com o citado nos walkthroughs.

## Verificação em lote
Blocos `PGP SIGNED MESSAGE` de arquivos de texto (até 3 MB, extensões `.asc .txt .out .outguess .decoded .dec .decrypted`), deduplicados por conteúdo:

| Resultado | Qtd | Observação |
|---|---|---|
| Válida | 34 | De 2012-01-05 a 2017-04-04 |
| Inválida (`BADSIG`) | 2 | Ambas em transcrições. Uma é o código de livro de 2013 sem a linha em branco (o original valida). A outra, em `people who didnt share their info.txt`, não se recuperou com correções de espaço: trate como não autenticada |
| Outra chave / sem chave | 3 | Inclui uma [falsificação assumida de 2012](../artefatos/2012/falsificacao-troll.txt) e o e-mail "vazado" de 2013 |

A assinatura cobre só o conteúdo entre os marcadores. Texto ao redor, no mesmo arquivo, não está autenticado.

## Refazer sem tocar no seu chaveiro
```bash
export GNUPGHOME="$(mktemp -d)"
gpg --import artefatos/pgp/key/cicada-3301-public-key.asc
for message in artefatos/pgp/messages/*.asc; do
  echo "== $message"; gpg --verify "$message" 2>&1 | grep -E 'Good|BAD|made'
done
unset GNUPGHOME
```

Os rótulos de alguns arquivos em `artefatos/pgp/messages/` repetem a mesma mensagem com nomes diferentes (por exemplo, `onion-welcome`, `final-message` e `liber-primus-release` de 2014).

---
[← Liber Primus](05-liber-primus.md) · [Fontes →](07-fontes.md)
