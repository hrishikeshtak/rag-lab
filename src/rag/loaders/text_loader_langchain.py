from dotenv import load_dotenv
from langchain_community.document_loaders import TextLoader
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI

load_dotenv()

loader = TextLoader("data/cricket.txt", encoding="utf-8")
documents = loader.load()

print(documents[0].page_content)
print(documents[0].metadata)

model = ChatOpenAI(model="gpt-4o-mini")
prompt = PromptTemplate(
    template="What is the main topic of the following text: {text}",
    input_variables=["text"],
)

parser = StrOutputParser()

chain = prompt | model | parser
result = chain.invoke({"text": documents[0].page_content})
print(result)
