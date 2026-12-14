from pathlib import Path

TESTE = False

pasta = Path.home() / "Downloads"

tipos = {
     "Imagens": [".jpeg", ".png"],
     "Documentos": [".md", ".pdf", ".txt"],
     "Compactados": [".zip"],
     "Audio": [".mp3", ".wav"],
     "Vídeos": [".mp4", ".mkv", ".mov"],
     "Planilhas": [".xlsx", ".xls", ".csv", ".ods"]
}

resumo = {}

for arquivo in pasta.iterdir():
    if not arquivo.is_file():
        continue
    
    for nome, extensoes in tipos.items():
        if arquivo.suffix.lower() in extensoes:
            if TESTE:
                print(f"{arquivo.name} -> {nome}/")
            else:
                destino = pasta / nome
                destino.mkdir(exist_ok=True)
                destino_final = destino / arquivo.name
                contador = 1
                while destino_final.exists():
                    nome_novo = f"{arquivo.stem} ({contador}){arquivo.suffix}"
                    destino_final = destino / nome_novo
                    contador+=1
                arquivo.rename(destino_final)
                print(f"{arquivo.name} -> {nome}/{destino_final.name}")
            resumo[nome] = resumo.get(nome, 0) + 1
            break

print("\nResumo da organização:")
for nome, quantidade in resumo.items():
    print(f"{nome}: {quantidade} arquivo(s) movido(s)")
print(sum(resumo.values()), "arquivo(s) movido(s) no total.")