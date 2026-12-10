import pandas as pd
from database import hududiy_malumotlarni_olish


def normallashtirish(ustun):
    """
    Ko'rsatkichlarni 0-100 oralig'iga o'tkazish.
    Qiymati yuqori hududga yuqori ehtiyoj indeksi beriladi.
    """
    eng_kichik = ustun.min()
    eng_katta = ustun.max()

    if eng_katta == eng_kichik:
        return pd.Series(0.0, index=ustun.index)

    natija = (
        (ustun - eng_kichik)
        / (eng_katta - eng_kichik)
    ) * 100

    return natija


def ehtiyojni_baholash(jadval):
    jadval = jadval.copy()

    # Tashkilotlarning bitta inshootga nisbati
    jadval["ehtiyoj_bosimi"] = (
        jadval["tashkilotlar_soni"]
        / jadval["inshootlar_soni"].replace(0, float("nan"))
    ).fillna(0)

    # Ehtiyoj indeksini hisoblash
    jadval["ehtiyoj_indeksi"] = normallashtirish(
        jadval["ehtiyoj_bosimi"]
    ).round(2)

    # Ehtiyoj darajasini aniqlash
    def ehtiyoj_darajasi(ball):
        if ball >= 67:
            return "Yuqori ehtiyoj"
        elif ball >= 34:
            return "O'rta ehtiyoj"
        else:
            return "Past ehtiyoj"

    jadval["ehtiyoj_darajasi"] = (
        jadval["ehtiyoj_indeksi"]
        .apply(ehtiyoj_darajasi)
    )

    # Eng yuqori ehtiyojli hududlarni birinchi chiqarish
    jadval = jadval.sort_values(
        by="ehtiyoj_indeksi",
        ascending=False
    ).reset_index(drop=True)

    jadval.index = jadval.index + 1
    jadval.index.name = "reyting"

    return jadval


if __name__ == "__main__":
    print("PostgreSQL bazasidan ma'lumotlar olinmoqda...")

    boshlangich_jadval = hududiy_malumotlarni_olish()

    print("Sport inshootlariga ehtiyoj baholanmoqda...")

    natijalar = ehtiyojni_baholash(boshlangich_jadval)

    print("\nSPORT INSHOOTLARIGA EHTIYOJ TAHLILI")
    print("=" * 90)

    print(
        natijalar[
            [
                "hudud",
                "inshootlar_soni",
                "tashkilotlar_soni",
                "ehtiyoj_bosimi",
                "ehtiyoj_indeksi",
                "ehtiyoj_darajasi"
            ]
        ].to_string()
    )

    print("\nEhtiyojni baholash yakunlandi!")
