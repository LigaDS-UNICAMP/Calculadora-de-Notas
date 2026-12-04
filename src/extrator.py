import fitz  # PyMuPDF


def extrair_pdf(arquivo_bytes: bytes) -> dict:
    """
    Extrai conteúdo de um PDF.
    Retorna {"tipo": "texto", "conteudo": str} se o PDF tiver texto seleccionável,
    ou {"tipo": "imagem", "conteudo": bytes, "mime": "image/png"} se for escaneado.
    """
    doc = fitz.open(stream=arquivo_bytes, filetype="pdf")
    texto = "".join(pagina.get_text() for pagina in doc)

    if texto.strip():
        return {"tipo": "texto", "conteudo": texto}

    # PDF escaneado: converte todas as páginas em imagens (máx. 10)
    paginas = []
    for pagina in list(doc)[:10]:
        pix = pagina.get_pixmap(dpi=150)
        paginas.append(pix.tobytes("png"))
    return {"tipo": "imagens", "conteudo": paginas, "mime": "image/png"}


def extrair_imagem(arquivo_bytes: bytes, mime_type: str = "image/jpeg") -> dict:
    """Encapsula os bytes da imagem para envio ao Gemini."""
    return {"tipo": "imagem", "conteudo": arquivo_bytes, "mime": mime_type}


def obter_preview_pdf(arquivo_bytes: bytes) -> bytes:
    """Renderiza a primeira página do PDF como PNG para exibição no Streamlit."""
    doc = fitz.open(stream=arquivo_bytes, filetype="pdf")
    pix = doc[0].get_pixmap(dpi=100)
    return pix.tobytes("png")
