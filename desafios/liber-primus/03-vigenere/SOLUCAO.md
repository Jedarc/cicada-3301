# Solução

## Achar a chave

```bash
python3 ferramentas/runas.py --trecho 1 --palpite "WELCOME WELCOME PILGRIM"
```

```
DIUINITYDIUINITYDIUIN
```

A chave é `DIVINITY` (a runa de V é a mesma de U).

## Páginas 03 e 04

```bash
python3 ferramentas/runas.py --trecho 1 --chave DIVINITY --f-em-claro 4,5,6,7,10,11,14,18,20,21,25
```

```
WELCOME. WELCOME PILGRIM TO THE GREAT JOURNEY TOWARD THE END OF ALL THNGS. (...) COMMAND YOUR OWN SELF.
```

## Páginas 14 e 15

```bash
python3 ferramentas/runas.py --trecho 5 --chave FIRFUMFERENFE --f-em-claro 2,3
```

```
A COAN. DURNG A LESSON THE MASTER EXPLAINED THE I. (...) AND THE STUDENTS WERE ENLIGHTENED.
```

---
[← Voltar ao desafio](README.md) · [Próximo passo →](../04-primos/README.md)
