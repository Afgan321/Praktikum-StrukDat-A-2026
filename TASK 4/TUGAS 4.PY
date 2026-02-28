#kurs.py

from tabulate import tabulate

kurs = [
    ["USD", 16875],
    ["EUR", 19995],
    ["SGD", 13360],
    ["JPY", 109],
]

header = ["Mata Uang", "Nilai"]

print(tabulate(kurs, headers=header, tablefmt="grid"))


#konverter.py

import kurs

from kurs import kurs

def konverter(jumlah,mata_uang) :
   for item in kurs :
     if item[0] == mata_uang :
        hasil = round(jumlah / item[1]) 
        return str(hasil, " ") + item[0] 

#main.py

import konverter
try :
    pilih = str(input("dari idr"))
    kurs3 = input("ke (USD,EUR,SDG,JPY):")
    jumlah = int(input("masukkan jumlah: "))

    if pilih == "idr" :
     call = konverter(jumlah, kurs3)

     print("Rp.", jumlah, "=", call)

except KeyboardInterrupt :
    print("keyInterrupted")
