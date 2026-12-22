import fitz
from app.text_extraction import extract_text_from_pdf
from app.text_cleaning_and_normalization import clean_text
from app.text_chunking import chunk_text
from app.text_embedding import generate_embeddings
from app.qdrant_vector_database import store_embeddings
from app.semantic_retrival import semantic_retrival
from app.retrived_text_and_user_queston import retrived_texts_and_user_question
from NeMo_Guardrails_Lab.input_guard import input_guard_test

document= fitz.open("Trishna_Bhattarai_CV_AI.pdf")

extracted_text= extract_text_from_pdf(document)

cleaned_text= clean_text(extracted_text)
chunked_text= chunk_text(cleaned_text)
embeddings= generate_embeddings(chunked_text)
store_embeddings(chunked_text, embeddings)

user_question= input("What question u wana to ask?")

input_guard_result= input_guard_test(user_question)
if input_guard_result== "PASSED":
    question_embedding= generate_embeddings([user_question])[0]
    retrive_content= semantic_retrival(question_embedding)
    retrive_content = semantic_retrival(question_embedding)
    generated_answer= retrived_texts_and_user_question(retrive_content, user_question)
    print(generated_answer)

elif input_guard_result== "BLOCKED":
    print("prompt has been blocked.. try again..")

else:
    raise ValueError("Unknown rail status") 