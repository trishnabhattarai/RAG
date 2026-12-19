from langchain_text_splitters import RecursiveCharacterTextSplitter

def chunk_text(text):
    splitter_object= RecursiveCharacterTextSplitter(
    chunk_size= 1000,
    chunk_overlap= 200,
    separators= ["\n\n", "\n", " ", ""]
    )

    splitted_text= splitter_object.split_text(text)

    return splitted_text