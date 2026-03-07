
import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableParallel, RunnablePassthrough, RunnableLambda
from langchain_core.output_parsers import StrOutputParser
load_dotenv()

# <-- change to your PDF filename
PDF_PATH = "islr.pdf"

# load the pdf file
loader = PyPDFLoader(PDF_PATH)
# one document per page
docs = loader.load()

# chunk
splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150)
splits = splitter.split_documents(docs)

# embed + indexes
emb = OpenAIEmbeddings(model="text-embedding-3-small")
vs = FAISS.from_documents(splits, emb)
retriever = vs.as_retriever(search_type="similarity", search_kwargs={"k": 4})

# prompt
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "Answer ONLY from the provided context. If not found, say you don't know"),
        ("human", "Question: {question}\n\nContext:\n{context}")
    ]
)

def format_docs(docs): 
    return "\n\n".join(d.page_content for d in docs)


# 5) Chain
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

parallel = RunnableParallel({
    "context": retriever | RunnableLambda(format_docs),
    "question": RunnablePassthrough()
})

chain = parallel | prompt | llm | StrOutputParser()

# 6) Ask questions
print("PDF RAG ready. Ask a question (or Ctrl+C to exit).")
q = input("\nQ: ")
ans = chain.invoke(q.strip())
print("\nA:", ans)





