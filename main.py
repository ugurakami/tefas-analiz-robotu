import pandas as pd
from tefasfon import fetch_tefas_data
import os

def verileri_guncelle():
    # 1. TEFAS'tan güncel verileri çek
    df_yeni = fetch_tefas_data(
        fund_type_code=0, 
        tab_code=0, 
        start_date="15.03.2026", # Yarın Sheets yerine buradan tarih belirleriz
        end_date="18.03.2026"
    )

    csv_yolu = "data/tefas_verileri.csv"

    if not df_yeni.empty:
        if os.path.exists(csv_yolu):
            # Mevcut veriyi oku ve yenisiyle birleştir (Duplicate engelleme)
            df_eski = pd.read_csv(csv_yolu)
            df_toplam = pd.concat([df_eski, df_yeni]).drop_duplicates().reset_index(drop=True)
            df_toplam.to_csv(csv_yolu, index=False)
        else:
            # İlk kez dosya oluşturuluyorsa
            df_yeni.to_csv(csv_yolu, index=False)
        print("Veriler CSV dosyasına başarıyla işlendi.")
    else:
        print("Yeni veri bulunamadı.")

if __name__ == "__main__":
    verileri_guncelle()