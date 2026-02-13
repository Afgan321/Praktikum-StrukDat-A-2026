#1
nilai = [75, 80, 65, 90, 85]

nilai.append(95)
nilai.remove (min(nilai))

print(nilai)
print(max(nilai))
print(min(nilai))
print(len(nilai))

sum(nilai)
print(sum (nilai) / len(nilai))

#2
dosen = ("D001", "Dr. Andi", "Struktur Data", 12)
print(dosen[1:3])

dosen = ("D001", "Dr. Andi", "Struktur Data", 12)
for x in dosen:
 print(x)

dosen = ("D001", "Dr. Andi", "Struktur Data", 12)
"""ketika di running akan muncul "type error : tuple object are
not support assignment item" karena tuple memang bersifat unchangable"""

"""kelebihan tuple adalah koleksi yang terurut dan tidak dapat diubah.
Memungkinkan adanya anggota yang sama, serta memungkinkan keamanan
data agar tidak dapat berubah"""

#3
keahlian_A = {"Python", "Java", "SQL", "Git"}
keahlian_B = {"Python", "C++", "Git", "Docker"}

print(keahlian_A and keahlian_B)