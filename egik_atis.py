"""
Eğik Atış Simülatörü (v2)
-------------------------
Lise fiziği düzeyinde bir eğik atış hesaplayıcı ve grafik çizici.

Özellikler:
  * Hava dirençsiz (analitik) ve hava dirençli (sayısal) hesap
  * Farklı gezegen/gök cisimlerinde atış (yerçekimi seçimi)
  * Farklı açıların karşılaştırılması ve en uzak menzil açısı
  * Zirve noktası ve düşme noktası işaretli grafik
  * Grafiği ekranda gösterme veya dosyaya kaydetme

Kullanım örnekleri:
    python egik_atis.py --v0 20 --aci 45
    python egik_atis.py --v0 20 --aci 30 --h0 10
    python egik_atis.py --v0 20 --aci 45 --direnc 0.01
    python egik_atis.py --v0 20 --aci 45 --gezegen ay
    python egik_atis.py --v0 20 --karsilastir
    python egik_atis.py --v0 20 --aci 45 --kaydet yorunge.png
"""

import argparse
import math

import matplotlib.pyplot as plt

# Yerçekimi ivmeleri (m/s²)
GEZEGENLER = {
    "dunya": 9.81,
    "ay": 1.62,
    "mars": 3.71,
    "jupiter": 24.79,
}


# ----------------------------------------------------------------------
# Hesaplama
# ----------------------------------------------------------------------
def hesapla(v0, aci_derece, h0=0.0, g=9.81):
    """Hava dirençsiz eğik atışın temel büyüklüklerini döndürür.

    v0         : ilk hız (m/s)
    aci_derece : atış açısı (derece, yataya göre)
    h0         : başlangıç yüksekliği (m)
    g          : yerçekimi ivmesi (m/s²)
    """
    aci = math.radians(aci_derece)
    vx = v0 * math.cos(aci)  # yatay hız bileşeni (sabit)
    vy = v0 * math.sin(aci)  # düşey hız bileşeni (başlangıç)

    # Yere çarpma: h0 + vy*t - (1/2)*g*t² = 0  ->  pozitif kök
    ucus_suresi = (vy + math.sqrt(vy**2 + 2 * g * h0)) / g
    menzil = vx * ucus_suresi
    max_yukseklik = h0 + vy**2 / (2 * g)
    cikis_suresi = vy / g if vy > 0 else 0.0  # en yüksek noktaya çıkış süresi
    carpma_hizi = math.sqrt(vx**2 + (vy - g * ucus_suresi) ** 2)

    return {
        "vx": vx,
        "vy": vy,
        "ucus_suresi": ucus_suresi,
        "menzil": menzil,
        "max_yukseklik": max_yukseklik,
        "cikis_suresi": cikis_suresi,
        "carpma_hizi": carpma_hizi,
    }


def yorunge(v0, aci_derece, h0=0.0, g=9.81, adim=200):
    """Hava dirençsiz yörüngenin (x, y) noktalarını listeler."""
    s = hesapla(v0, aci_derece, h0, g)
    xs, ys = [], []
    for i in range(adim + 1):
        t = s["ucus_suresi"] * i / adim
        xs.append(s["vx"] * t)
        ys.append(h0 + s["vy"] * t - 0.5 * g * t**2)
    return xs, ys


def simule_et(v0, aci_derece, h0=0.0, g=9.81, k=0.0, dt=0.001):
    """Hava dirençli atışı adım adım (sayısal) hesaplar.

    Direnç ivmesi: a = -k * |v| * v   (k: direnç katsayısı, 1/m)
    k = 0 verilirse hava direnci yoktur.
    Yörünge noktalarını ve özet büyüklükleri döndürür.
    """
    aci = math.radians(aci_derece)
    x, y = 0.0, h0
    vx, vy = v0 * math.cos(aci), v0 * math.sin(aci)
    t = 0.0
    max_y = y

    xs, ys = [x], [y]
    while True:
        v = math.hypot(vx, vy)
        ax = -k * v * vx
        ay = -g - k * v * vy

        # yarı-örtük Euler: önce hız, sonra konum güncellenir
        vx += ax * dt
        vy += ay * dt
        x_yeni = x + vx * dt
        y_yeni = y + vy * dt
        t += dt

        if y_yeni <= 0:
            # yere çarptığı anı doğrusal interpolasyonla bul
            oran = y / (y - y_yeni) if y != y_yeni else 0.0
            x = x + (x_yeni - x) * oran
            y = 0.0
            xs.append(x)
            ys.append(y)
            break

        x, y = x_yeni, y_yeni
        max_y = max(max_y, y)
        xs.append(x)
        ys.append(y)

    return {
        "xs": xs,
        "ys": ys,
        "menzil": x,
        "max_yukseklik": max_y,
        "ucus_suresi": t,
        "carpma_hizi": math.hypot(vx, vy),
    }


def en_iyi_aci(v0, h0=0.0, g=9.81):
    """0-90° arasında en uzak menzili veren açıyı (1° hassasiyetle) bulur."""
    en_iyi, en_uzak = 1, 0.0
    for aci in range(1, 90):
        m = hesapla(v0, aci, h0, g)["menzil"]
        if m > en_uzak:
            en_iyi, en_uzak = aci, m
    return en_iyi, en_uzak


