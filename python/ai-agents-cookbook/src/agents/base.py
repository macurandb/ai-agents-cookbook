from dotenv import load_dotenv
from langchain_openai.llms import OpenAI
from langchain_openai.chat_models import ChatOpenAI
from langchain_openai.embeddings import OpenAIEmbeddings
import os


_ = load_dotenv()

from dotenv import load_dotenv

model = ChatOpenAI()


# Setup Embeding

embedding = OpenAIEmbeddings(model="text-embedding-3-large")
