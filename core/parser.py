import os
import fitz  # PyMuPDF kütüphanesini bu isimle içe aktarırız

class DocumentParser:
    def __init__(self, chunk_size=250, overlap=50):
        """
        Metinleri anlamlı parçalara bölmek için ayarlar.
        chunk_size: Her bir parçanın ortalama kelime sayısı
        overlap: Bağlamın kopmaması için parçalar arasındaki örtüşme kelime sayısı
        """
        self.chunk_size = chunk_size
        self.overlap = overlap

    def extract_text(self, file_path: str) -> str:
        """Verilen dosyanın (PDF veya TXT) içeriğini okur."""
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Dosya bulunamadı: {file_path}")

        ext = os.path.splitext(file_path)[1].lower()
        
        if ext == '.txt':
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
                
        elif ext == '.pdf':
            text = ""
            with fitz.open(file_path) as doc:
                for page in doc:
                    text += page.get_text() + "\n"
            return text
            
        else:
            raise ValueError(f"Desteklenmeyen dosya formatı: {ext}. Lütfen .txt veya .pdf kullanın.")

    def chunk_text(self, text: str) -> list[str]:
        """Metni, örtüşen (overlapping) parçalara böler."""
        words = text.split()
        chunks = []
        
        if not words:
            return chunks

        step = self.chunk_size - self.overlap
        
        if step <= 0:
            step = self.chunk_size

        for i in range(0, len(words), step):
            chunk = " ".join(words[i:i + self.chunk_size])
            chunks.append(chunk)
            
        return chunks