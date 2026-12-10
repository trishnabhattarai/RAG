import unicodedata
import re
from text_extraction import text_of_each_page

def clean_text(text):
    
    #unicode normalization
    unicode_normalized_text= unicodedata.normalize("NFKD", text_of_each_page)

    #line ending normalization
    line_ending_normalized_text= unicode_normalized_text.replace("\r\n","\n").replace("\r","\n")

    #space and tabs cleaning
    space_and_tab_cleaned_text= re.sub(r"[ \t]+", " ", line_ending_normalized_text)

    #leading and trailing whitespace removal
    for white_space_removed_text in space_and_tab_cleaned_text:
        white_space_removed_text= space_and_tab_cleaned_text.strip()

    #multiple newlines reduction
    multiple_newlines_reduced_text= re.sub(r"\n+", "\n", white_space_removed_text)

    return multiple_newlines_reduced_text