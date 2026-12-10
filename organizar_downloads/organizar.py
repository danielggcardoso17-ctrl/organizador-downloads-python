from pathlib import Path

TESTE = True

pasta = Path.home() / "Downloads" / "teste" 

tipos = {
     "Imagens": [".jpg", ".png"],
     "Documentos": [".pdf", ".txt"],
     "Compactados": [".zip"]
}

for arquivo in pasta.iterdir():
    if not arquivo.is_file():
        continue
    
    for nome, extensoes in tipos.items():
        if arquivo.suffix.lower() in extensoes:
            print(f"[teste] {arquivo.name} -> {nome}/")
            break