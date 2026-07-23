import pdfplumber
import docx2txt


def extract_text(filepath):

    text = ""

    if filepath.endswith(".pdf"):

        with pdfplumber.open(filepath) as pdf:

            for page in pdf.pages:

                page_text = page.extract_text()

                if page_text:

                    text += page_text + "\n"

    elif filepath.endswith(".docx"):

        text = docx2txt.process(filepath)

    return text