import fitz
from app.text_extraction import extract_text_from_pdf
from app.text_cleaning_and_normalization import clean_text
from app.text_chunking import chunk_text
from app.text_embedding import generate_embeddings

document= fitz.open("Trishna_Bhattarai_CV_AI.pdf")

extracted_text= extract_text_from_pdf(document)
cleaned_text= clean_text(extracted_text)
chunked_text= chunk_text(cleaned_text)
embeddings= generate_embeddings(chunked_text)