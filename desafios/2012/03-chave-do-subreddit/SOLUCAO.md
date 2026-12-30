<!-- navegação -->
[Início](../../../README.md) · [Comece aqui](../../../docs/00-introducao.md) · [Desafios](../../README.md) · [2012](../../../docs/01-2012.md) · [2013](../../../docs/02-2013.md) · [2014](../../../docs/03-2014.md) · [2015–2017](../../../docs/04-2015-2017.md) · [Liber Primus](../../../docs/05-liber-primus.md) · [Fontes](../../../docs/07-fontes.md)

---

# Solução

```bash
for image in KXLOP 8D7hN; do
  ferramentas/extrair_outguess.sh "artefatos/2012/$image.jpg"
  ferramentas/verificar_assinatura.sh "saida/$image.jpg.txt"
done
python3 -c "print(','.join(str(int(digit, 20)) for digit in 'a2e7j6ic78h0j7eiejd0120'))"
```

- "Welcome" anuncia a chave `7A35090F`.
- "Problems?" diz que a chave esteve sempre diante dos olhos.
- O cabeçalho traz, em numerais maias, `10 2 14 7 19 6 18 12 7 8 17 0 19`: os 13 primeiros dígitos do nome da página em base 20.

Chave completa (23 números):

`10,2,14,7,19,6,18,12,7,8,17,0,19,7,14,18,14,19,13,0,1,2,0`

O walkthrough da comunidade chama o nome de "hexadecimal". Não é: `i` e `j` não existem em base 16.

---
[← Voltar ao desafio](README.md) · [Próximo desafio →](../04-mabinogion/README.md)
