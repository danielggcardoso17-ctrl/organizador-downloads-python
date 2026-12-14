# Organizador de Downloads em Python

Organiza a pasta Downloads agrupando os arquivos por tipo, usando a extensão de cada arquivo.

## Como funciona

O programa percorre a pasta Downloads e move cada arquivo para uma subpasta da sua categoria:

- **Imagens**
- **Documentos**
- **Compactados**
- **Audio** (`.mp3`, `.wav`)
- **Vídeos** (`.mp4`, `.mkv`, `.mov`)
- **Planilhas** (`.xslx`, `.xsl`, `.csv`, `.ods`)

As extensões de cada categoria ficam num dicionário no começo do código, então é fácil adicionar tipos novos.
Após terminar, o programa mostra quantos arquivos foram pra cada categoria e o total.

## Modo teste

Antes de mover qualquer arquivo de verdade, dá pra rodar em modo teste (`TESTE = True`): o programa só mostra para onde cada arquivo iria, sem mover nada. Foi assim que ele foi testado primeiro, numa pasta de teste separada, antes de organizar a pasta Downloads de verdade.

## Arquivos com o mesmo nome

Se já existir um arquivo com o mesmo nome na pasta de destino, o programa não sobrescreve o arquivo antigo. Ele renomeia o novo colocando um número no final, por exemplo `foto (1).png`, `foto (2).png`, e assim por diante.

## Como rodar

```bash
python organizar.py
```

> Confira a variável `TESTE` no começo do arquivo: `True` só simula, `False` move os arquivos de verdade.

## O que eu aprendi

- Usar `pathlib` (`Path.home()`, `iterdir()`) para trabalhar com pastas e arquivos
- Testar primeiro sem mover nada, e só depois rodar de verdade
- Clonar, commitar e dar push com git em outro computador
