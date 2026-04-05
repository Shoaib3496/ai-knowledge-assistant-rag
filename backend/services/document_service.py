
from utils.pdf_loader import load_pdf
from utils.text_splitter import split_text
from services.embedding_service import store_embeddings

def process_document(file):
    text = load_pdf(file)
    chunks = split_text(text)
    store_embeddings(chunks)
