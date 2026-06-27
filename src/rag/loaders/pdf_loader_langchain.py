from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader(file_path="data/dl-curriculum.pdf")

docs = loader.load()

# print(docs)
print(docs[0])
