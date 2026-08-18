from pathlib import Path

# Pasta onde estão as fotos
pasta_fotos = Path("fotos")

# Extensões aceitas
extensoes = {
    ".jpg",
    ".jpeg",
    ".png",
    ".gif",
    ".webp",
    ".bmp"
}

# Verifica se a pasta existe
if not pasta_fotos.exists():
    print("Erro: a pasta 'fotos' não foi encontrada.")
    exit()

# Procura as imagens
imagens = [
    arquivo
    for arquivo in pasta_fotos.iterdir()
    if arquivo.is_file() and arquivo.suffix.lower() in extensoes
]

# Ordena pelo nome
imagens.sort(key=lambda arquivo: arquivo.name.lower())

# Cria o HTML das imagens
galeria = ""

for imagem in imagens:
    galeria += f'        <img src="fotos/{imagem.name}" alt="Gordo">\n'

# Abre o index.html
arquivo_html = Path("index.html")

if not arquivo_html.exists():
    print("Erro: index.html não foi encontrado.")
    exit()

html = arquivo_html.read_text(encoding="utf-8")

# Procura a div da galeria
inicio = html.find('<div class="fotos">')

if inicio == -1:
    print("Erro: não encontrei <div class=\"fotos\"> no index.html.")
    exit()

# Procura o fechamento da div
fim = html.find("</div>", inicio)

if fim == -1:
    print("Erro: não encontrei o fechamento da div da galeria.")
    exit()

fim += len("</div>")

# Cria a nova galeria
nova_galeria = f'''<div class="fotos">
{galeria}    </div>'''

# Substitui a galeria antiga
html = html[:inicio] + nova_galeria + html[fim:]

# Salva o HTML
arquivo_html.write_text(html, encoding="utf-8")

print(f"{len(imagens)} imagens adicionadas à galeria.")