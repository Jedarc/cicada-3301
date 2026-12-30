# Solução

```bash
dd if=artefatos/liber-primus/paginas/05.jpg bs=1 skip=$((0x521e4)) count=357 status=none | rev | xxd -r -p
```

```
272     138     341     131     151
366     199     130     320     18
226     245     91      245     226
18      320     130     199     366
151     131     341     138     272
```

Cada linha e cada coluna soma **1033**.

---
[← Voltar ao desafio](README.md) · [Próximo desafio →](../05-pagina-cifrada/README.md)
