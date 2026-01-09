from langchain_openai import ChatOpenAI
from langchain_openai.embeddings import OpenAIEmbeddings


model_1 = ChatOpenAI(
    base_url='http://litellm:4000',
    api_key='sk-1234', #type:ignore
    model='vtnet/gpt-oss-120b'
)

model_2 = ChatOpenAI(
    base_url='http://litellm:4000',
    api_key='sk-1234', #type:ignore
    model='vtnet/gpt-oss-120b'
)

embedding = OpenAIEmbeddings(
    base_url='http://litellm:4000',
    api_key='sk-1234', #type:ignore
    model='nomic-embed-text',
)
