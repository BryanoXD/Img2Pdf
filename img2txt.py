import os
from pdf2image import convert_from_path
import pytesseract

# ==============================
# CONFIGURAÇÕES DO TESSERACT
# ==============================

# Caminho completo para o executável do Tesseract
pytesseract.pytesseract.tesseract_cmd = r"caminho\Tesseract-OCR\tesseract.exe"

# Caminho para a pasta tessdata (onde estão os arquivos .traineddata)
os.environ["TESSDATA_PREFIX"] = r"caminho\Tesseract-OCR\tessdata"

def extrair_texto_pdf(caminho_pdf, idioma="por"):
    """
    Lê um arquivo PDF que contém imagens e extrai o texto usando OCR.
    Salva o texto em um arquivo .txt com o mesmo nome do PDF.
    """
    print(f"Lendo o arquivo: {caminho_pdf}")
    imagens = imagens = convert_from_path(caminho_pdf, poppler_path=r"caminho\poppler-25.07.0\Library\bin")

    texto_final = ""

    for i, img in enumerate(imagens):
        print(f"Extraindo texto da página {i+1}...")
        texto = pytesseract.image_to_string(img, lang=idioma)
        texto_final += f"\n\n=== Página {i+1} ===\n\n{texto}"

    # Nome do arquivo de saída
    nome_saida = os.path.splitext(caminho_pdf)[0] + "_extraido.txt"

    with open(nome_saida, "w", encoding="utf-8") as f:
        f.write(texto_final)

    print(f"\n✅ Texto extraído com sucesso! Arquivo salvo em:\n{nome_saida}")

# ==============================
# EXECUÇÃO DIRETA
# ==============================

if __name__ == "__main__":
    # Altere o nome abaixo para o seu PDF
    caminho_pdf = r"caminho\arquivo.pdf"

    # Idioma: "por" para português, "eng" para inglês
    extrair_texto_pdf(caminho_pdf, idioma="por")
