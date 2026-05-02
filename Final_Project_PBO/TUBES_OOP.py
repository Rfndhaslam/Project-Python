dicthewan = {} #dictionary kosong

class hewan: #superclass 
    def __init__(self, nama, kaki, hbitat, alat_bernapas, brkmbg_biak, ciri_khas):
        self.nama = nama
        self.kaki = kaki
        self._hbitat = hbitat
        self._cirikhas = ciri_khas
        self.alat_bernapas = alat_bernapas
        self.brkmbng_biak = brkmbg_biak

    def habitat(self):
        print("Habitat dari hewan", self.nama, "ada di", self._hbitat) #enkapsulasi

    def jmlh_kaki(self):
        print(self.nama, "memiliki jumlah kaki sebanyak", self.kaki)

    def bernapas(self):
        print(self.nama, "bernapas dengan menggunakan", self.alat_bernapas)
    
    def brkmbg_biak(self):
        print(self.nama, "berkembang biak dengan cara", self.brkmbng_biak)
    
    def ciri_khas(self):
        print(self.nama, "memiliki ciri khas yaitu", self._cirikhas) #enkapsulasi

    def func(self):
        return "nama", self.nama, "habitat", self._hbitat, "jumlah_kaki", self.kaki, "alat_bernapas", self.alat_bernapas, "berkembang_biak", self.brkmbng_biak, "ciri_khas", self._cirikhas
        
class mamalia(hewan): # single inheritance dari kelas hewan
    def __init__(self,  nama, kaki, hbitat, alat_bernapas, brkmbg_biak, ciri_khas):
        super().__init__(nama, kaki, hbitat, alat_bernapas, brkmbg_biak, ciri_khas)
        print(nama, "merupakan hewan berdarah panas, oleh karena itu", nama, "berjenis mamalia")

class prototheria(mamalia): # single inheritance dari kelas mamalia
    def __init__(self,  nama, kaki, hbitat, alat_bernapas, brkmbg_biak, ciri_khas):
        super().__init__(nama, kaki, hbitat, alat_bernapas, brkmbg_biak, ciri_khas)
        print("Hewan bernama", nama, "merupakan mamalia berjenis prototheria dengan ciri khas nya adalah berkembang biak dengan cara bertelur")

class metatheria(mamalia): # single inheritance dari kelas mamalia
    def __init__(self,  nama, kaki, hbitat, alat_bernapas, brkmbg_biak, ciri_khas):
        super().__init__(nama, kaki, hbitat, alat_bernapas, brkmbg_biak, ciri_khas)
        print("Hewan bernama", nama, "merupakan mamalia berjenis metatheria dengan ciri khas nya adalah memiliki kantung")

class eutheria(mamalia): # single inheritance dari kelas mamalia
    def __init__(self,  nama, kaki, hbitat, alat_bernapas, brkmbg_biak, ciri_khas):
        super().__init__(nama, kaki, hbitat, alat_bernapas, brkmbg_biak, ciri_khas)
        print("Hewan bernama", nama, "merupakan mamalia berjenis eutheria dengan ciri khas nya adalah berplasenta")

class ekidna(prototheria, eutheria): #multiple inheritance dari kelas prototheria dan eutheria
    def __init__(self, nama, kaki, hbitat, alat_bernapas, brkmbg_biak, ciri_khas):
        super().__init__(nama, kaki, hbitat, alat_bernapas, brkmbg_biak, ciri_khas)
    
if __name__ == "__main__" :
    print("")
    print("==== Program dibuat oleh : Muhammad Rafindha Aslam 1103213080 TK4501 ====")
    print("")
    print(" ===================== PENJELASAN HEWAN MAMALIA ============================================")
    print("")
    e = ekidna(
        nama = "ekidna", 
        kaki = "4 kaki", 
        hbitat = "hutan tropis", 
        alat_bernapas = "paru-paru", 
        brkmbg_biak = "bertelur", 
        ciri_khas = "dapat bertelur")
    #e.habitat()
    #e.jmlh_kaki()
    #e.bernapas()
    #e.brkmbg_biak()
    k = eutheria(
        nama = "kucing angora", 
        kaki = "4 kaki", 
        hbitat = "pemukiman", 
        alat_bernapas =  "paru-paru", 
        brkmbg_biak = "melahirkan", 
        ciri_khas = "berplasenta")
    #k.habitat()
    #k.jmlh_kaki()
    #k.bernapas()
    #k.brkmbg_biak()
    o = metatheria(
        nama = "oposum", 
        kaki = "4 kaki", 
        hbitat = "hutan", 
        alat_bernapas = "paru-paru", 
        brkmbg_biak = "melahirkan", 
        ciri_khas = "memiliki kantung")
    print("")
    print("====================== KARATERISTIK YANG DIMILIKI ================================")
    print("")
    for krtk in (e, k, o): #polimorfi   
        krtk.habitat()
        krtk.jmlh_kaki()
        krtk.bernapas()
        krtk.brkmbg_biak()
        krtk.ciri_khas()
        print("") 
    
    dicte = e.func()
    dictk = k.func()
    dicto = o.func()
    dicthewan["mamal1"] = {dicte[i] : dicte[i+1] for i in range(0, len(dicte), 2)}  
    dicthewan["mamal2"] = {dictk[i] : dictk[i+1] for i in range(0, len(dictk), 2)}
    dicthewan["mamal3"] = {dicto[i] : dicto[i+1] for i in range(0, len(dicto), 2)}

    print("")
    print("====================== DATA HEWAN MAMALIA ================================")
    print("")

    for x,y in dicthewan.items():
        print(f'{x : <4} : {dicthewan[x]["nama"] : <15} {dicthewan[x]["habitat"] : <15} {dicthewan[x]["jumlah_kaki"] : <9} {dicthewan[x]["alat_bernapas"] : <12} {dicthewan[x]["berkembang_biak"] : <14} {dicthewan[x]["ciri_khas"]}')
    
    print("")
