from pathlib import Path

TESTE = False

pasta = Path.home() / "Downloads" 

tipos = {
     "Imagens": [".jpeg", ".png"],
     "Documentos": [".md", ".pdf", ".txt"],
     "Compactados": [".zip"],
     "Audio": [".mp3", ".wav"],
}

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
                arquivo.rename(destino / arquivo.name)
                print(f"{arquivo.name} -> {nome}/")
            break