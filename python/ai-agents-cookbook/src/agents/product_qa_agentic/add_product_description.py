from asyncio import create_subprocess_exec

from langchain.tools.retriever import create_retriever_tool
from langchain_chroma import Chroma
from langchain_community.document_loaders import PyPDFLoader
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from agents.base import embedding
import os

# Get the path relative to the agents directory
current_dir = os.path.dirname(os.path.abspath(__file__))
pdf_path = os.path.join(current_dir, "..", "data", "Laptop product descriptions.pdf")

loader = PyPDFLoader(pdf_path)
docs = loader.load()

text_splitter = RecursiveCharacterTextSplitter(chunk_size=1024, chunk_overlap=256)
splits = text_splitter.split_documents(docs)

prod_feature_store = Chroma.from_documents(documents=splits, embedding=embedding)

get_product_features = create_retriever_tool(
    prod_feature_store.as_retriever(search_kwargs={"k": 1}),
    name="Get_Product_Features",
    description="""
    this store contains deyails about laptop. It lists the avaliable laptops 
    and their features including CPU, memry, storage, design and advantages
    """,
)
print(prod_feature_store.as_retriever().invoke("Tell me about the AlphaBook Pro"))
