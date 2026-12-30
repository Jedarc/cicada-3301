# Solução

```bash
ferramentas/extrair_outguess.sh artefatos/2013/gqvvmk.jpg
ferramentas/verificar_assinatura.sh saida/gqvvmk.jpg.txt
python3 ferramentas/codigo_de_livro_versiculo.py artefatos/2013/livro-do-codigo.txt saida/gqvvmk.jpg.txt
```

O livro é o *Liber AL vel Legis*, "O Livro da Lei", de Aleister Crowley. O resultado é:

```
https:--www.dropbox.com-s-r7sgeb5dtmzj14s-3301
```

Trocando os hifens do caminho por barras, era um arquivo no Dropbox: a ISO de um CD. O link está morto; não o visite.

---
[← Voltar ao desafio](README.md) · [Próximo desafio →](../02-cd/README.md)
