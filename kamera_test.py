#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
📹 KAMERA TESTİ - AI TUTORIALS
==============================
Basit kamera testi ve çalışma kontrolü

Author: Özgür
Date: 2025
"""

import cv2
import numpy as np
import time

def kamera_test():
    """Basit kamera testi"""
    print("🤖 AI Tutorials - Kamera Testi")
    print("=" * 40)
    print("📹 Kameranız açılıyor...")
    print("⌨️  Çıkmak için 'q' tuşuna basın")
    print("📸 Fotoğraf çekmek için 's' tuşuna basın")
    print()
    
    # Kamerayı başlat
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("❌ HATA: Kamera açılamadı!")
        print("💡 Çözüm önerileri:")
        print("   - Kameranızın bağlı olduğunu kontrol edin")
        print("   - Başka bir uygulamanın kamerayı kullanmadığını kontrol edin")
        print("   - Kamera izinlerini kontrol edin")
        return False
    
    print("✅ Kamera başarıyla açıldı!")
    print("🎥 Görüntü gösteriliyor...")
    
    frame_count = 0
    start_time = time.time()
    
    while True:
        # Frame oku
        ret, frame = cap.read()
        
        if not ret:
            print("❌ HATA: Kamera görüntüsü alınamadı!")
            break
        
        # Aynalama (selfie görünümü)
        frame = cv2.flip(frame, 1)
        
        # FPS hesapla
        frame_count += 1
        elapsed_time = time.time() - start_time
        fps = frame_count / elapsed_time if elapsed_time > 0 else 0
        
        # Bilgi metinleri ekle
        cv2.putText(frame, f"AI Tutorials - Kamera Testi", (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        cv2.putText(frame, f"FPS: {fps:.1f}", (10, 60), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)
        
        cv2.putText(frame, f"Cikis: 'q' | Foto: 's'", (10, frame.shape[0] - 20), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        cv2.putText(frame, f"Resolution: {frame.shape[1]}x{frame.shape[0]}", (10, 90), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1)
        
        # Çerçeve ekle
        cv2.rectangle(frame, (50, 50), (frame.shape[1]-50, frame.shape[0]-50), (0, 255, 0), 2)
        
        # Görüntüyü göster
        cv2.imshow('📹 AI Tutorials - Kamera Testi', frame)
        
        # Tuş kontrolü
        key = cv2.waitKey(1) & 0xFF
        
        if key == ord('q'):
            print("\n✅ Kamera testi başarıyla tamamlandı!")
            break
        elif key == ord('s'):
            # Fotoğraf kaydet
            filename = f"test_photo_{int(time.time())}.jpg"
            cv2.imwrite(filename, frame)
            print(f"📸 Fotoğraf kaydedildi: {filename}")
        elif key == ord(' '):  # Space tuşu
            print(f"📊 Anlık bilgiler: FPS={fps:.1f}, Çözünürlük={frame.shape[1]}x{frame.shape[0]}")
    
    # Temizlik
    cap.release()
    cv2.destroyAllWindows()
    
    print("\n🎉 BAŞARILI!")
    print("✅ Kameranız düzgün çalışıyor!")
    print("🚀 Artık AI projelerini çalıştırabilirsiniz!")
    
    return True

def sistem_bilgileri():
    """Sistem bilgilerini göser"""
    print("\n💻 SİSTEM BİLGİLERİ:")
    print(f"📦 OpenCV Versiyonu: {cv2.__version__}")
    print(f"🐍 Python ile OpenCV bağlantısı: ✅ Çalışıyor")
    
    # Mevcut kameraları listele
    print("\n📹 KAMERA KONTROLÜ:")
    camera_found = False
    for i in range(3):  # 0, 1, 2 numaralı kameraları kontrol et
        cap = cv2.VideoCapture(i)
        if cap.isOpened():
            print(f"✅ Kamera {i}: Mevcut")
            ret, frame = cap.read()
            if ret:
                h, w = frame.shape[:2]
                print(f"   📐 Çözünürlük: {w}x{h}")
            camera_found = True
            cap.release()
        else:
            print(f"❌ Kamera {i}: Mevcut değil")
    
    if not camera_found:
        print("⚠️  Hiçbir kamera bulunamadı!")
        return False
    
    return True

def main():
    """Ana fonksiyon"""
    print("🤖 AI TUTORIALS - KAMERA TEST SİSTEMİ")
    print("=" * 50)
    print("📋 Bu program kameranızın düzgün çalışıp çalışmadığını test eder.")
    print("🎯 AI projeleriniz için kamera uyumluluğunu kontrol eder.")
    print()
    
    # Sistem bilgilerini göster
    if not sistem_bilgileri():
        print("\n❌ Sistem uyumsuzluk tespit edildi!")
        return
    
    print("\n" + "="*50)
    input("⏳ Kamera testini başlatmak için Enter tuşuna basın...")
    
    try:
        success = kamera_test()
        
        if success:
            print("\n🎉 TEST SONUCU: BAŞARILI! ✅")
            print("\n🚀 ŞİMDİ DENEYEBİLECEĞİNİZ AI PROJELERİ:")
            print("   📁 python yuz_duygu_analiz.py    # Duygu analizi")
            print("   📁 python etnik_analiz.py        # Etnik köken tespiti")
            print("   📁 python estetik_analiz.py      # K-pop güzellik analizi")
        else:
            print("\n⚠️  TEST SONUCU: SORUN VAR!")
            
    except KeyboardInterrupt:
        print("\n⏹️ Test kullanıcı tarafından durduruldu.")
    except Exception as e:
        print(f"\n❌ HATA: {e}")
        print("\n💡 ÇÖZÜM ÖNERİLERİ:")
        print("   1. Kameranızın bağlı olduğunu kontrol edin")
        print("   2. Kamera sürücülerini güncelleyin")
        print("   3. Antivirus/güvenlik yazılımını kontrol edin")
        print("   4. Başka uygulamaları kapatın")

if __name__ == "__main__":
    main()