#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
💄 KORE GÜZELLİK STANDARDI ANALİZİ PROJESİ
==========================================
K-pop güzellik standartlarına göre yüz analizi yapan AI projesi.

Özellikler:
- Kore güzellik kriterlerine göre puanlama
- K-pop terminolojisi
- Kültürel estetik bilgileri
- Güzellik ipuçları

Gereksinimler:
- opencv-python
- deepface
- gtts
- numpy

Kullanım:
    python estetik_analiz.py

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

class KoreEstetikAnaliz:
    def __init__(self):
        """Kore Estetik Analiz sınıfını başlat"""
        self.kpop_terminoloji = {
            'visual': 'Görsel üye - grubun en güzel üyesi',
            'aegyo': 'Sevimli, çocuksu davranış',
            'ulzzang': 'En güzel yüz - internet fenomenleri',
            'kkonminam': 'Çiçek erkek - feminen güzellikte erkek',
            'charisma': 'Karizmatik çekicilik',
            'cute': 'Sevimli, tatlı tip',
            'sexy': 'Seksi, çekici tip'
        }
        
        self.guzellik_kriterleri = {
            'yuz_sekli': [
                'V-şekli yüz (en ideal)',
                'Oval yüz (klasik güzel)',
                'Yuvarlak yüz (sevimli)',
                'Kare yüz (güçlü karakter)'
            ],
            'ten_rengi': [
                'Porselensi beyaz ten (ideal)',
                'Açık ton (popüler)',
                'Orta ton (doğal)',
                'Esmer ton (egzotik)'
            ],
            'goz_sekli': [
                'Çift kapak (double eyelid)',
                'Büyük gözler',
                'Badem gözler',
                'Kedi gözü şekli'
            ]
        }
        
        self.kpop_ipuclari = [
            "💄 Glass skin (cam ten) için çok katmanlı cilt bakımı",
            "👁️ Aegyo sal (alt göz çizgisi) sevimli görünüm için popüler",
            "💋 Gradient dudak makyajı (degrade dudak) trendi",
            "👑 Straight eyebrow (düz kaş) daha genç görünüm verir",
            "✨ Highlighter ile parlak ten görünümü",
            "🎀 Blush (allık) ile taze, canlı görünüm"
        ]
        
        self.kpop_idolleri = [
            "IU - doğal güzellik ikonu",
            "Suzy - ulzzang kraliçesi", 
            "Yoona (SNSD) - visual prensesi",
            "Tzuyu (TWICE) - eksotik güzellik",
            "Jin (BTS) - worldwide handsome",
            "Cha Eunwoo - flower boy ideal tipi"
        ]
        
        print("💄 Kore Güzellik Standardı Analizi Başlatılıyor...")
        print("🇰🇷 K-pop güzellik kriterlerine göre analiz yapılacak")
        print("✨ Bu eğlence amaçlıdır, herkes güzeldir!")
        print("=" * 60)
    
    def ascii_art_goster(self, puan):
        """Puan bazlı ASCII art göster"""
        if puan >= 90:
            print("""
    👑 VISUAL IDOL LEVEL! 👑
    ═══════════════════════
         ✨ ⭐ ✨
        💎 PERFECT 💎
       ✨ STUNNING ✨
    ═══════════════════════
            """)
        elif puan >= 80:
            print("""
    🌟 ULZZANG LEVEL! 🌟
    ═════════════════════
        💖 GORGEOUS 💖
       ✨ BEAUTIFUL ✨
    ═════════════════════
            """)
        elif puan >= 70:
            print("""
    🌸 AEGYO LEVEL! 🌸
    ═══════════════════
       💕 CUTE 💕
      ✨ LOVELY ✨
    ═══════════════════
            """)
        else:
            print("""
    🌺 NATURAL BEAUTY! 🌺
    ════════════════════
        💝 UNIQUE 💝
       ✨ SPECIAL ✨
    ════════════════════
            """)
    
    def kpop_ipucu_ver(self):
        """K-pop güzellik ipucu ver"""
        ipucu = random.choice(self.kpop_ipuclari)
        print(f"\n💡 K-pop Beauty Tip: {ipucu}")
    
    def idol_referansi_ver(self):
        """Rastgele K-pop idol referansı ver"""
        idol = random.choice(self.kpop_idolleri)
        print(f"🌟 Idol Referansı: {idol}")
    
    def guzellik_puanla(self, frame):
        """Güzellik puanlaması yap (simüle edilmiş)"""
        try:
            # DeepFace ile yaş ve cinsiyet analizi
            result = DeepFace.analyze(
                frame, 
                actions=['age', 'gender'], 
                enforce_detection=False
            )
            
            if isinstance(result, list):
                result = result[0]
            
            # Basit puanlama algoritması (simüle edilmiş)
            base_score = random.randint(60, 95)
            
            # Yaş faktörü (K-pop genç görünümü tercih eder)
            age = result.get('age', 25)
            if age < 30:
                age_bonus = 10
            elif age < 40:
                age_bonus = 5
            else:
                age_bonus = 0
            
            final_score = min(100, base_score + age_bonus)
            
            return final_score, result
            
        except Exception as e:
            print(f"Analiz hatası: {e}")
            return random.randint(70, 90), {'age': 25, 'gender': {'Woman': 60, 'Man': 40}}
    
    def kamera_baslat(self):
        """Ana kamera döngüsü"""
        print("📹 Kamera başlatılıyor...")
        print("💄 K-pop güzellik kriterlerine göre analiz yapılacak!")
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
                puan, analiz_sonucu = self.guzellik_puanla(frame)
                
                print(f"\n🎯 K-pop Güzellik Puanı: {puan}/100")
                
                # Kategori belirleme
                if puan >= 90:
                    kategori = "VISUAL IDOL"
                    emoji = "👑"
                elif puan >= 80:
                    kategori = "ULZZANG"
                    emoji = "🌟"
                elif puan >= 70:
                    kategori = "AEGYO"
                    emoji = "🌸"
                else:
                    kategori = "NATURAL BEAUTY"
                    emoji = "🌺"
                
                print(f"📊 Kategori: {emoji} {kategori} {emoji}")
                
                # ASCII art göster
                self.ascii_art_goster(puan)
                
                # K-pop terminolojisi açıkla
                if puan >= 85:
                    term = random.choice(list(self.kpop_terminoloji.keys()))
                    print(f"📚 K-pop Term: {term} - {self.kpop_terminoloji[term]}")
                
                # İpucu ve referans ver
                self.kpop_ipucu_ver()
                self.idol_referansi_ver()
                
                print("\n" + "="*60)
                
                last_analysis_time = current_time
            
            # Kamera görüntüsüne bilgi ekle
            cv2.putText(frame, "K-pop Guzellik Analizi - 'q' ile cik", (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            
            cv2.putText(frame, "Eglence amacli - Herkes guzeldir!", (10, 60), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 192, 203), 1)
            
            cv2.putText(frame, "Ozgur'un AI Projesi", (10, frame.shape[0] - 10), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
            
            cv2.imshow('💄 K-pop Guzellik Analizi', frame)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        cap.release()
        cv2.destroyAllWindows()
        print("\n👋 K-pop güzellik analizi tamamlandı!")
        print("✨ Remember: Beauty comes in all forms! 💖")

def main():
    """Ana fonksiyon"""
    print("🤖 AI Tutorials - Kore Güzellik Standardı Analizi")
    print("=" * 60)
    print("📝 Bu proje K-pop güzellik kriterlerine göre analiz yapar.")
    print("⚠️  Bu sadece eğlence amaçlıdır!")
    print("💖 Herkesin kendine özgü güzelliği vardır.")
    print("🇰🇷 K-pop kültürü ve terminolojisi ile tanışın.")
    print("📹 Kameranız açılacak ve analiz yapılacak.")
    print()
    
    input("⏳ Başlamak için Enter tuşuna basın...")
    
    try:
        analiz = KoreEstetikAnaliz()
        analiz.kamera_baslat()
        
    except KeyboardInterrupt:
        print("\n⏹️ Program kullanıcı tarafından durduruldu.")
    except Exception as e:
        print(f"❌ Hata oluştu: {e}")
        print("💡 Gerekli kütüphanelerin yüklü olduğundan emin olun:")
        print("   pip install opencv-python deepface gtts numpy")

if __name__ == "__main__":
    main()