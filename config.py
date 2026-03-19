import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
TAVILY_API_KEY = os.environ.get("TAVILY_API_KEY")

DATA_PATH = 'data.txt'

client = OpenAI(
    api_key=OPENAI_API_KEY
)

vector_store = client.vector_stores.create(name='Data Lines Vector Store')

uploaded = client.files.create(
    file=open(DATA_PATH, 'rb'),
    purpose='assistants',
)

vs_file = client.vector_stores.files.create_and_poll(
    file_id=uploaded.id,
    vector_store_id=vector_store.id
)

print('vector store status: ', vs_file.status)
