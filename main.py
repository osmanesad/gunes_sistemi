from datetime import datetime

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

J2000 = datetime(2000, 1, 1, 12, 0, 0)
GEZEGENLER = {
    "Merkür": [0.387, 87.97, 252.25, "gray"],
    "Venüs": [0.723, 224.70, 181.98, "orange"],
    "Dünya": [1.000, 365.26, 100.46, "royalblue"],
    "Mars": [1.524, 686.98, 355.45, "tomato"],
}


def j2000_gun_farki():
    """J2000.0 zamanından bu yana geçen gün sayısını döndürür."""
    return (datetime.utcnow() - J2000).total_seconds() / 86400.0


def gunes_sistemi_ciz():
    gun = j2000_gun_farki()

    fig, ax = plt.subplots(figsize=(9, 9))
    fig.canvas.manager.set_window_title("Güneş Sistemi")
    ax.set_facecolor("black")
    ax.scatter(0, 0, color="yellow", s=400, label="Güneş", edgecolors="orange")

    for isim, veri in GEZEGENLER.items():
        a, periyot, baslangic_boyu, renk = veri
        ortalama_hiz = 360.0 / periyot
        aci = np.radians((baslangic_boyu + ortalama_hiz * gun) % 360)
        x_konumu, y_konumu = a * np.cos(aci), a * np.sin(aci)

        t = np.linspace(0, 2 * np.pi, 200)
        ax.plot(
            a * np.cos(t),
            a * np.sin(t),
            color=renk,
            alpha=0.25,
            linestyle="--",
        )
        ax.scatter(x_konumu, y_konumu, color=renk, s=150, label=isim)
        ax.text(x_konumu + 0.05, y_konumu + 0.05, isim, color="white")

    ax.set_title("Basitleştirilmiş Mevcut Güneş Sistemi Konumları", color="white")
    ax.set_xlabel("Astronomik Birim (AU)", color="white")
    ax.set_ylabel("Astronomik Birim (AU)", color="white")
    ax.tick_params(colors="white")
    ax.legend()
    ax.axis("equal")
    plt.show()


def artemis_animasyonu():
    fig, ax = plt.subplots(figsize=(9, 9))
    fig.canvas.manager.set_window_title("Artemis II Simülasyonu")
    ax.set_facecolor("#000010")
    ax.scatter(0, 0, color="blue", s=300, label="Dünya")
    ax.scatter(384, 0, color="lightgray", s=80, label="Ay")

    (artemis_noktasi,) = ax.plot([], [], "ro", markersize=6, label="Artemis II")
    (iz_cizgisi,) = ax.plot([], [], "r-", alpha=0.4)

    t = np.linspace(0, 2 * np.pi, 300)
    x_rota = 192 * (1 - np.cos(t)) + 30 * np.sin(2 * t)
    y_rota = 120 * np.sin(t)

    def update(frame):
        artemis_noktasi.set_data([x_rota[frame]], [y_rota[frame]])
        iz_cizgisi.set_data(x_rota[: frame + 1], y_rota[: frame + 1])
        return artemis_noktasi, iz_cizgisi

    animasyon = FuncAnimation(
        fig,
        update,
        frames=len(t),
        interval=30,
        blit=True,
        repeat=True,
    )
    ax.set_title("Artemis II: Ay Etrafında Serbest Dönüş Simülasyonu", color="white")
    ax.set_xlim(-150, 550)
    ax.set_ylim(-250, 250)
    ax.tick_params(colors="white")
    ax.legend()
    plt.show()
    return animasyon


def menuyu_goster():
    print("\n--- Uzay Gözlem Programına Hoş Geldin ---")
    print("1 - Mevcut Güneş Sistemi Konumlarını Göster")
    print("2 - Artemis II Ay Görevi Yörüngesini Canlandır")
    print("Q - Çıkış")


def kullanici_secimi_al():
    gecerli_secimler = {"1", "2", "Q"}

    while True:
        secim = input("\nLütfen bir seçenek seçin (1, 2 veya Q): ").strip().upper()
        if secim in gecerli_secimler:
            return secim
        print("Geçersiz seçim yaptınız. Lütfen tekrar deneyin.")


def main():
    while True:
        menuyu_goster()
        secim = kullanici_secimi_al()

        if secim == "1":
            gunes_sistemi_ciz()
        elif secim == "2":
            artemis_animasyonu()
        else:
            print("Program sonlandırıldı.")
            break


if __name__ == "__main__":
    main()
