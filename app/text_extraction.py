
def extract_text_from_pdf(file_path):
    for page in file_path:
        text_of_each_page = page.get_text()
    return text_of_each_page