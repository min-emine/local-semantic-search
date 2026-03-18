from core.parser import DocumentParser
import os

if __name__ == "__main__":
    parser = DocumentParser(chunk_size=100, overlap=20)
    
    test_file = "data/test.txt" 
    
    try:
        os.makedirs("data", exist_ok=True)
        
        with open(test_file, "w", encoding="utf-8") as f:
            f.write("Bu, yerel semantik arama motorumuzun test metnidir. " * 50)
            
        print("Dosya okunuyor...")
        text = parser.extract_text(test_file)
        
        print("Metin parçalanıyor (chunking)...")
        chunks = parser.chunk_text(text)
        
        print(f"\nToplam okunan kelime: {len(text.split())}")
        print(f"Oluşturulan parça (chunk) sayısı: {len(chunks)}")
        print("-" * 40)
        print(f"İlk Chunk Önizlemesi:\n{chunks[0]}...")
        
    except Exception as e:
        print(f"Hata: {e}")