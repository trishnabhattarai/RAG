import unicodedata
import re
from text_extraction import text_of_each_page

def clean_text(text):
    
    #unicode normalization
    unicode_normalized_text= unicodedata.normalize("NFKD", text)

    #line ending normalization
    line_ending_normalized_text= unicode_normalized_text.replace("\r\n","\n").replace("\r","\n")

    #space and tabs cleaning
    space_and_tab_cleaned_text= re.sub(r"[ \t]+", " ", line_ending_normalized_text)

    #leading and trailing whitespace removal
    white_space_removed_text= space_and_tab_cleaned_text.strip()

    #multiple newlines reduction
    multiple_newlines_reduced_text= re.sub(r"\n+", "\n", white_space_removed_text)

    return multiple_newlines_reduced_text


#perfect senior level

# import unicodedata
# import re


# def normalize_unicode(text: str) -> str:
#     return unicodedata.normalize("NFKD", text)


# def normalize_line_endings(text: str) -> str:
#     return text.replace("\r\n", "\n").replace("\r", "\n")


# def clean_spaces_and_tabs(text: str) -> str:
#     return re.sub(r"[ \t]+", " ", text)


# def remove_leading_trailing_whitespace(text: str) -> str:
#     return text.strip()


# def reduce_multiple_newlines(text: str) -> str:
#     return re.sub(r"\n+", "\n", text)


# def clean_text(text: str) -> str:

#     text = normalize_unicode(text)

#     text = normalize_line_endings(text)

#     text = clean_spaces_and_tabs(text)

#     text = remove_leading_trailing_whitespace(text)

#     text = reduce_multiple_newlines(text)

#     return text
