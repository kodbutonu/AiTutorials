#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🎭 YÜZ DUYGU ANALİZİ PROJESİ
============================
Gerçek zamanlı kamera ile duygu tespiti yapan AI projesi.

Özellikler:
- 7 farklı duygu tespiti (mutlu, üzgün, öfkeli, şaşkın, korku, tiksinti, nötr)
- Türkçe şakalar ve espriler
- Ses efektleri
- ASCII art görseller

Gereksinimler:
- opencv-python
- deepface
- gtts
- numpy

Kullanım:
    python yuz_duygu_analiz.py

Author: Özgür
Date: 2025
"""

import cv2
import numpy as np
from deepface import DeepFace
import random
import time
from gtts import gTTS
import os
import tempfile
import platform

class DuyguAnalizi:
    def __init__(self):
        """Duygu Analizi sınıfını başlat"""
        self.duygular = {
            'happy': {'emoji': '😊', 'tr': 'Mutlu', 'renk': (0, 255, 0)},
            'sad': {'emoji': '😢', 'tr': 'Üzgün', 'renk': (255, 0, 0)},
            'angry': {'emoji': '😠', 'tr': 'Öfkeli', 'renk': (0, 0, 255)},
            'surprise': {'emoji': '😲', 'tr': 'Şaşkın', 'renk': (0, 255, 255)},
            'fear': {'emoji': '😨', 'tr': 'Korkmuş', 'renk': (128, 0, 128)},
            'disgust': {'emoji': '🤢', 'tr': 'Tiksinmiş', 'renk': (0, 128, 0)},
            'neutral': {'emoji': '😐', 'tr': 'Nötr', 'renk': (128, 128, 128)}
        }
        
        self.sakalar = {
            'happy': [
                "Gülmek sağlığa faydalıdır! 😊",
                "Pozitif enerji yayıyorsunuz! ✨",
                "Bu güzel gülümseme enfektif! 🌟"
            ],
            'sad': [
                "Üzülme, her şey geçecek! 💙",
                "Yarın daha güzel bir gün olacak! 🌅",
                "Sen çok değerlisin, unutma! 💎"
            ],
            'angry': [
                "Sakin ol, nefes al! 🌸",
                "Öfke geçicidir, sakinlik kalıcıdır! 🧘",
                "Bu da geçer yahu! 😌"
            ],
            'neutral': [
                "Bugün nasılsın? 🤔",
                "Keyifli bir gün dilerim! ☀️",
                "Hayat güzel! 🌈"
            ]
        }
        
        print("🎭 Duygu Analizi Başlatılıyor...")
        print("=" * 50)
    
    def ascii_art_goster(self, duygu):
        """ASCII art göster"""
        if duygu == 'happy':
            print("""
            😊 MUTLU 😊
         \\  o o  /
          \\  ∪  /
           -----
            """)
        elif duygu == 'sad':
            print("""
            😢 ÜZGÜN 😢
          \\  - -  /
           \\  ∩  /
            -----
            """)
        else:
            print(f"    {self.duygular[duygu]['emoji']} {self.duygular[duygu]['tr']} {self.duygular[duygu]['emoji']}")
    
    def ses_efekt_oyna(self, metin):
        """Metni sesli okut"""
        try:
            tts = gTTS(text=metin, lang='tr', slow=False)
            
            # Geçici dosya oluştur
            with tempfile.NamedTemporaryFile(delete=False, suffix='.mp3') as tmp_file:
                tts.save(tmp_file.name)
                
                # Ses dosyasını oynat
                if platform.system() == "Windows":
                    os.system(f"start {tmp_file.name}")
                elif platform.system() == "Darwin":  # macOS
                    os.system(f"afplay {tmp_file.name}")
                else:  # Linux
                    os.system(f"mpg123 {tmp_file.name}")
                
                # 3 saniye bekle ve dosyayı sil
                time.sleep(3)
                try:
                    os.unlink(tmp_file.name)
                except:
                    pass
                    
        except Exception as e:
            print(f"Ses efekti çalınamadı: {e}")
    
    def duygu_analiz_et(self, frame):
        """Duygu analizi yap"""
        try:
            # DeepFace ile analiz
            result = DeepFace.analyze(
                frame, 
                actions=['emotion'], 
                enforce_detection=False
            )
            
            # Sonuç türünü kontrol et
            if isinstance(result, list):
                result = result[0]
            
            emotions = result['emotion']
            dominant_emotion = result['dominant_emotion']
            
            return dominant_emotion, emotions
            
        except Exception as e:
            print(f"Duygu analizi hatası: {e}")
            return 'neutral', {'neutral': 100}
    
    def kamera_baslat(self):
        """Ana kamera döngüsü"""
        print("📹 Kamera başlatılıyor...")
        print("Çıkmak için 'q' tuşuna basın")
        
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            print("❌ Kamera açılamadı!")
            return
        
        last_analysis_time = 0
        analysis_interval = 2  # 2 saniyede bir analiz
        
        while True:
            ret, frame = cap.read()
            if not ret:
                print("❌ Kamera görüntüsü alınamadı!")
                break
            
            # Aynalama
            frame = cv2.flip(frame, 1)
            
            current_time = time.time()
            
            # Belirli aralıklarla analiz yap
            if current_time - last_analysis_time > analysis_interval:
                duygu, duygular = self.duygu_analiz_et(frame)
                
                if duygu in self.duygular:
                    # Console'da göster
                    print(f"\n🎯 Tespit Edilen Duygu: {self.duygular[duygu]['tr']} {self.duygular[duygu]['emoji']}")
                    print(f"📊 Güven: %{duygular[duygu]:.1f}")
                    
                    # ASCII art göster
                    self.ascii_art_goster(duygu)
                    
                    # Şaka söyle
                    if duygu in self.sakalar:
                        saka = random.choice(self.sakalar[duygu])
                        print(f"💬 {saka}")
                        
                        # Ses efekti (opsiyonel)
                        # self.ses_efekt_oyna(saka)
                
                last_analysis_time = current_time
            
            # Kamera görüntüsüne bilgi ekle
            cv2.putText(frame, "Duygu Analizi - 'q' ile cik", (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            
            cv2.putText(frame, "Ozgur'un AI Projesi", (10, frame.shape[0] - 10), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
            
            # Görüntüyü göster
            cv2.imshow('🎭 Duygu Analizi', frame)
            
            # Çıkış kontrolü
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        # Temizlik
        cap.release()
        cv2.destroyAllWindows()
        print("\n👋 Duygu analizi tamamlandı!")

def main():
    """Ana fonksiyon"""
    print("🤖 AI Tutorials - Duygu Analizi Projesi")
    print("=" * 50)
    print("📝 Bu proje yüz ifadelerinden duygu tespiti yapar.")
    print("🎯 7 farklı duygu: Mutlu, Üzgün, Öfkeli, Şaşkın, Korku, Tiksinti, Nötr")
    print("📹 Kameranız açılacak ve gerçek zamanlı analiz yapılacak.")
    print()
    
    input("⏳ Başlamak için Enter tuşuna basın...")
    
    try:
        analiz = DuyguAnalizi()
        analiz.kamera_baslat()
        
    except KeyboardInterrupt:
        print("\n⏹️ Program kullanıcı tarafından durduruldu.")
    except Exception as e:
        print(f"❌ Hata oluştu: {e}")
        print("💡 Gerekli kütüphanelerin yüklü olduğundan emin olun:")
        print("   pip install opencv-python deepface gtts numpy")

if __name__ == "__main__":
    main()