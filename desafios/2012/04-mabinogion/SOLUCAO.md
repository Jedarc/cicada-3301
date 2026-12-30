<!-- navegação -->
[Início](../../../README.md) · [Comece aqui](../../../docs/00-introducao.md) · [Desafios](../../README.md) · [2012](../../../docs/01-2012.md) · [2013](../../../docs/02-2013.md) · [2014](../../../docs/03-2014.md) · [2015–2017](../../../docs/04-2015-2017.md) · [Liber Primus](../../../docs/05-liber-primus.md) · [Fontes](../../../docs/07-fontes.md)

---

# Solução

```bash
ferramentas/extrair_outguess.sh artefatos/2012/1CcV1.jpg
python3 ferramentas/decifrar_por_chave.py artefatos/2012/02/mabinogion_transcript \
  10,2,14,7,19,6,18,12,7,8,17,0,19,7,14,18,14,19,13,0,1,2,0 > saida/mabinogion.txt
sed -i '66s/bright\.  And the third six/bright. And the third  six/; 67s/meat\. And/meat.  And/
        72s/Now the/Now  the/; 74s/they brought/they  brought/' saida/mabinogion.txt
python3 ferramentas/codigo_de_livro.py saida/mabinogion.txt saida/1CcV1.jpg.txt
```

O `sed` existe porque a transcrição cifrada tem espaços duplos fora do lugar nas linhas 66, 67, 72 e 74, e o código de livro conta espaços. Sem ele, o final sai como `nine si  oh  ihht`.

O texto começa com "King Arthur was at Caerlleon upon Usk". O código devolve:

> Call us at us tele phone numBer two one four three nine oh nine six oh eight

Telefone: **(214) 390-9608**. A linha foi desativada em 2012; não ligue, hoje pode ser de outra pessoa.

A gravação que atendia está em `artefatos/2012/03/answering_machine_2143909608.mp3`. Ela é o começo do próximo passo.

---
[← Voltar ao desafio](README.md) · [Ver o resto da história →](../../../docs/01-2012.md)
