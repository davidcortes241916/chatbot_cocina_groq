from chatbot.rag.loader import load_pdf
from chatbot.rag.pdf_proceso import chunk_text
from chatbot.rag.embeddings import embed_texts
from chatbot.rag.retriever import retrieve
from chatbot.rag.prompt import build_prompt
from chatbot.rag.llm import call_llm
from chatbot.rag.vectorstore import VectorStore

import chatbot.rag.state as state


def init_store(vectors, texts):
    state.store = VectorStore(dimension=len(vectors[0]))
    state.store.add(vectors, texts)

    print("VectorStore inicializado")


pages = load_pdf("chatbot/data/recetas.pdf")
chunks = chunk_text(pages)
vectors = embed_texts(chunks)

init_store(vectors, chunks)


def ask(question):
    context = retrieve(question)

    prompt = build_prompt(
        context=context,
        question=question
    )

    return call_llm(prompt)