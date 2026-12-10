from database import engine, hududiy_malumotlarni_olish
from ehtiyoj_model import ehtiyojni_baholash


def ehtiyoj_natijalarini_saqlash():
    print("Ma'lumotlar olinmoqda...")

    boshlangich_jadval = hududiy_malumotlarni_olish()

    print("Ehtiyoj indekslari hisoblanmoqda...")

    natijalar = ehtiyojni_baholash(boshlangich_jadval)
    natijalar = natijalar.reset_index()

    natijalar.to_sql(
        name="sport_ehtiyoj_bashorati",
        con=engine,
        schema="public",
        if_exists="replace",
        index=False
    )

    print("\nNatijalar PostgreSQL bazasiga saqlandi!")
    print("Jadval: public.sport_ehtiyoj_bashorati")
    print(f"Hududlar soni: {len(natijalar)}")

    print("\nSAQLANGAN NATIJALAR:")
    print(
        natijalar[
            [
                "reyting",
                "hudud",
                "ehtiyoj_indeksi",
                "ehtiyoj_darajasi"
            ]
        ].to_string(index=False)
    )


if __name__ == "__main__":
    ehtiyoj_natijalarini_saqlash()
