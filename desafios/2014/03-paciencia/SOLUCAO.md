# Solução

```bash
python3 ferramentas/separar_imagens.py artefatos/2014/stage03/cu343l33nqaekrnw.onion/index.html.2 saida/paciencia
for number in 1 2 3; do ferramentas/extrair_outguess.sh "saida/paciencia-$number.jpg"; done
python3 ferramentas/xor_de_mensagens.py saida/paciencia-{1,2,3}.jpg.txt saida/paciencia.txt
ferramentas/verificar_assinatura.sh saida/paciencia.txt
python3 ferramentas/reordenar_colunas.py \
  'IDGTK UMLOO ARWOE RTHIS UTETL HUTIA TSLLO UIMNI TELNJ 7TFYV OIUAU SNOCO 5JI4M EODZZ' \
  3,9,10,2,13,14,12,5,6,8,4,1,7,11
```

As três imagens são páginas do Liber Primus. O XOR das três mensagens produz um texto **assinado pelo 3301**, e a transposição revela:

```
GOOD WORK. ULTIMATE TRUTH IS THE ULTIMATE ILLUSION. JOIN US AT FV7LYUCMEOZZD5J4.ONIO
```

O "N" final de `.onion` não coube. O endereço está morto; não o visite.

---
[← Voltar ao desafio](README.md) · [Próximo desafio →](../04-quadrado-magico/README.md)
