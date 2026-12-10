from text_cleaning_and_normalization import multiple_newlines_reduced_text
from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter_object= RecursiveCharacterTextSplitter(
    chunk_size= 1000,
    chunk_overlap= 200,
    separators= ["\n\n", "\n", " ", ""]
)

splitted_text= splitter_object.split_text(multiple_newlines_reduced_text)