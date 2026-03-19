from core.parser import DocumentParser
from core.engine import SemanticEngine
import os

if __name__ == "__main__":
    parser = DocumentParser(chunk_size=50, overlap=10)
    engine = SemanticEngine()
    
    test_file = "data/test.txt"
    os.makedirs("data", exist_ok=True)
    
    sample_text = """
    Güneş sistemi milyarlarca yıl önce devasa bir gaz ve toz bulutunun çökmesiyle oluştu. 
    Mars, Dünya'ya benzeyen yapısıyla insanlığın en çok ilgisini çeken gezegenlerden biridir. 
    Kara delikler, çekim kuvvetleri o kadar güçlüdür ki ışık bile onlardan kaçamaz.
    Yapay zeka modelleri son yıllarda insan dilini anlamada büyük bir devrim yarattı.
    """
    
    with open(test_file, "w", encoding="utf-8") as f:
        f.write(sample_text)
        
    print("--- 1. AŞAMA: OKUMA VE VERİTABANINA YAZMA ---")
    text = parser.extract_text(test_file)
    chunks = parser.chunk_text(text)
    
    engine.add_documents(chunks, test_file)
    
    print("\n--- 2. AŞAMA: SEMANTİK ARAMA ---")
    search_query = "Kızıl gezegene ne zaman astronot göndereceğiz?"
    print(f"Sorgu: '{search_query}'\n")
    
    results = engine.search(query=search_query, n_results=1)
    
    if results['documents'][0]:
        print("En Yakın Sonuç:")
        print(f"Metin: {results['documents'][0][0]}")
        print(f"Kaynak: {results['metadatas'][0][0]['source']}")
    else:
        print("Sonuç bulunamadı.")