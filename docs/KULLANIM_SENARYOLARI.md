# Kullanim Senaryolari

Bu dokuman, sistemin gercek hayatta nasil kullanilabilecegini hikayeler uzerinden anlatmaktadir.

---

## Senaryo 1: E-Ticaret Deposu - "Mehmet Bey'in Hikayesi"

### Problem

Mehmet Bey, Istanbul'da orta olcekli bir e-ticaret sirketi isletiyor. 300 m2 buyuklugundeki deposunda gunluk ortalama 500 siparis hazirlaniyor. Ancak ciddi sorunlar yasiyordu:

**Sorun 1: Yurume Mesafesi**
- Calisanlar siparis hazirlarken depoda ortalama 2 km yuruyordu
- En cok satan urunler deponun en arka kosesindeydi
- Gunluk 8 saatlik mesaide 2 saat sadece yurumeye gidiyordu

**Sorun 2: Alan Israfi**
- Kutular rasgele istifleniyordu
- Deponun %40'i bos kaliyordu (erisilemez bosluklar)
- Yeni urun geldikce yer bulmak zorlasiyordu

**Sorun 3: Urun Hasari**
- Agir kutular hafif kutularin ustune konuyordu
- Ayda ortalama 50 urun hasar goruyordu
- Yillik 15.000 TL zarar

### Cozum

Mehmet Bey bu sistemi kullanmaya basladi:

**Adim 1: Urun Olcumu**
- Tum kutular IP kamera onunde olculdu
- Her kutunun boyutu, agirligi ve onceligi sisteme girildi
- En cok satan 50 urun: Oncelik 1 (Yuksek)
- Orta siklikta satan 150 urun: Oncelik 2 (Orta)
- Nadir satilan 300 urun: Oncelik 3 (Dusuk)

**Adim 2: Akilli Yerlestirme**
- Sistem depoyu uc bolgeye ayirdi
- On bolge (%20): En cok satan urunler (kapiya yakin)
- Orta bolge (%30): Orta siklikta satanlar
- Arka bolge (%50): Nadir satilan urunler

**Adim 3: Guvenli Istifleme**
- Agir kutular otomatik olarak alta
- Hafif kutular uste
- Her kutunun tasiyabilecegi maksimum yuk kontrolu

### Sonuclar (6 Ay Sonra)

| Metrik | Oncesi | Sonrasi | Iyilesme |
|--------|--------|---------|----------|
| Gunluk yurume mesafesi | 2 km | 0.6 km | %70 azalma |
| Siparis hazirlama suresi | 8 dk | 4.5 dk | %44 iyilesme |
| Depo doluluk orani | %60 | %85 | %42 artis |
| Aylik urun hasari | 50 adet | 5 adet | %90 azalma |
| Yillik tasarruf | - | - | 180.000 TL |

**Mehmet Bey'in Yorumu:**
> "Eskiden yeni urun geldikce 'nereye koysak' diye dusunurduk. Simdi sisteme giriyoruz, bize tam olarak nereye koyacagimizi gosteriyor. Ust uste koyma limiti bile belli. Calisanlar da cok memnun, artik kosmaca yok."

---

## Senaryo 2: Soguk Hava Deposu - "Ayse Hanim'in Hikayesi"

### Problem

Ayse Hanim, Antalya'da bir soguk hava deposu isletiyor. -18C'de tutulan dondurulmus gidalarla calisiyor. Ozel sorunlari vardi:

**Sorun 1: Enerji Maliyeti**
- Her kapi acilisinda sicak hava giriyordu
- Calisanlar urun aramak icin icerde uzun sure kaliyordu
- Elektrik faturasi ayda 45.000 TL

**Sorun 2: Urun Sirkulasyonu**
- Eski urunler arkada kaliyordu
- Son kullanma tarihi gecen urunler olusuyordu
- Yillik 50.000 TL fire

**Sorun 3: Calisan Sagligi**
- -18C'de uzun sure calisma
- Soguk yaralanmalari
- Yuksek personel devir orani

### Cozum

**Sistem Uyarlamasi:**
- Son kullanma tarihine gore oncelik belirlendi
- 7 gun icerisinde tukenmesi gerekenler: Oncelik 1 (Kapiya yakin)
- 7-30 gun arasi: Oncelik 2 (Orta bolge)
- 30+ gun: Oncelik 3 (Arka bolge)

**Sonuc:**
- Her gece sistem yeniden hesaplama yapti
- Yaklasan tarihli urunler otomatik one alindi
- Forklift operatorune yeni yerlesim plani gonderildi

### Sonuclar (1 Yil Sonra)

| Metrik | Oncesi | Sonrasi | Iyilesme |
|--------|--------|---------|----------|
| Aylik elektrik | 45.000 TL | 32.000 TL | %29 azalma |
| Yillik fire | 50.000 TL | 8.000 TL | %84 azalma |
| Icerde kalma suresi | 15 dk | 5 dk | %67 azalma |
| Soguk yaralanmasi | 12/yil | 2/yil | %83 azalma |
| Yillik tasarruf | - | - | 210.000 TL |

---

## Senaryo 3: Uretim Tesisi - "Ahmet Bey'in Hikayesi"

### Problem

Ahmet Bey, Bursa'da otomotiv yan sanayi icin parca ureten bir fabrikada uretim muduru. Uretim hatti icin malzeme beslemesi kritik oneme sahipti:

**Sorun: Hat Durus Suresi**
- Malzeme eksikligi nedeniyle hat duruyordu
- Dogru malzemeyi bulmak 10-15 dakika aliyordu
- Ayda ortalama 20 saat hat durusu
- Saat basi maliyet: 5.000 TL
- Aylik kayip: 100.000 TL

### Cozum

**Uretim Plani Entegrasyonu:**
- Bugunku uretimde kullanilacak parcalar: Oncelik 1 (Kapiya yakin)
- Yarin kullanilacak: Oncelik 2
- Haftalik plan: Oncelik 3

**Sabah Rutini:**
1. Uretim plani sisteme girildi
2. Gunluk ihtiyac listesi olusturuldu
3. Yeni yerlesim plani hesaplandi
4. Forklift operatoru 30 dakikada duzenlemeleri yapti

### Sonuclar

| Metrik | Oncesi | Sonrasi |
|--------|--------|---------|
| Malzeme arama suresi | 10-15 dk | 1-2 dk |
| Aylik hat durusu | 20 saat | 2 saat |
| Aylik kayip | 100.000 TL | 10.000 TL |

---

## Hangi Sektorler Kullanabilir?

| Sektor | Kullanim Alani |
|--------|----------------|
| **E-Ticaret** | Siparis hazirlama, stok yonetimi |
| **Gida** | Soguk depo, FIFO yonetimi |
| **Otomotiv** | Parca deposu, JIT uretim |
| **Lojistik** | Dagitim merkezi, cross-dock |
| **Perakende** | Market deposu, mevsimselbask stok |
| **Eczacilik** | Ilac deposu, son kullanma tarihi |

---

## Beklenen Sonuclar

Sistemi kullanan isletmeler genellikle su sonuclari elde etmektedir:

- **Alan Kullanimi:** %30-50 iyilesme
- **Yurume Mesafesi:** %50-70 azalma
- **Siparis Hazirlama:** %40-60 hizlanma
- **Urun Hasari:** %80-90 azalma
- **Yatirim Getirisi:** 3-6 ay icinde
