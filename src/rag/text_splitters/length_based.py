from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

# text = """
# Since you're building a serious Python repository for learning RAG, my recommendation is to standardize on Ruff + Black. 
# Ruff can handle linting, unused imports, and many automatic fixes, while Black handles formatting. 
# You can keep isort if you like, but Ruff is also capable of sorting imports (ruff check --select I --fix), 
# so many modern projects use just Ruff + Black.
# """


# splitter = CharacterTextSplitter(
#     chunk_size=100,
#     chunk_overlap=0,
#     separator=""
# )

# result = splitter.split_text(text)

# print(result)


loader = PyPDFLoader("data/dl-curriculum.pdf")

docs = loader.load()

splitter = CharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=0,
    separator=""
)

result = splitter.split_documents(docs)

# print(result)
print(result[0].page_content)
print(result[0].metadata)
