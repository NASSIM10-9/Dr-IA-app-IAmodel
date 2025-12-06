import os
import time
from typing import List
from pathlib import Path
import logging
import pypdf
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain.schema import Document
import chromadb

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Chemins des fichiers locaux
DATA_DIR = Path("data")
PERSIST_DIR = Path("new_chroma_db")  # New database path

# Classe pour charger les PDFs
class RobustLargePDFLoader:
    """A robust PDF loader for large medical documents with comprehensive error handling."""
    
    def __init__(self, file_path: str):
        self.file_path = file_path
    
    def load(self) -> List[Document]:
        documents = []
        try:
            # Try to load the PDF with strict=False to handle corruption
            with open(self.file_path, 'rb') as file:
                pdf_reader = pypdf.PdfReader(file, strict=False)
                total_pages = len(pdf_reader.pages)
                logger.info(f"Processing PDF with {total_pages} pages: {os.path.basename(self.file_path)}")
                
                # Process pages in batches to handle memory efficiently
                batch_size = 50
                for batch_start in range(0, total_pages, batch_size):
                    batch_end = min(batch_start + batch_size, total_pages)
                    logger.info(f"Processing pages {batch_start + 1} to {batch_end} of {total_pages}")
                    
                    for page_num in range(batch_start, batch_end):
                        try:
                            page = pdf_reader.pages[page_num]
                            text = page.extract_text()
                            
                            if text and text.strip():
                                # Clean up the text
                                text = text.strip()
                                # Remove excessive whitespace
                                text = ' '.join(text.split())
                                
                                if len(text) > 50:  # Only include pages with substantial content
                                    doc = Document(
                                        page_content=text,
                                        metadata={
                                            "source": self.file_path,
                                            "page": page_num + 1,
                                            "total_pages": total_pages,
                                            "filename": os.path.basename(self.file_path)
                                        }
                                    )
                                    documents.append(doc)
                                    
                        except Exception as e:
                            logger.warning(f"Error extracting text from page {page_num + 1}: {e}")
                            continue
                    
                    # Log progress
                    logger.info(f"Processed {len(documents)} documents so far from {os.path.basename(self.file_path)}...")
                
                logger.info(f"Successfully processed {len(documents)} pages from {os.path.basename(self.file_path)}.")
                return documents
                
        except Exception as e:
            logger.error(f"Error loading PDF {self.file_path}: {e}")
            return documents

def run_ingest(
    data_dir: Path = DATA_DIR,
    persist_dir: Path = PERSIST_DIR,
    chunk_size: int = 1000,
    chunk_overlap: int = 200,
) -> None:
    """
    Ingest PDF files, create embeddings, and store in Chroma vector store.
    
    Args:
        data_dir: Directory containing PDF files
        persist_dir: Directory to store Chroma vector database
        chunk_size: Size of text chunks for splitting
        chunk_overlap: Overlap between chunks
    """
    logger.info("Starting ingestion of ALL PDF files in data directory...")
    
    # Find ALL PDF files in data directory and subdirectories
    pdf_files = list(data_dir.glob("**/*.pdf"))
    if not pdf_files:
        logger.error(f"No PDF files found in {data_dir}")
        return
    
    logger.info(f"Found {len(pdf_files)} PDF files to process:")
    for pdf_file in pdf_files:
        logger.info(f"  - {pdf_file}")
    
    all_documents = []
    
    for pdf_file in pdf_files:
        logger.info(f"\nProcessing: {pdf_file}")
        try:
            loader = RobustLargePDFLoader(str(pdf_file))
            documents = loader.load()
            if documents:
                all_documents.extend(documents)
                logger.info(f"✅ Added {len(documents)} documents from {pdf_file}")
            else:
                logger.warning(f"⚠️ No documents extracted from {pdf_file}")
        except Exception as e:
            logger.error(f"❌ Error processing {pdf_file}: {e}")
            continue
    
    if not all_documents:
        logger.error("No documents were successfully loaded from any PDF files.")
        return
    
    logger.info(f"\n📊 Total documents loaded: {len(all_documents)}")
    
    # Split documents into chunks
    logger.info("Splitting documents into chunks...")
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", " ", ""],
    )
    
    try:
        splits = splitter.split_documents(all_documents)
        logger.info(f"✅ Created {len(splits)} chunks from {len(all_documents)} documents.")
    except Exception as e:
        logger.error(f"❌ Error during text splitting: {e}")
        return

    # Create vector store
    try:
        logger.info("Creating embeddings and vector store...")
        embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2",
            model_kwargs={'device': 'cpu'},
            encode_kwargs={'device': 'cpu'}
        )
        
        # Hard reset the directory for clean schema
        try:
            import shutil
            shutil.rmtree(persist_dir, ignore_errors=True)
            persist_dir.mkdir(parents=True, exist_ok=True)
            logger.info("Reset vector DB directory for a clean build.")
        except Exception as reset_err:
            logger.warning(f"Directory reset failed: {reset_err}")

        # Create a new vector store (no explicit client settings)
        vectorstore = Chroma.from_documents(
            documents=splits,
            embedding=embeddings,
            persist_directory=str(persist_dir),
            collection_name="medical_knowledge_base",
        )

        # Verify the number of documents in the vector store
        collection = vectorstore._client.get_collection("medical_knowledge_base")
        num_vectors = collection.count()
        logger.info(f"✅ Successfully created new vector store with {num_vectors} chunks.")
        if num_vectors == len(splits):
            logger.info(f"✅ Verification passed: Vector store contains {num_vectors} vectors, matching {len(splits)} chunks.")
        else:
            logger.warning(f"⚠️ Verification failed: Vector store contains {num_vectors} vectors, expected {len(splits)} chunks.")
        
        logger.info(f"💾 Chroma DB stored at: {persist_dir.resolve()}")
        
        # Summary
        logger.info("\n🎉 INGESTION COMPLETE!")
        logger.info(f"📚 Processed {len(pdf_files)} PDF files")
        logger.info(f"📄 Extracted {len(all_documents)} documents")
        logger.info(f"🔍 Created {len(splits)} searchable chunks")
        logger.info("🚀 Your medical knowledge base is ready to use!")
        
    except Exception as e:
        logger.error(f"❌ Error during vector store creation: {e}")
        return

if __name__ == "__main__":
    run_ingest()