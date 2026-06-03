import fitz  
import pandas as pd

def load_pdf(path):
    documento= fitz.open(path)
    return [page.get_text() for page in documento]

    