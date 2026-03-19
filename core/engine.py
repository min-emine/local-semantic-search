import os
import chromadb
from chromadb.utils import embedding_functions

class SemanticEngine:
    def __init__(self, db_path="./chroma_db", collection_name="local_documents"):
        """
        Vektör veritabanını ve embedding modelini başlatır.
        db_path: Veritabanının yerel olarak kaydedileceği klasör
        """
        os.makedirs(db_path, exist_ok=True)
        
        self.client = chromadb.PersistentClient(path=db_path)
        
        self.embedding_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
            model_name="all-MiniLM-L6-v2"
        )
        
        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            embedding_function=self.embedding_fn
        )

    def add_documents(self, chunks: list[str], source_file: str):
        """
        Metin parçalarını (chunks) alır, vektörlere çevirir ve veritabanına kaydeder.
        """
        if not chunks:
            print("Uyarı: Eklenecek metin parçası bulunamadı.")
            return

        ids = [f"{os.path.basename(source_file)}_chunk_{i}" for i in range(len(chunks))]
        
        metadatas = [{"source": source_file, "chunk_index": i} for i in range(len(chunks))]

        self.collection.add(
            documents=chunks,
            metadatas=metadatas,
            ids=ids
        )
        print(f"Başarılı: '{os.path.basename(source_file)}' dosyasından {len(chunks)} parça veritabanına eklendi.")

    def search(self, query: str, n_results: int = 3):
        """
        Verilen sorguya anlamsal olarak en yakın parçaları (chunks) getirir.
        """
        results = self.collection.query(
            query_texts=[query],
            n_results=n_results
        )
        
        return results