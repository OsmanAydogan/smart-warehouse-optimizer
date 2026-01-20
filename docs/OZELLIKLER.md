# Sistem Ozellikleri

Bu dokuman, sistemin sundufu tum ozellikleri aciklamaktadir.

---

## 1. Hacim Olcum Sistemi

### Otomatik Boyut Tespiti

Sistem, IP kamera araciligiyla kutularin boyutlarini otomatik olarak olcer:

- **ArUco Isaretci:** 4x4 cm standart referans isaretcisi
- **Piksel-Santim Donusumu:** Isaretci boyutundan otomatik hesaplama
- **Coklu Gorus:** On ve yan gorunumden olcum

### Olculen Degerler

| Deger | Aciklama |
|-------|----------|
| Genislik | Kutunun eni (cm) |
| Yukseklik | Kutunun boyu (cm) |
| Derinlik | Kutunun uzunlugu (cm) |
| Hacim | Otomatik hesaplanan hacim (cm3) |

### Ek Bilgi Girisi

Olcum sonrasinda kullanici su bilgileri girebilir:

- Agirlik (kg)
- Kirilganlik seviyesi (1-5)
- Oncelik seviyesi (1: Acil, 2: Normal, 3: Gec)
- Maksimum ust agirlik (ustune konabilecek max yuk)
- Dondurme izni (kutu dondurulubilir mi?)
- Etiket bilgisi

---

## 2. Kutu Siniflandirma

### Oncelik Gruplari

Kutular uc gruba ayrilir:

| Oncelik | Aciklama | Depo Konumu |
|---------|----------|-------------|
| 1 (Yuksek) | Sik erisilenler | Kapiya yakin (%20 alan) |
| 2 (Orta) | Normal erisim | Orta bolge (%30 alan) |
| 3 (Dusuk) | Nadir erisilenler | Arka bolge (%50 alan) |

### Siralama Kriterleri

Her grup icinde kutular su siraya gore dizilir:

1. **Yuk Kapasitesi:** Cok tasiyan kutular once
2. **Hacim:** Buyuk kutular once
3. **Agirlik:** Agir kutular once

Bu siralama sayesinde agir ve dayanikli kutular alta, hafif kutular uste yerlesir.

---

## 3. Yerlestirme Algoritmasi

### Pareto Prensibi (80/20 Kurali)

Sistem, Pareto prensibini uygular:
- Urunlerin %20'si toplam erisimlerin %80'ini olusturur
- Bu urunler kapiya en yakin yere yerlestirilir
- Isci yurume mesafesi minimize edilir

### EMS (Empty Maximal Spaces)

Bos alanlari takip eden akilli algoritma:
- Her kutu yerlestikten sonra kalan bos alanlar hesaplanir
- Yeni kutular uygun bos alanlara yerlestirilir
- Alan kullanimi maksimize edilir

### Fiziksel Kisit Kontrolleri

Sistem su kontrolleri otomatik yapar:

| Kontrol | Aciklama |
|---------|----------|
| **Sinir Kontrolu** | Kutu deponun disina tasmaz |
| **Cakisma Kontrolu** | Kutular birbirinin icine girmez |
| **Stabilite Kontrolu** | Havada kalan kutu olmaz |
| **Yuk Kontrolu** | Alt kutu ustundekiyi tasiyabilir |

### Kutu Rotasyonlari

Her kutu 6 farkli sekilde dondurulerek denenebilir:
- Orijinal konum
- 90 derece X ekseni
- 90 derece Y ekseni
- Kombinasyonlar

Sistem, en verimli rotasyonu otomatik secer.

---

## 4. 3D Gorsellestirme

### Interaktif Depo Gorunumu

Three.js tabanli 3D gorsellestirme:

| Ozellik | Aciklama |
|---------|----------|
| **Depo Cercevesi** | Beyaz kenarlarla gosterim |
| **Zemin Izgarasi** | Konum referansi |
| **Kapi Gosterimi** | Yesil renkte |
| **Bolge Renkleri** | Kirmizi/Turuncu/Mavi |

### Kontroller

- **Mouse Surukleme:** Sahneyi dondur
- **Mouse Tekerlegi:** Yaklas/Uzaklas
- **Ctrl + Surukleme:** Sahneyi kaydir
- **Wireframe Butonu:** Kafes gorunumu

### Kutu Bilgileri

Her kutunun ustunde:
- Kutu ID'si
- Boyut bilgileri (genislik x uzunluk x yukseklik)

---

## 5. Adim Adim Simulasyon

Kutularin nasil yerlestirildigi adim adim gosterilebilir:

- **Ileri/Geri Adim:** Her adimda bir kutu
- **Otomatik Oynatma:** Belirlenen hizda animasyon
- **Hiz Ayari:** 0.2 - 2 saniye arasi
- **Kutu Bilgisi:** Aktif kutunun detaylari
- **Boyut Cizgileri:** Secili kutunun boyutlari

---

## 6. Veri Formatlari

### Depo Verisi (CSV)

```csv
DepoAdi,Genislik,Yukseklik,Uzunluk
AnaDepo,300,200,400
```

### Kutu Verisi (CSV)

```csv
KutuID,Genislik,Uzunluk,Yukseklik,Agirlik,Oncelik,MaxUst
K001,50,40,30,10,1,100
K002,60,50,40,15,2,120
```

---

## 7. Teknik Ozellikler

### Performans

| Metrik | Deger |
|--------|-------|
| Maksimum kutu sayisi | ~500 |
| 3D render | 60 FPS |
| Hesaplama suresi | <1 saniye (100 kutu) |

### Desteklenen Tarayicilar

- Google Chrome (onerilen)
- Mozilla Firefox
- Microsoft Edge
- Safari

---

## 8. Cikti Raporlari

Sistem su raporlari olusturur:

- **Hacim Verimliligi:** Kullanilan alan yuzdesi
- **Yerlesen Kutu Sayisi:** Basarili yerleştirme sayisi
- **Yerlesemeyen Kutular:** Yer bulunamayan kutular
- **Pozisyon Raporu:** Her kutunun X, Y, Z koordinatlari
- **3D Gorsel Rapor:** Farkli acilardan gorunumler
