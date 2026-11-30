"""
Eğik Atış Simülatörü
--------------------
Lise fiziği düzeyinde bir eğik atış hesaplayıcı ve grafik çizici.
Hava direnci ihmal edilir, yerçekimi ivmesi sabit (g = 9.81 m/s²) alınır.

Kullanım örnekleri:
    python egik_atis.py --v0 20 --aci 45
    python egik_atis.py --v0 20 --aci 30 --h0 10
    python egik_atis.py --v0 20 --karsilastir
    python egik_atis.py --v0 20 --aci 45 --kaydet yorunge.png
"""

import argparse
import math

import matplotlib.pyplot as plt

G = 9.81  # yerçekimi ivmesi (m/s²)


def hesapla(v0, aci_derece, h0=0.0):
    """Eğik atışın temel büyüklüklerini döndürür.

    v0         : ilk hız (m/s)
    aci_derece : atış açısı (derece, yataya göre)
    h0         : başlangıç yüksekliği (m)
    """
    aci = math.radians(aci_derece)
    vx = v0 * math.cos(aci)  # yatay hız bileşeni (sabit)
    vy = v0 * math.sin(aci)  # düşey hız bileşeni (başlangıç)

    # Yere çarpma: h0 + vy*t - (1/2)*g*t² = 0  ->  pozitif kök
    ucus_suresi = (vy + math.sqrt(vy**2 + 2 * G * h0)) / G
    menzil = vx * ucus_suresi
    max_yukseklik = h0 + vy**2 / (2 * G)
    cikis_suresi = vy / G if vy > 0 else 0.0  # en yüksek noktaya çıkış süresi

    return {
        "vx": vx,
        "vy": vy,
        "ucus_suresi": ucus_suresi,
        "menzil": menzil,
        "max_yukseklik": max_yukseklik,
        "cikis_suresi": cikis_suresi,
    }


def yorunge(v0, aci_derece, h0=0.0, adim=200):
    """Yörüngenin (x, y) noktalarını listeler."""
    sonuc = hesapla(v0, aci_derece, h0)
    vx, vy = sonuc["vx"], sonuc["vy"]
    t_son = sonuc["ucus_suresi"]

    xs, ys = [], []
    for i in range(adim + 1):
        t = t_son * i / adim
        xs.append(vx * t)
        ys.append(h0 + vy * t - 0.5 * G * t**2)
    return xs, ys


def sonuclari_yazdir(v0, aci, h0):
    s = hesapla(v0, aci, h0)
    print("=" * 40)
    print("EĞİK ATIŞ SONUÇLARI")
    print("=" * 40)
    print(f"İlk hız            : {v0:.2f} m/s")
    print(f"Atış açısı         : {aci:.1f} derece")
    print(f"Başlangıç yüksekliği: {h0:.2f} m")
    print("-" * 40)
    print(f"Yatay hız (vx)     : {s['vx']:.2f} m/s")
    print(f"Düşey ilk hız (vy) : {s['vy']:.2f} m/s")
    print(f"Çıkış süresi       : {s['cikis_suresi']:.2f} s")
    print(f"Uçuş süresi        : {s['ucus_suresi']:.2f} s")
    print(f"Maksimum yükseklik : {s['max_yukseklik']:.2f} m")
    print(f"Menzil             : {s['menzil']:.2f} m")
    print("=" * 40)


def tek_grafik(v0, aci, h0, kaydet=None):
    xs, ys = yorunge(v0, aci, h0)
    s = hesapla(v0, aci, h0)

    plt.figure(figsize=(9, 5))
    plt.plot(xs, ys, label=f"v0={v0} m/s, açı={aci}°")
    plt.scatter([s["menzil"]], [0], color="red", zorder=5, label="Yere düştüğü nokta")
    plt.title("Eğik Atış Yörüngesi")
    plt.xlabel("Yatay mesafe (m)")
    plt.ylabel("Yükseklik (m)")
    plt.grid(True)
    plt.legend()
    plt.axhline(0, color="black", linewidth=1)
    bitir(kaydet)


def karsilastirma_grafigi(v0, h0, kaydet=None):
    """Farklı açıları aynı grafikte karşılaştırır."""
    plt.figure(figsize=(9, 5))
    for aci in (15, 30, 45, 60, 75):
        xs, ys = yorunge(v0, aci, h0)
        plt.plot(xs, ys, label=f"{aci}°")
    plt.title(f"Farklı Açılarda Eğik Atış (v0 = {v0} m/s)")
    plt.xlabel("Yatay mesafe (m)")
    plt.ylabel("Yükseklik (m)")
    plt.grid(True)
    plt.legend(title="Atış açısı")
    plt.axhline(0, color="black", linewidth=1)
    bitir(kaydet)


def bitir(kaydet):
    if kaydet:
        plt.savefig(kaydet, dpi=150, bbox_inches="tight")
        print(f"Grafik kaydedildi: {kaydet}")
    else:
        plt.show()


def main():
    parser = argparse.ArgumentParser(description="Eğik atış simülatörü")
    parser.add_argument("--v0", type=float, default=20.0, help="ilk hız (m/s)")
    parser.add_argument("--aci", type=float, default=45.0, help="atış açısı (derece)")
    parser.add_argument("--h0", type=float, default=0.0, help="başlangıç yüksekliği (m)")
    parser.add_argument("--karsilastir", action="store_true",
                        help="farklı açıları karşılaştıran grafik çiz")
    parser.add_argument("--kaydet", type=str, default=None,
                        help="grafiği ekranda göstermek yerine dosyaya kaydet")
    args = parser.parse_args()

    if args.v0 <= 0 or not (0 < args.aci < 90) or args.h0 < 0:
        parser.error("v0 > 0, 0 < açı < 90 ve h0 >= 0 olmalı.")

    if args.karsilastir:
        karsilastirma_grafigi(args.v0, args.h0, args.kaydet)
    else:
        sonuclari_yazdir(args.v0, args.aci, args.h0)
        tek_grafik(args.v0, args.aci, args.h0, args.kaydet)


if __name__ == "__main__":
    main()
