# Teknik Detaylar

Bu dokuman, sistemin teknik yapisi hakkinda ozet bilgi vermektedir.

---

## Sistem Mimarisi

```
+-------------------+       +-------------------+       +----------------------+
|   IP KAMERA       | ----> | HACIM OLCUM       | ----> | SQLITE VERITABANI    |
| (Video Stream)    |       | (Python/OpenCV)   |       | (box_measurements.db)|
+-------------------+       +-------------------+       +----------------------+
                                                                  |
                                                                  | CSV Export
                                                                  v
+-------------------+       +-------------------+       +----------------------+
|   3D DEPO         | <---- | YERLESTIRME       | <---- | WEB ARAYUZU          |
|   SIMULASYONU     |       | ALGORITMASI       |       | (HTML/JS/Three.js)   |
| (Three.js)        |       | (EMS + Pareto)    |       |                      |
+-------------------+       +-------------------+       +----------------------+
```

---

## Dosya Yapisi

```
ware-house/
|
+-- volume-measurement/          # Hacim Olcum Sistemi
|   +-- Main/
|   |   +-- src/
|   |   |   +-- core/
|   |   |   |   +-- measure_object_size.py
|   |   |   |   +-- object_detector.py
|   |   |   +-- database/
|   |   |   |   +-- database.py
|   |   |   +-- ui/
|   |   |       +-- box_form.py
|   |   +-- requirements.txt
|   +-- aruco_ureteci/
|       +-- create_aruco.py
|
+-- algo-demos/                  # Depo Optimizasyonu
|   +-- index.html
|   +-- simulation.html
|   +-- css/styles.css
|   +-- js/
|       +-- main.js
|       +-- simulation.js
|
+-- docs/                        # Dokumantasyon
|   +-- README.md
|   +-- KULLANIM_SENARYOLARI.md
|   +-- OZELLIKLER.md
|   +-- TEKNIK_DETAYLAR.md
|
+-- ornek-veriler/               # Ornek CSV Dosyalari
```

---

## Bagimliliklar

### Hacim Olcum (Python)

```
opencv-contrib-python>=4.8.0  # Goruntu isleme + ArUco
numpy>=1.24.0                 # Matematik islemleri
PyQt6>=6.5.0                  # GUI arayuzu
```

### Depo Optimizasyonu (Web)

```
Three.js r128                 # 3D grafikleri (CDN'den yuklenir)
HTML5/CSS3/JavaScript         # Web teknolojileri
```

---

## ArUco ile Olcum Yontemi

### ArUco Nedir?

ArUco, bilinen boyutlarda siyah-beyaz kare isaretcilerdir. Sistem bu isaretciyi kullanarak:

1. Gercek boyutu bilinen isaretciyi tespit eder
2. Piksel cinsinden boyutunu olcer
3. Piksel/cm oranini hesaplar
4. Bu oranda kutuyu olcer

### Olcum Adimalari

```
1. ArUco Tespiti
   - 6x6 matris, 250 farkli isaretci desteklenir
   - 4 cm fiziksel boyut (standart)

2. Kutu Tespiti
   - Gaussian bulaniklastirma
   - Canny kenar tespiti
   - Kontur bulma ve filtreleme

3. Boyut Hesaplama
   - On gorunumden: Genislik ve Yukseklik
   - Yan gorunumden: Derinlik
```

---

## EMS Algoritmasi

### EMS Nedir?

EMS (Empty Maximal Spaces), 3D alan paketleme problemlerinde kullanilan bir tekniktir. Deponun bos alanlarini "maksimum boyutlu dikdortgen prizmalari" olarak temsil eder.

### Calisma Mantigi

1. Baslangicta deponun tamami bir EMS'dir
2. Bir kutu yerlestirildikten sonra kalan alan hesaplanir
3. Yeni kutular icin uygun EMS'ler arasinda en iyisi secilir
4. Secim kriterleri:
   - En dusuk Z (zemine yakin)
   - En dusuk Y (kapiya yakin)
   - En dusuk X (sol kenara yakin)

---

## Pareto Prensibi Uygulamasi

Pareto Prensibi (80/20 Kurali):
- Urunlerin %20'si toplam erisimlerin %80'ini olusturur

Depo bolumleme:
- **Dusuk Oncelik:** Deponun %50'si (arka kisim)
- **Orta Oncelik:** Deponun %30'u (orta bolge)
- **Yuksek Oncelik:** Deponun %20'si (kapiya yakin)

---

## Three.js 3D Gorsellestirme

### Sahne Elemanlari

| Eleman | Aciklama |
|--------|----------|
| Perspektif Kamera | 75 derece gorus acisi |
| Ortam Isigi | Genel aydinlatma |
| Yonlu Isik | Golge efekti |
| BoxGeometry | Kutu sekilleri |
| EdgesGeometry | Kenar cizgileri |

### Koordinat Sistemi

- X ekseni: Depo genisligi
- Y ekseni: Depo yuksekligi (Three.js'de Y yukari)
- Z ekseni: Depo uzunlugu

---

## Performans Bilgileri

| Senaryo | Kutu Sayisi | Hesaplama Suresi |
|---------|-------------|------------------|
| Kucuk Depo | 50 kutu | <0.5 saniye |
| Orta Depo | 100 kutu | <1 saniye |
| Buyuk Depo | 300 kutu | 2-3 saniye |
| Cok Buyuk | 500 kutu | 5-8 saniye |

---

## Bilinen Limitasyonlar

1. **Tek Depo:** Ayni anda tek depo desteklenir
2. **Dikdortgen Kutular:** Sadece dikdortgen prizma sekli
3. **Tarayici Performansi:** 500+ kutu icin guclu GPU gerekebilir
4. **Cevrimdisi Calisma:** Sunucu baglantisi yok
