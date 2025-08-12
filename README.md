# Yüz Tanıma Projesi

Bu proje, OpenCV ve face_recognition kütüphaneleri kullanarak gerçek zamanlı yüz tanıma sistemi geliştirmeyi amaçlamaktadır. Kullanıcıların yüzlerini kaydedip, daha sonra kameradan algılanan yüzlerle karşılaştırarak tanıma yapmaktadır.

## Özellikler

- Yeni yüz kaydetme ve yüz verilerini `.pkl` dosyası olarak saklama
- Kamera üzerinden gerçek zamanlı yüz algılama ve tanıma
- Tanınan yüzleri ekranda isimleri ile gösterme
- Tkinter arayüzü ile kullanıcı dostu kayıt 

## Kullanılan Teknolojiler ve Modeller

- Python 3.x
- OpenCV: Görüntü yakalama ve işleme
- face_recognition (dlib tabanlı): Yüz algılama ve yüz özellikleri çıkarma
- Pickle: Yüz encoding verilerini dosyada saklama
- Tkinter: Basit grafik kullanıcı arayüzü

## Kullanılan Veri Seti

Proje kendi kamera verisi ile çalışmakta olup, kullanıcıların yüzleri canlı olarak yakalanmakta ve kayıt edilmektedir. Dışarıdan hazır bir veri seti kullanılmamaktadır.

## Çalışma Prensibi

1. Kullanıcı yüzünü kaydeder; sistem yüz encoding değerini `.pkl` dosyası olarak depolar.
2. Sistem kameradan aldığı canlı görüntüde yüzleri algılar.
3. Algılanan yüz encoding'leri kayıtlı yüz encoding'leriyle karşılaştırılır.
4. En yakın eşleşme bulunursa, ekran üzerinde isim gösterilir; yoksa "BİLİNMEYEN" olarak etiketlenir.


