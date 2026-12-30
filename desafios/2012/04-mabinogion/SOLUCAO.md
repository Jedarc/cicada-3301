# Solução

```bash
ferramentas/extrair_outguess.sh acervos/cicada-solvers/assets/2012/1CcV1.jpg
python3 ferramentas/decifrar_por_chave.py acervos/rtkd-iddqd/2012/02/mabinogion_transcript \
  10,2,14,7,19,6,18,12,7,8,17,0,19,7,14,18,14,19,13,0,1,2,0 > saida/mabinogion.txt
python3 ferramentas/codigo_de_livro.py saida/mabinogion.txt saida/1CcV1.jpg.txt
```

O texto começa com "King Arthur was at Caerlleon upon Usk". O código devolve:

> Call us at us tele phone numBer two one four three nine oh nine six oh eight

Telefone: **(214) 390-9608**. A linha foi desativada em 2012; não ligue, hoje pode ser de outra pessoa.

A gravação que atendia está em `acervos/rtkd-iddqd/2012/03/answering_machine_2143909608.mp3`. Ela é o começo do próximo passo.
