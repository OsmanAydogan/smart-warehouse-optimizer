# Otomatik Depo Yonetimi ve Hacim Olcum Sistemi

Bilgisayarli gorme (Computer Vision) ve 3D optimizasyon algoritmalari kullanarak kutularin boyutlarini otomatik olcen ve depoda en verimli sekilde yerlestiren akilli bir sistem.

---

## Ne Yapar?

Bu sistem iki temel is yapar:

### 1. Kutu Boyutlarini Otomatik Olcer
- IP kameradan canli goruntu alir
- ArUco isaretcileri ile kutunun gercek boyutlarini (cm) hesaplar
- Genislik, yukseklik ve derinligi otomatik kaydeder

### 2. Depoya En Verimli Sekilde Yerlestirir
- Kutulari oncelik sirasina gore gruplar
- Sik kullanilan urunleri kapiya yakin yerlestirir
- 3D gorunum ile sonuclari gosterir

---

## Sistem Nasil Calisir?

```
IP KAMERA --> BOYUT OLCUMU --> VERITABANI --> 3D OPTIMIZASYON --> DEPO SIMULASYONU
```

1. Kutu kameranin onune konur
2. Sistem otomatik olarak boyutlari olcer
3. Agirlik ve oncelik bilgisi girilir
4. Algoritmalar en iyi yerlestirme planini hesaplar
5. 3D gorunumde sonuc gosterilir

---

## Temel Ozellikler

| Ozellik | Aciklama |
|---------|----------|
| **Otomatik Olcum** | ArUco isaretci ile piksel-santim donusumu |
| **Akilli Siralama** | Oncelik, agirlik ve hacme gore siralama |
| **Pareto Prensibi** | Sik kullanilan urunler kapiya yakin |
| **Fiziksel Kurallar** | Agir kutular altta, hafifler ustte |
| **3D Gorsellestirme** | Three.js ile interaktif depo gorunumu |

---

## Hizli Baslangic

### Hacim Olcum Sistemi

```bash
cd volume-measurement/Main
pip install -r requirements.txt
python main.py
```

### Depo Optimizasyonu

```bash
cd algo-demos
# index.html dosyasini tarayicida acin
```

---

## Dokumantasyon

- [Kullanim Senaryolari](KULLANIM_SENARYOLARI.md) - Gercek hayat ornekleri
- [Ozellikler](OZELLIKLER.md) - Detayli ozellik listesi
- [Teknik Detaylar](TEKNIK_DETAYLAR.md) - Algoritma aciklamalari

---

Videolu Anlatım (Yotube): https://www.youtube.com/watch?v=Owz0DI5-DAw

## Teknolojiler

**Hacim Olcum:**
- Python 3.8+
- OpenCV (ArUco dedektoru)
- PyQt6 (Kullanici arayuzu)
- SQLite (Veritabani)

**Depo Optimizasyonu:**
- HTML5 / CSS3 / JavaScript
- Three.js (3D grafikleri)

---

