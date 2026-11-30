# Eğik Atış Simülatörü 🎯

Lise fiziği (eğik atış) konusunu Python ile hesaplayan ve grafiğini çizen basit bir proje.

## Özellikler

- Uçuş süresi, menzil, maksimum yükseklik ve hız bileşenlerini hesaplar
- Başlangıç yüksekliği (`h0`) verilebilir (örneğin bir binadan atış)
- Yörünge grafiğini çizer
- Farklı açıları (15°–75°) tek grafikte karşılaştırır
- Grafiği PNG olarak kaydedebilir

## Kurulum

```bash
git clone https://github.com/KULLANICI_ADIN/egik-atis-simulatoru.git
cd egik-atis-simulatoru
pip install -r requirements.txt
```

## Kullanım

```bash
# Temel kullanım
python egik_atis.py --v0 20 --aci 45

# Binadan atış (10 m yükseklik)
python egik_atis.py --v0 20 --aci 30 --h0 10

# Farklı açıları karşılaştır
python egik_atis.py --v0 20 --karsilastir

# Grafiği dosyaya kaydet
python egik_atis.py --v0 20 --aci 45 --kaydet yorunge.png
```

| Parametre | Açıklama | Varsayılan |
|-----------|----------|-----------|
| `--v0` | İlk hız (m/s) | 20 |
| `--aci` | Atış açısı (derece) | 45 |
| `--h0` | Başlangıç yüksekliği (m) | 0 |
| `--karsilastir` | Farklı açıları karşılaştır | - |
| `--kaydet` | Grafiği dosyaya kaydet | - |

## Kullanılan Formüller

Hava direnci ihmal edilir, g = 9.81 m/s².

- Yatay hız: `vx = v0 · cos(θ)` (sabit)
- Düşey ilk hız: `vy = v0 · sin(θ)`
- En yüksek noktaya çıkış süresi: `t = vy / g`
- Maksimum yükseklik: `h = h0 + vy² / (2g)`
- Uçuş süresi: `h0 + vy·t − ½gt² = 0` denkleminin pozitif kökü
- Menzil: `x = vx · t_uçuş`

## Yapılabilecek Geliştirmeler

- Hava direnci eklemek
- Hedef vurma oyunu (kullanıcı açı ve hız girer)
- Farklı gezegenlerin yerçekimi (Ay, Mars)
- Animasyonlu yörünge (`matplotlib.animation`)

## Lisans

MIT
