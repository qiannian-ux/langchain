from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_deepseek import ChatDeepSeek
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_classic.chains import ConversationalRetrievalChain


def qa_agent(deepseek_api_key, memory, pdf_path, question):
    llm = ChatDeepSeek(model='deepseek-flash', api_key=deepseek_api_key, extra_body={"thinking": {"type": "disabled"}})
    loader = PyPDFLoader(str(pdf_path))
    docs = loader.load()
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=80,
        separators=["\n\n", "\n", "。", ".", ",", "、", ""]
    )
    texts = text_splitter.split_documents(docs)
    BASE_DIR = Path(__file__).resolve().parent
    EMB_DIR = BASE_DIR / "models" / "bge-small-zh-v1.5"
    embeddings_model = HuggingFaceEmbeddings(
        model_name=str(EMB_DIR) if EMB_DIR.exists() else "BAAI/bge-small-zh-v1.5",
        model_kwargs={"local_files_only": True},
        encode_kwargs={"normalize_embeddings": True},
    )
    db = FAISS.from_documents(texts, embeddings_model)
    retriever = db.as_retriever()
    qa = ConversationalRetrievalChain.from_llm(
        llm=llm,
        retriever=retriever,
    )
    chat_history = []
    pending = None
    msgs = getattr(getattr(memory, "chat_memory", None), "messages", []) if memory else []
    for m in msgs:
        kind = getattr(m, "type", "")
        if kind == "human":
            pending = m.content
        elif kind == "ai" and pending is not None:
            chat_history.append((pending, m.content))
            pending = None
    result = qa.invoke({"question": question, "chat_history": chat_history})
    return result.get("answer", "")
