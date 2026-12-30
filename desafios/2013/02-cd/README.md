# 2013 / 2: o CD

[Desafios](../../README.md) · passo 2 de 4 · Fácil

## Onde estamos
O endereço do passo 1 levava a um arquivo de cerca de 130 MB: a imagem de um CD com um Linux que dá boot sozinho.

## Sua missão
Ligar o computador com esse CD e prestar atenção. **A resposta é o nome de uma conta em uma rede social**, e há um segundo arquivo no CD que será a sua chave no passo 3.

## O que você tem
- [`artefatos/2013/`](../../../artefatos/2013), com a ISO em duas partes e a música que estava na pasta `AUDIO` do CD, [`761.MP3`](../../../artefatos/2013/761.MP3). [Ouvir no navegador](https://jedarc.github.io/cicada-3301/#instar).

## Para entender
Uma **ISO** é a cópia exata de um CD em um arquivo. Para rodá-la sem mexer no seu computador, usamos uma **máquina virtual**: um computador simulado. Aqui ela roda dentro de um container sem rede e sem disco. A [auditoria do CD](../../../docs/08-iso-2013.md) explica o que ele faz, mas **conta a resposta**.

Um MP3 também carrega texto, nos campos de identificação (título, artista, comentários).

## Ferramentas
```bash
ferramentas/dar_boot_iso.sh                     # liga a máquina virtual com o CD
ffprobe -v error -show_format artefatos/2013/761.MP3   # lê as identificações do MP3
```
Se a tela inicial disser "Graphics mode", aperte Enter. Para sair antes do fim: `Alt+2`, digite `quit`.

## Dicas
<details><summary>Dica 1</summary>

Os números que passam na tela têm algo em comum, e o último é familiar.
</details>

<details><summary>Dica 2</summary>

Depois dos números vem uma mensagem. Ela fica poucos segundos: esteja pronto para anotar ou fotografar.
</details>

## Acertou?
A conta começa com `@` e é feita só de algarismos. A mensagem avisa que **a chave está por toda a sua volta**; guarde essa frase.

[Ver solução](SOLUCAO.md) · [Passo anterior](../01-livro-proibido/README.md) · [Próximo passo](../03-761/README.md)
