<!-- navegação -->
[Início](../../../README.md) · [Comece aqui](../../../docs/00-introducao.md) · [Desafios](../../README.md) · [2012](../../../docs/01-2012.md) · [2013](../../../docs/02-2013.md) · [2014](../../../docs/03-2014.md) · [2015–2017](../../../docs/04-2015-2017.md) · [Liber Primus](../../../docs/05-liber-primus.md) · [Fontes](../../../docs/07-fontes.md)

---

# Solução

```bash
tail -c 90 artefatos/2012/1CcV1.jpg
python3 ferramentas/cifra_de_cesar.py 'lxxt>33m2mqkyv2gsq3q=w]O2ntk' -4
```

O final do arquivo é `TIBERIVS CLAVDIVS CAESAR says "lxxt>33..."`. Voltando 4 letras: `hxxp>33i2imgur2com3m=s]K2jpg`.

A ferramenta só mexe em letras. Os símbolos também foram deslocados 4 posições na tabela ASCII (`>` vira `:`, `3` vira `/`, `2` vira `.`), o que dá:

`http://i.imgur.com/m9sYK.jpg`

Deslocando todos os caracteres de uma vez:

```bash
python3 -c "print(''.join(chr(ord(character) - 4) for character in 'lxxt>33m2mqkyv2gsq3q=w]O2ntk'))"
```

O endereço está morto; a imagem é `artefatos/2012/m9sYK.jpg`.

---
[← Voltar ao desafio](README.md) · [Próximo desafio →](../02-outguess/README.md)
