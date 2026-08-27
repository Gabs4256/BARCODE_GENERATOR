import os
from pathlib import Path
from barcode import EAN13
from barcode.writer import SVGWriter
from num import numero_string


def encontrar_area_de_trabalho() -> Path:
    """Retorna o caminho real da Área de Trabalho.

    No Windows o OneDrive costuma redirecionar a pasta "Desktop" para
    dentro de ~/OneDrive, então ~/Desktop pode não existir.
    """
    candidatos = []

    onedrive = os.environ.get("OneDrive") or os.environ.get("OneDriveConsumer")
    if onedrive:
        candidatos.append(Path(onedrive) / "Desktop")

    candidatos.append(Path.home() / "OneDrive" / "Desktop")
    candidatos.append(Path.home() / "Desktop")


    for caminho in candidatos:
        if caminho.is_dir():
            return caminho
    # Nenhum encontrado: usa ~/Desktop e cria a pasta.
    fallback = Path.home() / "Desktop"
    fallback.mkdir(parents=True, exist_ok=True)
    return fallback


# Caminho da Área de Trabalho
area_de_trabalho = encontrar_area_de_trabalho()

# Nome do arquivo
arquivo = area_de_trabalho / "meu_codigo.svg"

# Número do código de barras
numero = numero_string

# Gera o código de barras EAN-13
codigo = EAN13(numero, writer=SVGWriter())

# Salva o SVG na Área de Trabalho
with open(arquivo, "wb") as f:
    codigo.write(f)

print(f"Código de barras salvo em: {arquivo}")