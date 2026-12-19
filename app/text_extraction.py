import pymupdf

def extract_text_from_pdf(file_path):

    document = pymupdf.open(file_path)

    extracted_text = ""

    for page in document:

        text_of_each_page = page.get_text("text")

        extracted_text += text_of_each_page + "\n"

    document.close()

    return extracted_text