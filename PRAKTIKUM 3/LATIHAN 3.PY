class Person:
  def __init__(self, nama, gender, umur):
    self.nama = nama
    self.gender = gender
    self.umur = umur


class Karyawan(Person):
  def __init__(self, nama, gender, umur, gaji):
    Person.__init__(self, nama, gender, umur)
    self._gaji = gaji

  def get_gaji(self):
    return self._gaji
        
  def set_gaji(self, gaji):
    set_gaji = gaji

 
class Rekening:
  def __init__(self, nama, gender, umur, id, pin):
    Person.__init__(self, nama, gender, umur,)
    self.id = id
    self.__pin = pin

  def getpin(self):
    return self.__pin
  def setpin(self,pin):
    self.__pin = pin

rekan1 = Karyawan("fahrul", "lakilaki", 18, 676767676767)
rekan2 = Person("ian", "lakilaki", 18,)
rekan3 =Rekening("devin", "lakilaki", 18, 12345, 54321)
rekan4 =Karyawan("angga letdown", "lakilaki", 18, 676767676766767676767)

rekan4.set_gaji(0)

print(f"Gaji {rekan1.nama} adalah: {rekan1.get_gaji()} rupiah")
print(f"Umur {rekan2.nama} adalah {rekan2.umur} tahun")
print(f"No Rekening {rekan3.nama} adalah {rekan3.id}")
print(f"Gaji {rekan4.nama} adalah: {rekan4.get_gaji()} rupiah")