from langchain_community.document_loaders import PyPDFLoader
from langchain_deepseek import ChatDeepSeek
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_classic.chains import ConversationalRetrievalChain


def qa_agent(deepseek_api_key, memory, uploaded_file, question):
    llm = ChatDeepSeek(model='deepseek-flash', api_key=deepseek_api_key)
    file_content = uploaded_file.read()
    temp_file_path = "temp.pdf"
    with open(temp_file_path, 'wb') as temp_file:
        temp_file.write(file_content)
    loader = PyPDFLoader(temp_file_path)
    docs = loader.load()
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=50,
        separators=["\n\n", "\n", "。", ".", ",", "、", ""]
    )
    texts = text_splitter.split_documents(docs)
    embeddings_model = HuggingFaceEmbeddings(model_name="BAAI/bge-small-zh-v1.5")
    db = FAISS.from_documents(texts, embeddings_model)
    retriever = db.as_retriever()
    qa = ConversationalRetrievalChain.from_llm(
        llm=llm,
        memory=memory,
        retriever=retriever,
    )
    qa.invoke({"chat_history": memory, "question": question})
    print(qa)
