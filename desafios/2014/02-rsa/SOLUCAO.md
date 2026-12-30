# Solução

```bash
ferramentas/extrair_outguess.sh artefatos/2014/1033.jpg
ferramentas/verificar_assinatura.sh saida/1033.jpg.txt
python3 ferramentas/decifrar_rsa.py saida/1033.jpg.txt \
  97513779050322159297664671238670850085661086043266591739338007321 \
  77506098606928780021829964781695212837195959082370473820509360759
```

O resultado é:

```
cu343l33nqaekrnw.onion
```

O endereço está morto; não o visite.

---
[← Voltar ao desafio](README.md) · [Próximo desafio →](../03-paciencia/README.md)
