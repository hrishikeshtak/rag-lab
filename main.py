"""Main module for RAG Lab."""

from src.rag.loaders.text_loader import TextLoader


def load_documents():
    """Load documents from the data directory."""
    text_loader = TextLoader("data/sample.txt")
    return text_loader.load()


def main():
    """Main function."""
    print("Hello from rag-lab!")
    documents = load_documents()
    print(documents)
    

if __name__ == "__main__":
    main()
