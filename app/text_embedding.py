from langchain_huggingface import HuggingFaceEmbeddings

def generate_embeddings(chunks):

    embedding_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True}
    )

    embeddings = embedding_model.embed_documents(chunks)

    return embeddings