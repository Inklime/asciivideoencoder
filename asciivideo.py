import cv2
import numpy as np
import os
from time import sleep

class ColorVideoToASCII:
    def __init__(self, video_path, width=80, height=40, fps=30):
        self.video_path = video_path
        self.width = width
        self.height = height
        self.fps = fps
        self.ascii_chars = "@%#*+=-:. "
        
    def resize_frame(self, frame):
        return cv2.resize(frame, (self.width, self.height))
    
    def pixel_to_ascii(self, pixel):
        brightness = np.mean(pixel[:3])
        char_index = int(brightness / 255 * (len(self.ascii_chars) - 1))
        return self.ascii_chars[char_index]
    
    def get_color_code(self, pixel):
        """Исправлено: правильный порядок цветов BGR -> RGB"""
        b, g, r = pixel[:3]  # OpenCV использует BGR, преобразуем в RGB для ANSI
        return f"\033[38;2;{r};{g};{b}m"
    
    def frame_to_ascii(self, frame):
        ascii_frame = ""
        for row in frame:
            for pixel in row:
                color_code = self.get_color_code(pixel)
                ascii_char = self.pixel_to_ascii(pixel)
                ascii_frame += f"{color_code}{ascii_char}"
            ascii_frame += "\n"
        ascii_frame += "\033[0m"
        return ascii_frame
    
    def clear_console(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def convert_video(self):
        cap = cv2.VideoCapture(self.video_path)
        
        if not cap.isOpened():
            print("Ошибка: Не удалось открыть видео файл")
            return
        
        frame_delay = 1.0 / self.fps
        
        try:
            while True:
                ret, frame = cap.read()
                
                if not ret:
                    break
                
                # OpenCV уже использует BGR, не нужно конвертировать
                # Просто изменяем размер
                resized_frame = self.resize_frame(frame)
                
                # Преобразуем в ASCII
                ascii_art = self.frame_to_ascii(resized_frame)
                
                # Очищаем консоль и выводим кадр
                self.clear_console()
                print(ascii_art)
                
                sleep(frame_delay)
                
        except KeyboardInterrupt:
            print("\nПреобразование прервано пользователем")
        
        finally:
            cap.release()

# Альтернативная упрощенная версия с явным преобразованием
class SimpleColorVideoToASCII:
    def __init__(self, video_path, width=80, height=40, fps=30):
        self.video_path = video_path
        self.width = width
        self.height = height
        self.fps = fps
        self.ascii_chars = "@%#*+=-:. "
        
    def resize_frame(self, frame):
        return cv2.resize(frame, (self.width, self.height))
    
    def pixel_to_ascii(self, pixel):
        brightness = np.mean(pixel[:3])
        char_index = int(brightness / 255 * (len(self.ascii_chars) - 1))
        return self.ascii_chars[char_index]
    
    def get_color_code(self, b, g, r):
        """Прямая передача цветов в правильном порядке"""
        return f"\033[38;2;{r};{g};{b}m"
    
    def frame_to_ascii(self, frame):
        ascii_frame = ""
        for row in frame:
            for pixel in row:
                # OpenCV: pixel = [B, G, R]
                b, g, r = pixel[:3]
                color_code = self.get_color_code(b, g, r)
                ascii_char = self.pixel_to_ascii(pixel)
                ascii_frame += f"{color_code}{ascii_char}"
            ascii_frame += "\n"
        ascii_frame += "\033[0m"
        return ascii_frame
    
    def clear_console(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def convert_video(self):
        cap = cv2.VideoCapture(self.video_path)
        
        if not cap.isOpened():
            print("Ошибка: Не удалось открыть видео файл")
            return
        
        frame_delay = 1.0 / self.fps
        
        try:
            while True:
                ret, frame = cap.read()
                
                if not ret:
                    break
                
                resized_frame = self.resize_frame(frame)
                ascii_art = self.frame_to_ascii(resized_frame)
                
                self.clear_console()
                print(ascii_art)
                
                sleep(frame_delay)
                
        except KeyboardInterrupt:
            print("\nПреобразование прервано пользователем")
        
        finally:
            cap.release()

# Версия с проверкой поддержки цветов терминалом
class SmartVideoToASCII:
    def __init__(self, video_path, width=80, height=40, fps=30, color=True):
        self.video_path = video_path
        self.width = width
        self.height = height
        self.fps = fps
        self.color_support = color
        self.ascii_chars = "@%#*+=-:. "
        
    def resize_frame(self, frame):
        return cv2.resize(frame, (self.width, self.height))
    
    def pixel_to_ascii(self, pixel):
        brightness = np.mean(pixel[:3])
        char_index = int(brightness / 255 * (len(self.ascii_chars) - 1))
        return self.ascii_chars[char_index]
    
    def get_color_code(self, pixel):
        if not self.color_support:
            return ""
        b, g, r = pixel[:3]
        return f"\033[38;2;{r};{g};{b}m"
    
    def frame_to_ascii(self, frame):
        ascii_frame = ""
        for row in frame:
            for pixel in row:
                color_code = self.get_color_code(pixel)
                ascii_char = self.pixel_to_ascii(pixel)
                ascii_frame += f"{color_code}{ascii_char}"
            ascii_frame += "\n"
        if self.color_support:
            ascii_frame += "\033[0m"
        return ascii_frame
    
    def clear_console(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def convert_video(self):
        cap = cv2.VideoCapture(self.video_path)
        
        if not cap.isOpened():
            print("Ошибка: Не удалось открыть видео файл")
            return
        
        frame_delay = 1.0 / self.fps
        
        try:
            while True:
                ret, frame = cap.read()
                
                if not ret:
                    break
                
                resized_frame = self.resize_frame(frame)
                ascii_art = self.frame_to_ascii(resized_frame)
                
                self.clear_console()
                print(ascii_art)
                
                sleep(frame_delay)
                
        except KeyboardInterrupt:
            print("\nПреобразование прервано пользователем")
        
        finally:
            cap.release()

# Использование
if __name__ == "__main__":
    video_path = "input_video.mp4"
    
    # Выберите одну из версий:
    
    # 1. Цветная версия
    converter = ColorVideoToASCII(
        video_path=video_path,
        width=80,# you can change this
        height=40, # this
        fps=120 # and this
    )
    
    # 2. Или упрощенная версия
    # converter = SimpleColorVideoToASCII(
    #     video_path=video_path,
    #     width=80,
    #     height=40,
    #     fps=15
    # )
    
    # 3. Или умная версия с проверкой цвета
    # converter = SmartVideoToASCII(
    #     video_path=video_path,
    #     width=80,
    #     height=40,
    #     fps=15,
    #     color=True  # False для черно-белого
    # )
    
    converter.convert_video()
