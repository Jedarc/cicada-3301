[Início](../README.md) · [Desafios](../desafios/README.md)

# O que sabemos hoje

O *Liber Primus* é um livro escrito em runas, deixado pelo 3301 em 2014. Parte dele nunca foi lida. Esta página resume a situação em dezembro de 2026. **Ela conta soluções.**

![uma página que ninguém leu](../artefatos/liber-primus/paginas/17.jpg)

## Em um minuto
- São 75 páginas: **19 lidas, 56 sem solução**.
- Nós também tentamos, e não abrimos nenhuma.
- As páginas fechadas parecem sorteio, mas têm **duas marcas estranhas** que ninguém explicou.

## O que já foi lido
O alfabeto não é segredo: o próprio 3301 entregou a tabela que liga runas, letras e números primos. As páginas lidas usam cifras simples, ou nenhuma. [Veja como cada uma foi aberta](05-liber-primus.md#como-as-páginas-resolvidas-foram-abertas).

## O que já está descartado
Nas páginas fechadas, pelo menos **sozinhas**, estas ideias não servem:

| Ideia | Como sabemos |
|---|---|
| Trocar cada letra sempre pela mesma | as letras comuns do inglês continuariam comuns, e não continuam |
| Palavra-chave que se repete | a repetição deixaria um ritmo, e não há (testado até 3.000 runas) |
| Um livro como chave | texto tem letras preferidas, e elas vazariam |
| Primos, Fibonacci, π e outras sequências famosas | testamos 33, com qualquer alfabeto e idioma |
| As somas do próprio livro | testamos as formas mais simples |
| Os arquivos do próprio 3301 como chave | testamos os bytes de 260 MB, em todas as posições |

**O ponto fraco:** se a chave pula valores ou há runas falsas no meio, algumas dessas provas perdem força. Refizemos parte das buscas aceitando isso, e também não abriu.

## As duas marcas sem explicação
**1. Quase não há runas repetidas.** Uma runa deveria aparecer duas vezes seguidas umas 446 vezes. Aparece 86. Alguma regra evita a repetição, e três explicações diferentes [combinam com os números](10-registro-de-testes.md#por-que-quase-não-há-runas-repetidas).

**2. As frases curtas somam primos demais.** Troque cada runa pelo seu número primo e some a frase. Entre as 58 frases curtas ainda cifradas, 18 dão um número primo; o acaso daria 9. [Pode ser coincidência](10-registro-de-testes.md#o-excesso-nas-páginas-não-resolvidas).

A primeira é certa. A segunda é só um indício.

## Achou uma solução? Confira
1. **O texto se lê sem esforço?** Palavras soltas aparecem até em sorteio. Desconfie se precisar "ajeitar" letras.
2. **O mesmo método abre o trecho inteiro?** Uma regra diferente para cada palavra abre qualquer coisa.
3. **As frases curtas somam primos?** Nas páginas lidas, cerca de 2 em cada 3 somam. Por acaso, seria 1 em cada 6.
4. **Os apóstrofos fazem sentido?** Há [quatro nas páginas fechadas](10-registro-de-testes.md#sinais-que-faltam-na-transcrição). Em inglês, depois deles vem S, T, D ou M, como em *IT'S* e *DON'T*.

Para o terceiro teste, salve o texto em inglês, uma frase por linha, dentro da pasta do repositório:

```bash
python3 ferramentas/somar_frases.py minha-solucao.txt
```

Falhar só no terceiro não elimina a solução: dois contos do livro, os koans, também fogem à regra.

## O que falta
- **A regra que evita repetidas.** É o melhor caminho: ela diz como a cifra funciona.
- **A página da deep web.** O livro dá o [hash de uma página](05-liber-primus.md#a-pendência-mais-concreta) que ninguém encontrou. Só ajuda se alguém guardou uma cópia exata.
- **Uma ideia nova.** Se a chave foi sorteada e nunca publicada, não há como abrir. Ninguém sabe se é esse o caso.

Antes de testar algo, procure no [registro de testes](10-registro-de-testes.md): pode já ter sido feito. Para começar, vá ao [desafio em aberto](../desafios/liber-primus/05-sem-solucao/README.md).

---
[← Liber Primus](05-liber-primus.md) · [Registro de testes →](10-registro-de-testes.md)
