from markdown_it import MarkdownIt

import PyPDF2

def extract_text_from_pdf(file):
    text = ""
    reader=PyPDF2.PdfReader(file)
    
    for page in reader.pages:
        text += page.extract_text() + "\n"
    
    return text

def extract_text_from_txt(file):
    return file.read().decode("utf-8")

def extract_text_from_md(file):
    md=MarkdownIt()
    text=file.read().decode("utf-8")

    return md.render(text)