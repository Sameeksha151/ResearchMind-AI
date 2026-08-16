import fitz


def extract_pdf(uploaded_file):
    data = uploaded_file.getvalue()
    doc = fitz.open(stream=data, filetype="pdf")
    parts = [page.get_text("text") for page in doc]
    return "\n".join(parts).strip(), len(doc)


def clip_text(text, limit=12000):
    text = text or ""
    return text if len(text) <= limit else text[:limit] + "\n\n[Text clipped.]"