# ----------------------------------------------------------------------
# Çıktı
# ----------------------------------------------------------------------
def sonuclari_yazdir(v0, aci, h0, g, gezegen, k):
    s = hesapla(v0, aci, h0, g)
    print("=" * 44)
    print("EĞİK ATIŞ SONUÇLARI")
    print("=" * 44)
    print(f"Ortam              : {gezegen} (g = {g} m/s²)")
    print(f"İlk hız            : {v0:.2f} m/s")
    print(f"Atış açısı         : {aci:.1f} derece")
    print(f"Başlangıç yüksekliği: {h0:.2f} m")
    print("-" * 44)
    print("Hava dirençsiz (ideal) sonuçlar")
    print(f"  Yatay hız (vx)     : {s['vx']:.2f} m/s")
    print(f"  Düşey ilk hız (vy) : {s['vy']:.2f} m/s")
    print(f"  Çıkış süresi       : {s['cikis_suresi']:.2f} s")
    print(f"  Uçuş süresi        : {s['ucus_suresi']:.2f} s")
    print(f"  Maksimum yükseklik : {s['max_yukseklik']:.2f} m")
    print(f"  Menzil             : {s['menzil']:.2f} m")
    print(f"  Çarpma hızı        : {s['carpma_hizi']:.2f} m/s")

    if k > 0:
        d = simule_et(v0, aci, h0, g, k)
        print("-" * 44)
        print(f"Hava dirençli sonuçlar (k = {k})")
        print(f"  Uçuş süresi        : {d['ucus_suresi']:.2f} s")
        print(f"  Maksimum yükseklik : {d['max_yukseklik']:.2f} m")
        print(f"  Menzil             : {d['menzil']:.2f} m")
        print(f"  Çarpma hızı        : {d['carpma_hizi']:.2f} m/s")
        kayip = 100 * (1 - d["menzil"] / s["menzil"])
        print(f"  Menzil kaybı       : %{kayip:.1f}")
    print("=" * 44)


def grafik_susle(baslik):
    plt.title(baslik)
    plt.xlabel("Yatay mesafe (m)")
    plt.ylabel("Yükseklik (m)")
    plt.grid(True, alpha=0.4)
    plt.axhline(0, color="black", linewidth=1)
    plt.axis("equal")


def tek_grafik(v0, aci, h0, g, k, kaydet=None):
    xs, ys = yorunge(v0, aci, h0, g)
    s = hesapla(v0, aci, h0, g)

    plt.figure(figsize=(9, 5))
    plt.plot(xs, ys, label=f"Hava dirençsiz (v0={v0} m/s, açı={aci}°)")

    # zirve noktası
    x_zirve = s["vx"] * s["cikis_suresi"]
    plt.scatter([x_zirve], [s["max_yukseklik"]], color="green", zorder=5,
                label=f"Zirve ({s['max_yukseklik']:.1f} m)")
    # düşme noktası
    plt.scatter([s["menzil"]], [0], color="red", zorder=5,
                label=f"Düşme noktası ({s['menzil']:.1f} m)")

    if k > 0:
        d = simule_et(v0, aci, h0, g, k)
        plt.plot(d["xs"], d["ys"], linestyle="--", color="orange",
                 label=f"Hava dirençli (k={k}, menzil {d['menzil']:.1f} m)")

    grafik_susle("Eğik Atış Yörüngesi")
    plt.legend()
    bitir(kaydet)


def karsilastirma_grafigi(v0, h0, g, kaydet=None):
    """Farklı açıları aynı grafikte karşılaştırır."""
    plt.figure(figsize=(9, 5))
    for aci in (15, 30, 45, 60, 75):
        xs, ys = yorunge(v0, aci, h0, g)
        menzil = hesapla(v0, aci, h0, g)["menzil"]
        plt.plot(xs, ys, label=f"{aci}° (menzil {menzil:.1f} m)")

    en_aci, en_menzil = en_iyi_aci(v0, h0, g)
    print(f"En uzak menzil: {en_aci}° açıyla {en_menzil:.2f} m")

    grafik_susle(f"Farklı Açılarda Eğik Atış (v0 = {v0} m/s)")
    plt.legend(title="Atış açısı")
    bitir(kaydet)


def bitir(kaydet):
    if kaydet:
        plt.savefig(kaydet, dpi=150, bbox_inches="tight")
        print(f"Grafik kaydedildi: {kaydet}")
    else:
        plt.show()


# ----------------------------------------------------------------------
# Ana program
# ----------------------------------------------------------------------
def main():
    parser = argparse.ArgumentParser(description="Eğik atış simülatörü")
    parser.add_argument("--v0", type=float, default=20.0, help="ilk hız (m/s)")
    parser.add_argument("--aci", type=float, default=45.0, help="atış açısı (derece)")
    parser.add_argument("--h0", type=float, default=0.0, help="başlangıç yüksekliği (m)")
    parser.add_argument("--gezegen", choices=GEZEGENLER.keys(), default="dunya",
                        help="atışın yapıldığı gök cismi (varsayılan: dunya)")
    parser.add_argument("--direnc", type=float, default=0.0,
                        help="hava direnci katsayısı k (1/m); 0 = direnç yok, örn. 0.01")
    parser.add_argument("--karsilastir", action="store_true",
                        help="farklı açıları karşılaştıran grafik çiz")
    parser.add_argument("--kaydet", type=str, default=None,
                        help="grafiği ekranda göstermek yerine dosyaya kaydet")
    args = parser.parse_args()

    if args.v0 <= 0 or not (0 < args.aci < 90) or args.h0 < 0 or args.direnc < 0:
        parser.error("v0 > 0, 0 < açı < 90, h0 >= 0 ve direnc >= 0 olmalı.")

    g = GEZEGENLER[args.gezegen]

    if args.karsilastir:
        karsilastirma_grafigi(args.v0, args.h0, g, args.kaydet)
    else:
        sonuclari_yazdir(args.v0, args.aci, args.h0, g, args.gezegen, args.direnc)
        tek_grafik(args.v0, args.aci, args.h0, g, args.direnc, args.kaydet)


if __name__ == "__main__":
    main()
    
