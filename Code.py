import pandas as pd

Data = pd.read_csv("calon_tni.csv")

#Dasar Tinggi Badan
count = Data.shape[0]
tnimean = Data["tinggi"].mean()
tnistd = Data["tinggi"].std()
tnivar = Data["tinggi"].var()
tnimin = Data["tinggi"].min()
tni25 = Data["tinggi"].quantile(0.25)
tni50 = Data["tinggi"].quantile(0.5)
tni75 = Data["tinggi"].quantile(0.75)
tnimax = Data["tinggi"].max()
tnimedian = Data["tinggi"].median()

DTBData = pd.DataFrame({"count":[count],"mean":[tnimean],"std":[tnistd],"min":[tnimin],"25%":[tni25],"50%":[tni50],"75%":[tni75],"max":[tnimax]})
DiatasRata = Data[Data["tinggi"] > tnimean]
Tinggtikerendah = Data.sort_values("tinggi", ascending=False)
CalonTertinggi = Data[Data["tinggi"] == tnimax]

#Kategori Data
KategoriData = Data.copy()
KategoriData.loc[KategoriData["tinggi"] < 170, "Kategori"] = "Pendek"
KategoriData.loc[(KategoriData["tinggi"] >= 170) & (KategoriData["tinggi"] < 180), "Kategori"] = "Sedang"
KategoriData.loc[KategoriData["tinggi"] >= 180, "Kategori"] = "Tinggi"

# ----- Results here :P
print("==== Data Calon TNI ====")
print(Data)
print()

#
print("==== Statistik Dasar Tinggi Badan ====")
for i, r in DTBData.iterrows(): 
    print(r)

print()
print(f"{'Rata-Rata Tinggi':<15} : {tnimean} cm")
print(f"{'Tertinggi':<16} : {tnimax} cm")
print(f"{'Terendah':<16} : {tnimin} cm")
print(f"{'Median':<16} : {tnimedian} cm")
print()

#Diatas Rata-Rata
print("==== Calon diatas rata-rata Tinggi ====")
print(DiatasRata)
print()

#Dari Tinggi ke Pendek
print("==== Dari Tertinggi ke Terendah ====")
print(Tinggtikerendah)
print()

#Kategori Tinggi Badan
print("==== Kategori Tinggi Badan ====")
print(KategoriData)
print()

#Jumlah Calon per Kategori
print("==== Jumlah Calon per Kategori ====")
print(KategoriData["Kategori"].value_counts())
print()

#You know the drill
print("==== Statistik Lanjutan ====")
print(f"{'Standar Deviasi':<10} : {tnistd.round(2)}")
print(f"{'Variansi':<15} : {tnivar.round(2)}")
print()

#Calon Tertinggi
print("==== Calon Tertinggi ====")
print(f"{'Nama':<7} : {CalonTertinggi['nama'].values[0]}")
print(f"{'Alamat':<7} : {CalonTertinggi['alamat'].values[0]}")
print(f"{'Tinggi':<7} : {CalonTertinggi['tinggi'].values[0]} cm")
