def chunk_text(pages, chunk_size= 400):
    chunks= []

    for page in pages:
        palabras= page.split()

        for i in range(0, len(palabras), chunk_size):
            chunk= " ".join(palabras[i:i+chunk_size])
            chunks.append(chunk)
            
    return chunks