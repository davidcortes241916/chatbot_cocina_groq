import chatbot.rag.state as state
from chatbot.rag.embeddings import embed_query

def retrieve(question):
    q_vector = embed_query(question)
    return state.store.search(q_vector)