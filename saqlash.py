import pandas as pd

from database import (
    engine,
    hududiy_malumotlarni_olish
)

from model import hududlarni_baholash


def natijalarni_bazaga_saqlash():

    print("PostgreSQL bazasidan ma'lumotlar olinmoqda...")

    # Boshlang'ich ma'lumotlarni olish
    boshlangich_jadval = hududiy_malumotlarni_olish()

    # Hududlarni baholash
    print("Hududlar baholanmoqda...")
    natijalar = hududlarni_baholash(boshlangich_jadval)

    # Reyting indeksini alohida ustun qilish
    natijalar = natijalar.reset_index()

    # Natijalarni PostgreSQL jadvaliga yozish
    natijalar.to_sql(
        name="bashorat_natijalari",
        con=engine,
        schema="public",
        if_exists="replace",
        index=False
    )

    print("\nNatijalar PostgreSQL bazasiga saqlandi!")
    print("Jadval nomi: public.bashorat_natijalari")
    print(f"Saqlangan hududlar soni: {len(natijalar)}")

    print("\nSAQLANGAN NATIJALAR:")
    print(
        natijalar[
            [
                "reyting",
                "hudud",
                "ustuvorlik_indeksi",
                "rivojlantirish_darajasi"
            ]
        ].to_string(index=False)
    )


if __name__ == "__main__":
    natijalarni_bazaga_saqlash()
