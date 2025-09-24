#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🌍 ETNİK KÖKEN ANALİZİ PROJESİ
==============================
Yüz özelliklerinden etnik köken tahmini yapan AI projesi.

Özellikler:
- 6 farklı etnik grup tespiti
- Kültürel bilgi paylaşımı  
- Çoklu dil selamlama
- Saygılı ve eğitici yaklaşım

Gereksinimler:
- opencv-python
- deepface
- gtts
- numpy

Kullanım:
    python etnik_analiz.py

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

class EtnikAnaliz:
    def __init__(self):
        """Etnik Analiz sınıfını başlat"""
        self.etnik_gruplar = {
            'asian': {
                'tr': 'Asya',
                'emoji': '🏯',
                'selamlar': ['Konnichiwa (Japonca)', 'Ni hao (Çince)', 'Annyeong (Korece)'],
                'kultur': 'Zengin tarih, sanat ve felsefe geleneği',
                'renk': (0, 255, 255)
            },
            'white': {
                'tr': 'Avrupa',
                'emoji': '🏰',
                'selamlar': ['Hello (İngilizce)', 'Bonjour (Fransızca)', 'Hola (İspanyolca)'],
                'kultur': 'Çeşitli kültürler ve sanat akımları',
                'renk': (255, 255, 0)
            },
            'middle eastern': {
                'tr': 'Orta Doğu',
                'emoji': '🕌',
                'selamlar': ['Merhaba (Türkçe)', 'Ahlan wa sahlan (Arapça)', 'Salam (Farsça)'],
                'kultur': 'Kadim medeniyetler ve kültür merkezi',
                'renk': (0, 255, 0)
            },
            'indian': {
                'tr': 'Hint',
                'emoji': '🛕',
                'selamlar': ['Namaste (Hintçe)', 'Vanakkam (Tamil)', 'Sat Sri Akal (Punjabi)'],
                'kultur': 'Renkli festivaller ve manevi gelenekler',
                'renk': (255, 0, 255)
            },
            'black': {
                'tr': 'Afrika',
                'emoji': '🌍',
                'selamlar': ['Sawubona (Zulu)', 'Habari (Swahili)', 'Salam (Hausa)'],
                'kultur': 'Müzik, dans ve oral gelenek zengini',
                'renk': (128, 0, 255)
            },
            'latino hispanic': {
                'tr': 'Latin Amerika',
                'emoji': '🌮',
                'selamlar': ['Hola (İspanyolca)', 'Olá (Portekizce)', '¡Qué tal!'],
                'kultur': 'Canlı müzik, dans ve sanat kültürü',
                'renk': (0, 128, 255)
            }
        }
        
        self.kulturel_bilgiler = [
            "🌍 Dünya'da 195 ülke ve binlerce kültür var!",
            "🎨 Her kültürün kendine özgü sanat ve müzik tarzı vardır.",
            "🍽️ Yemek kültürleri coğrafya ve tarihten etkilenir.",
            "🎭 Geleneksel kıyafetler kültürel kimliğin önemli parçasıdır.",
            "📚 Dil çeşitliliği insanlığın en büyük zenginliklerinden biridir."
        ]
        
        print("🌍 Etnik Köken Analizi Başlatılıyor...")
        print("⚠️  Bu analiz eğlence amaçlıdır ve %100 doğru değildir.")
        print("🤝 Tüm etnik kökenlere saygı duyarız.")
        print("=" * 60)
    
    def ascii_art_goster(self, etnik_grup):
        """ASCII art göster"""
        if etnik_grup in self.etnik_gruplar:
            grup_info = self.etnik_gruplar[etnik_grup]
            print(f"""
    {grup_info['emoji']} {grup_info['tr'].upper()} {grup_info['emoji']}
    ═══════════════════════════
    🗣️  Selamlar: {', '.join(grup_info['selamlar'][:2])}
    🎭 Kültür: {grup_info['kultur']}
    {grup_info['emoji']} ═══════════════════════════ {grup_info['emoji']}
            """)
    
    def kulturel_bilgi_paylas(self):
        """Rastgele kültürel bilgi paylaş"""
        bilgi = random.choice(self.kulturel_bilgiler)
        print(f"\n💡 Kültürel Bilgi: {bilgi}")
    
    def ses_efekt_oyna(self, metin):
        """Metni sesli okut"""
        try:
            tts = gTTS(text=metin, lang='tr', slow=False)
            
            with tempfile.NamedTemporaryFile(delete=False, suffix='.mp3') as tmp_file:
                tts.save(tmp_file.name)
                
                if platform.system() == "Windows":
                    os.system(f"start {tmp_file.name}")
                elif platform.system() == "Darwin":
                    os.system(f"afplay {tmp_file.name}")
                else:
                    os.system(f"mpg123 {tmp_file.name}")
                
                time.sleep(3)
                try:
                    os.unlink(tmp_file.name)
                except:
                    pass
                    
        except Exception as e:
            print(f"Ses efekti çalınamadı: {e}")
    
    def etnik_analiz_et(self, frame):
        """Etnik köken analizi yap"""
        try:
            result = DeepFace.analyze(
                frame, 
                actions=['race'], 
                enforce_detection=False
            )
            
            if isinstance(result, list):
                result = result[0]
            
            races = result['race']
            dominant_race = result['dominant_race']
            
            return dominant_race, races
            
        except Exception as e:
            print(f"Etnik analiz hatası: {e}")
            return 'asian', {'asian': 50, 'white': 50}
    
    def kamera_baslat(self):
        """Ana kamera döngüsü"""
        print("📹 Kamera başlatılıyor...")
        print("💡 Bu analiz sadece eğlence amaçlıdır!")
        print("Çıkmak için 'q' tuşuna basın")
        
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            print("❌ Kamera açılamadı!")
            return
        
        last_analysis_time = 0
        analysis_interval = 3  # 3 saniyede bir analiz
        
        while True:
            ret, frame = cap.read()
            if not ret:
                print("❌ Kamera görüntüsü alınamadı!")
                break
            
            frame = cv2.flip(frame, 1)
            current_time = time.time()
            
            if current_time - last_analysis_time > analysis_interval:
                etnik_grup, etnik_oranlar = self.etnik_analiz_et(frame)
                
                if etnik_grup in self.etnik_gruplar:
                    grup_info = self.etnik_gruplar[etnik_grup]
                    
                    print(f"\n🎯 Tespit Edilen Köken: {grup_info['tr']} {grup_info['emoji']}")
                    print(f"📊 Güven: %{etnik_oranlar[etnik_grup]:.1f}")
                    
                    # ASCII art göster
                    self.ascii_art_goster(etnik_grup)
                    
                    # Selamlama
                    selam = random.choice(grup_info['selamlar'])
                    print(f"👋 {selam}")
                    
                    # Kültürel bilgi paylaş
                    self.kulturel_bilgi_paylas()
                    
                    print("\n" + "="*50)
                
                last_analysis_time = current_time
            
            # Kamera görüntüsüne bilgi ekle
            cv2.putText(frame, "Etnik Koeken Analizi - 'q' ile cik", (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            
            cv2.putText(frame, "Egitim amacli - %100 dogru degil", (10, 60), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1)
            
            cv2.putText(frame, "Ozgur'un AI Projesi", (10, frame.shape[0] - 10), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
            
            cv2.imshow('🌍 Etnik Koeken Analizi', frame)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        cap.release()
        cv2.destroyAllWindows()
        print("\n👋 Etnik köken analizi tamamlandı!")
        print("🤝 Tüm kültürlere saygıyla...")

def main():
    """Ana fonksiyon"""
    print("🤖 AI Tutorials - Etnik Köken Analizi Projesi")
    print("=" * 60)
    print("📝 Bu proje yüz özelliklerinden etnik köken tahmini yapar.")
    print("⚠️  Bu sadece eğlence amaçlıdır ve bilimsel değildir.")
    print("🌍 6 ana grup: Asya, Avrupa, Orta Doğu, Hint, Afrika, Latin Amerika")
    print("🤝 Tüm etnik kökenlere eşit saygı duyuyoruz.")
    print("📹 Kameranız açılacak ve analiz yapılacak.")
    print()
    
    input("⏳ Başlamak için Enter tuşuna basın...")
    
    try:
        analiz = EtnikAnaliz()
        analiz.kamera_baslat()
        
    except KeyboardInterrupt:
        print("\n⏹️ Program kullanıcı tarafından durduruldu.")
    except Exception as e:
        print(f"❌ Hata oluştu: {e}")
        print("💡 Gerekli kütüphanelerin yüklü olduğundan emin olun:")
        print("   pip install opencv-python deepface gtts numpy")

if __name__ == "__main__":
    main()