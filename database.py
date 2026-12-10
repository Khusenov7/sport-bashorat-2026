import os
import pandas as pd

from dotenv import load_dotenv
from sqlalchemy import create_engine, URL, text

# .env faylidagi sozlamalarni yuklash
load_dotenv()

# PostgreSQL ulanish sozlamalari
ulanish_manzili = URL.create(
    drivername="postgresql+psycopg2",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME")
)

# Ma'lumotlar bazasiga ulanish
engine = create_engine(ulanish_manzili)


def ulanishni_tekshirish():
    """PostgreSQL bilan ulanishni tekshiradi."""

    try:
        with engine.connect() as ulanish:
            natija = ulanish.execute(
                text(
                    "SELECT COUNT(*) "
                    "FROM public.hududiy_sport_statistikasi"
                )
            )

            soni = natija.scalar()

            print("PostgreSQL bilan ulanish muvaffaqiyatli!")
            print(f"VIEW dagi hududlar soni: {soni}")

            return True

    except Exception as xato:
        print("Ulanishda xatolik yuz berdi:")
        print(xato)

        return False


def hududiy_malumotlarni_olish():
    """Hududiy statistik ma'lumotlarni yuklaydi."""

    sorov = """
        SELECT *
        FROM public.hududiy_sport_statistikasi
        ORDER BY hudud;
    """

    jadval = pd.read_sql(sorov, engine)

    return jadval


# Dasturni to'g'ridan-to'g'ri ishga tushirish
if __name__ == "__main__":

    if ulanishni_tekshirish():

        jadval = hududiy_malumotlarni_olish()

        print("\nHUDUDIY SPORT STATISTIKASI:")
        print(jadval.to_string(index=False))
