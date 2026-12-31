# Liber Primus / 5: onde ninguém chegou

[Desafios](../../README.md) · passo 5 de 5 · Em aberto

![uma página sem solução](../../../artefatos/liber-primus/paginas/17.jpg)

## Onde estamos
As páginas [17 a 72](../../../artefatos/liber-primus/paginas/) continuam **sem solução desde 2014**. Na transcrição, são os trechos `7` a `15`. Daqui em diante não há resposta para conferir.

Antes, se quiser, leia [como as outras foram abertas e por que estas resistem](../../../docs/05-liber-primus.md#como-as-páginas-resolvidas-foram-abertas) (tem spoilers).

## Sua missão
Entender por que essas páginas resistem e testar uma ideia sua sem repetir o que já falhou.

## Primeiro, meça

```bash
python3 ferramentas/estatisticas_runas.py
```

Compare os trechos resolvidos (0 a 6, 16 e 17) com os outros:

- **Coincidência:** nas páginas abertas ou com cifra simples fica entre 1,5 e 1,9, como em um texto. Nas sem solução fica em 1,00, como em um sorteio. O trecho 10 é curto demais para contar.
- **Com Vigenère** (trechos 1 e 5) cai para perto de 1,15: a chave curta disfarça, mas não apaga a língua.
- **Runas repetidas em sequência:** um sorteio daria 3,4%. Nas sem solução ficam perto de 0,5% a 1%.

O primeiro número indica que Atbash, deslocamento e substituição simples estão descartados, e que uma chave curta é improvável. O segundo indica que o texto **não é aleatório**: algo no método evita repetições.

## Depois, teste

```bash
python3 ferramentas/runas.py --trecho 7                 # transliteração crua
python3 ferramentas/runas.py --trecho 7 --primos        # o método da página 73
python3 ferramentas/runas.py --trecho 7 --palpite "A WARNING"
```

Antes de investir numa ideia, veja [o que já está descartado](../../../docs/11-o-que-sabemos.md#o-que-já-está-descartado): primos, livros e o próprio texto como chave já foram testados. O que continua em aberto:

- descobrir a regra que evita runas repetidas;
- *crib*: supor que uma palavra das páginas resolvidas (`THE PRIMES`, `AN INSTRUCTIAN`, `SOME WISDOM`) está em certa posição e ver que chave ela exigiria.

As funções de [`runas.py`](../../../ferramentas/runas.py) podem ser importadas em um script seu.

## Antes de comemorar
Uma chave tirada do próprio trecho sempre "decifra" o começo dele. Uma solução só vale se o inglês **continuar fazendo sentido muito além** do que você usou para montá-la.

Depois, passe pela [conferência em três passos](../../../docs/11-o-que-sabemos.md#achou-uma-solução-confira).

A comunidade já tentou bastante força bruta. Anote cada hipótese, o trecho e o resultado.

---
[← Passo anterior](../04-primos/README.md) · [O que se sabe sobre o Liber Primus](../../../docs/05-liber-primus.md) · [Todos os desafios](../../README.md)
