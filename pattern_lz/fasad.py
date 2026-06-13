class FileLoader:
    def load(self, filename: str) -> str:
        print(f"Загрузка файла: {filename}")
        return f"Данные файла (filename)"
    
class AudioDecoder:
    def decode(self, data: str) -> str:
        print("Декодирование аудио...")
        return "Декодированное аудио"
    
    class VideoDecoder:
     def decode(self, data: str) -> str:
        print("Декодирование видео...")
        return "Декодированное видео"
     
class VideoProcessor:
    def process(self, video: str, audio: str):
        print("Обработка видео и аудио...")
        return "Обработанные медиаданные"
    
class FileSaver:
    def save(self, result: str, filename: str) -> None:
        print(f"Сохранение результата в (filename)")
