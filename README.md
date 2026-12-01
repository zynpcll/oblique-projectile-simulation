[README.md](https://github.com/user-attachments/files/35693857/README.md)
# 🎯 Eğik Atış Simülatörü

Lise fiziği düzeyinde, Python ile yazılmış bir **eğik atış hesaplayıcı ve grafik çizici**.
Atış hızını, açısını ve başlangıç yüksekliğini gir; menzil, uçuş süresi ve maksimum yüksekliği hesaplasın, yörüngeyi çizsin.

![Örnek yörünge](ornek_yorunge.png)

## Özellikler

- Menzil, uçuş süresi, çıkış süresi, maksimum yükseklik ve çarpma hızı hesabı
- **Hava direnci** seçeneği (sayısal simülasyon) ve ideal durumla karşılaştırma
- **Farklı gök cisimlerinde** atış: Dünya, Ay, Mars, Jüpiter
- Farklı açıları tek grafikte karşılaştırma ve en uzak menzili veren açıyı bulma
- Zirve ve düşme noktası işaretli grafik
- Grafiği ekranda gösterme ya da PNG olarak kaydetme

## Kurulum

Python 3.8 veya üzeri gerekir.

```bash
git clone https://github.com/KULLANICI_ADIN/egik-atis-simulatoru.git
cd egik-atis-simulatoru
pip install -r requirements.txt
```

## Kullanım

```bash
# Temel kullanım: 20 m/s hızla 45° açıyla atış
python egik_atis.py --v0 20 --aci 45

# 10 m yüksekten atış
python egik_atis.py --v0 20 --aci 30 --h0 10

# Hava direnciyle
python egik_atis.py --v0 20 --aci 45 --direnc 0.01

# Ay'da atış
python egik_atis.py --v0 20 --aci 45 --gezegen ay

# Farklı açıları karşılaştır
python egik_atis.py --v0 20 --karsilastir

# Grafiği dosyaya kaydet
python egik_atis.py --v0 20 --aci 45 --kaydet yorunge.png
```

### Parametreler

| Parametre | Açıklama | Varsayılan |
|-----------|----------|-----------|
| `--v0` | İlk hız (m/s) | 20 |
| `--aci` | Atış açısı (derece, 0-90 arası) | 45 |
| `--h0` | Başlangıç yüksekliği (m) | 0 |
| `--gezegen` | `dunya`, `ay`, `mars`, `jupiter` | `dunya` |
| `--direnc` | Hava direnci katsayısı k (1/m); 0 = direnç yok | 0 |
| `--karsilastir` | 15°, 30°, 45°, 60°, 75° açılarını karşılaştırır | kapalı |
| `--kaydet` | Grafiği verilen dosya adına kaydeder | ekranda göster |

## Örnek çıktı

```
E�İK ATIŞ SONUÇLARI
Ortam              : dunya (g = 9.81 m/s²)
İlk hız            : 20.00 m/s
Atış açısı         : 45.0 derece
...
  Menzil             : 40.77 m
```

![Açı karşılaştırması](karsilastirma.png)

## Kullanılan fizik

Hava direnci yokken hareket iki bağımsız harekete ayrılır:

- **Yatay:** sabit hızlı hareket → `x = v₀·cos(α)·t`
- **Düşey:** sabit ivmeli hareket → `y = h₀ + v₀·sin(α)·t − ½·g·t²`

Buradan:

- Çıkış süresi: `t = v₀·sin(α) / g`
- Maksimum yükseklik: `h = h₀ + (v₀·sin(α))² / (2g)`
- Uçuş süresi: `h₀ + v₀·sin(α)·t − ½·g·t² = 0` denkleminin pozitif kökü
- Menzil: `R = v₀·cos(α) · uçuş süresi`

Başlangıç yüksekliği 0 iken en uzak menzil **45°** açıyla elde edilir. `h₀ > 0` ise en uzak menzil açısı 45°'den küçüktür.

**Hava direnci:** `--direnc` verilirse ivme `a = −k·|v|·v` olarak eklenir ve hareket küçük zaman adımlarıyla (`dt = 0.001 s`) adım adım hesaplanır. Bu, lise düzeyindeki basit bir modeldir; gerçek katsayı cismin şekline, kütlesine ve hava yoğunluğuna bağlıdır.

## Sınırlamalar

- Rüzgâr ve dünyanın dönmesi hesaba katılmaz.
- Yerçekimi ivmesi atış boyunca sabit kabul edilir.
- Hava direnci basit bir model ile hesaplanır.

## Lisans

MIT Lisansı. İstediğin gibi kullanabilir, değiştirebilir ve paylaşabilirsin.
