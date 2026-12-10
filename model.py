import pandas as pd

from database import hududiy_malumotlarni_olish


def normallashtirish(ustun, teskari=False):
    """
    Ko'rsatkichlarni 0 dan 1 gacha oraliqqa o'tkazadi.
    teskari=True bo'lsa, kichik qiymat yuqori ball oladi.
    """

    eng_kichik = ustun.min()
    eng_katta = ustun.max()

    if eng_katta == eng_kichik:
        return pd.Series(0.0, index=ustun.index)

    natija = (ustun - eng_kichik) / (eng_katta - eng_kichik)

    if teskari:
        natija = 1 - natija

    return natija


def hududlarni_baholash(jadval):
    """Hududlarning sport infratuzilmasini baholaydi."""

    jadval = jadval.copy()

    # 1. Tashkilotlar va inshootlar nisbatini baholash
    # Nisbat yuqori bo'lsa, nisbiy yetishmovchilik yuqori deb olinadi.
    tashkilotlar_bosimi = normallashtirish(
        jadval["tashkilot_inshoot_nisbati"]
    )

    # 2. Bir tumanga to'g'ri keladigan inshootlar sonini baholash
    # Inshootlar soni kam bo'lsa, yetishmovchilik yuqori bo'ladi.
    inshootlar_taqsimoti = normallashtirish(
        jadval["bir_tumanga_inshoot"],
        teskari=True
    )

    # 3. Sport inshootlari turlarini baholash
    # Turlar kam bo'lsa, infratuzilma xilma-xilligi past bo'ladi.
    inshootlar_xilma_xilligi = normallashtirish(
        jadval["inshoot_turlari"],
        teskari=True
    )

    # 4. Umumiy ustuvorlik indeksini hisoblash
    jadval["ustuvorlik_indeksi"] = (
        tashkilotlar_bosimi * 0.50
        + inshootlar_taqsimoti * 0.30
        + inshootlar_xilma_xilligi * 0.20
    ) * 100

    jadval["ustuvorlik_indeksi"] = (
        jadval["ustuvorlik_indeksi"].round(2)
    )

    # 5. Hududlarni toifalarga ajratish
    def toifani_aniqlash(ball):
        if ball >= 67:
            return "Yuqori ustuvorlik"
        elif ball >= 34:
            return "O'rta ustuvorlik"
        else:
            return "Past ustuvorlik"

    jadval["rivojlantirish_darajasi"] = (
        jadval["ustuvorlik_indeksi"].apply(toifani_aniqlash)
    )

    # 6. Hududlarni ustuvorlik bo'yicha saralash
    jadval = jadval.sort_values(
        by="ustuvorlik_indeksi",
        ascending=False
    ).reset_index(drop=True)

    jadval.index = jadval.index + 1
    jadval.index.name = "reyting"

    return jadval


if __name__ == "__main__":

    print("PostgreSQL bazasidan ma'lumotlar olinmoqda...")

    boshlangich_jadval = hududiy_malumotlarni_olish()

    print("Hududlar baholanmoqda...")

    natijalar = hududlarni_baholash(boshlangich_jadval)

    print("\nSPORT INFRATUZILMASINI RIVOJLANTIRISH USTUVORLIGI")
    print("=" * 85)

    print(
        natijalar[
            [
                "hudud",
                "inshootlar_soni",
                "tashkilotlar_soni",
                "ustuvorlik_indeksi",
                "rivojlantirish_darajasi"
            ]
        ].to_string()
    )

    print("\nBaholash yakunlandi!")
