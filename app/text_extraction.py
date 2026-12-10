import fitz
document= fitz.open("Trishna_Bhattarai_CV_AI.pdf")
for page in document:
    text_of_each_page= page.get_text()