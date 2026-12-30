# Solução

```bash
ferramentas/extrair_outguess.sh artefatos/2014/stage01/zN4h51m.jpg
ferramentas/verificar_assinatura.sh saida/zN4h51m.jpg.txt
python3 ferramentas/codigo_de_livro_paragrafo.py artefatos/2014/self-reliance.txt saida/zN4h51m.jpg.txt
```

O texto é *Self-Reliance*, de Emerson. O resultado é:

```
auqgnxjtvdbll3pv.onion
```

O endereço está morto; não o visite.

---
[← Voltar ao desafio](README.md) · [Próximo desafio →](../02-rsa/README.md)
