# 11/7/2025
# /////////////////////////////////////////////////////////////////////////////////////////////////////
# class Avto:
#     def __init__(self,madel,yili):
#         self.madel = madel
#         self.yili = yili
#     def get_info(self):
#         return f"{self.madel} madeli va avto yili {self.yil}"
    
# class Moshina(Avto):
#     def __init__(self, madel, yili,rang,probeg):
#         super().__init__(madel, yili)
#         self.rang = rang
#         self.probeg = probeg
#     def info(self):
#         return f"mashina modeli {self.madel}, avto yili {self.yili}, avto rangi {self.rang} va avto probegi {self.probeg}"

# car = Moshina("Kia",2025,"qora",1200)
# print(car.info())
        

# 1
# class Mersedes:
#     def __init__(self,madel,yili):
#         self.madel = madel
#         self.yili = yili
#     def get_info(self):
#         return f"avto model {self.madel}, avto yili {self.yili}"
    
# class Avto(Mersedes):
#     def __init__(self, madel, yili,rang,probeg):
#         super().__init__(madel, yili)
#         self.rang = rang
#         self.probeg = probeg
#     def info(self):
#         return f"{self.get_info()} va rangi - {self.rang}, probeg {self.probeg}"

# s = Avto("mersedes v34",1994,"qora","1200")
# print(s.info())
# # 2

# class Bola:
#     def __init__(self,maktab):
#         self.maktab = maktab
#     def get_info(self):
#         return f"Maktab nomi {self.maktab}"
# class Ota(Bola):
#     def __init__(self, maktab,ism,yosh):
#         super().__init__(maktab)
#         self.ism = ism
#         self.yosh = yosh
#     def info(self):
#         return f"{self.get_info()} va uning ismi {self.ism} va yoshi {self.yosh}"
# bola1 = Ota("4-son","ALi",14)
# print(bola1.info())
# # 3
# class Hayvon:
#     def __init__(self,T):
#         self.t = T
#     def get_info(self):
#         return f"Hayvon turi {self.t}"
    
# class IT(Hayvon):
#     def __init__(self, T,yoshi):
#         super().__init__(T)
#         self.yoshi = yoshi
#     def get(self):
#         return f"IT  yoshi {self.yoshi} va u {self.t} turiga mavjud"

# a = IT("sut emizuvchilar",10)
# print(a.get())
# class Mushuk(Hayvon):
#     def __init__(self, T,yoshi):
#         super().__init__(T)
#         self.yoshi = yoshi
#     def get(self):
#         return f" mushuk yoshi {self.yoshi} va u {self.t} turiga mavjud"


# a = Mushuk("sut emizuvchilar",10)
# print(a.get())

# # 4

# class Avto:
#     def __init__(self,model):
#         self.model = model
#     def info(self):
#         return f"Avto modeli {self.model}"
# class Qayta(Avto):
#     def __init__(self, model,probegi,rang,yili):
#         super().__init__(model)
#         self.probegi = probegi
#         self.rang = rang
#         self.yili = yili
#     def get_info(self):
#         return f"avto nomi {self.model}, probegi {self.probegi}, rangi {self.rang} va yili {self.yili}"
# car1 = Qayta("cobalt",2132,"qora",2025)
# print(car1.get_info())

# 5 
# class Talaba:
#     def __init__(self,t_i,t_s,kursi):
#         self.t_i = t_i
#         self.t_s = t_s
#         self.kursi = kursi
#     def get_student_info(self):
#         return f"talabning ismi {self.t_i}, tug'ilgan sanasi {self.t_2} va malumoti {self.malumot}"
    
# class Bakalarvr(Talaba):
#     def __init__(self,t_i, t_s, kursi,bakalarv):
#         super().__init__(t_i, t_s, kursi)
#         self.b_k = bakalarv
#         self.baza = []

#     def yukla(self):
#        malumotlar = [self.t_i,self.t_s,self.kursi,self.b_k]
#        for m in malumotlar:
#            self.baza.append(m)
    
#     def get_info(self):
#         stringg = "\n".join([i for i in self.baza])
#         return f"{self.b_k} nomli bakalavr  talabasi va uning malumotlari\n{stringg}"


# talaba = Bakalarvr("Salimbek","21/07/2011",'2',"Bakalavr talim turi")
# talaba.yukla()
# print(talaba.get_info())

# class Magistratura(Talaba):
#     def __init__(self,t_i, t_s, kursi,magistratura):
#         super().__init__(t_i, t_s, kursi)
#         self.magistratura = magistratura
#         self.baza = []

#     def yukla(self):
#        malumotlar = [self.t_i,self.t_s,self.kursi,self.magistratura]
#        for m in malumotlar:
#            self.baza.append(m)
    
#     def get_info(self):
#         stringg = "\n".join([i for i in self.baza])
#         return f"{self.b_k} nomli bakalavr  talabasi va uning malumotlari\n{stringg}"


# talaba = Bakalarvr("Salimbek","21/07/2011",'2',"Bakalavr talim turi")
# talaba.yukla()
# print(talaba.get_info())

# 6
# class Ustoz:
#     def __init__(self, ismi,t_yili,):
#         self.ismi = ismi
#         self.t_yili = t_yili
#     def get_info(self):
#         return f"o'qtuvchining ismi {self.ismi} va uning tug'ilgan yili"
# class Info(Ustoz):
#     def __init__(self, ismi, t_yili, fani):
#         super().__init__(ismi, t_yili)
#         self.fani = fani
#         self.royhat = []
#     def yukla(self):
#         malumotlar = [self.ismi, self.t_yili, self.fani]
#         self.royhat.append(malumotlar)
#     def information(self):
#         string = "\n".join(i for i in self.royhat)
#         return f"{self.get_info} va uning fani {self.fani}"
# add = Info("Temur","1988","matem")
# add.yukla()
# print(add.get_info())
# 7
# class Texnika:
#     def __init__(self,nomi):
#         self.nomi = nomi
#     def add_info(self):
#         return f"texnikaning nomi {self.nomi}"
# class Kompyuter(Texnika):
#     def __init__(self, nomi, malumotlari):
#         super().__init__(nomi)
#         self.malumotlari = malumotlari
#     def get_info(self):
#         return f"texnika nomi {self.nomi}, malumotalari {self.malumotlari}"

# get = Kompyuter("HP", "windows 10 pro, 256/4 GB")
# print(get.get_info())

# 8
# class Avto:
    #     def __init__(self,madel,yili):
#         self.madel = madel
#         self.yili = yili
#     def get_info(self):
#         return f"{self.madel} madeli va avto yili {self.yil}"
    
# class Moshina(Avto):
#     def __init__(self, madel, yili,rang,probeg):
#         super().__init__(madel, yili)
#         self.rang = rang
#         self.probeg = probeg
# #     def info(self):
# #         return f"mashina modeli {self.madel}, avto yili {self.yili}, avto rangi {self.rang} va avto probegi {self.probeg}"

# # car = Moshina("Kia",2025,"qora",1200)
# # print(car.info())
        
# # 9
# class Oqituvchi:
#     def __init__(self, fani):
#         self.fani = fani
#     def get_info(self):
#         return f"o'qitivchi fani {self.fani}"
# class Shaxs(Oqituvchi):
#     def __init__(self, fani,ismi,t_yili):
#         super().__init__(fani)
#         self.ismi = ismi
#         self.t_yili = t_yili
#     def get(self):
#         return f"Shaxs ismi {self.ismi} , fani {self.fani}, tug'ildan yili {self.t_yili}"

# add = Shaxs("math","Temur",1988)
# print(add.get())

# 10

# class Yukmashina:
#     def __init__(self,raqami,haydovchi):
#         self.raqami = raqami
#         self.haydovchi = haydovchi
#     def get_info(self):
#         return f"avto raqami {self.raqami} va hardovchi ismi {self.haydovchi}"
    
# class Mashina(Yukmashina):
#     def __init__(self, raqami, haydovchi,avtorusumi):
#         super().__init__(raqami, haydovchi)
#         self.avtorusumi = avtorusumi
#         self.royhat = []

#     def yukla(self):
#         malumotlar = [self.raqami,self.haydovchi,self.avtorusumi]
#         for i in malumotlar:
#             self.royhat.append(i)

#     def info(self):
#         string = "\n".join([a for a in self.royhat])
#         return f"avto malumotlar \n{string}"
    
# add = Mashina("023","Ali","kamaz")
# add.yukla()
# print(add.info())



# 11

# class Haribiyuchuvchi:
#     def __init__(self,model,tezlik,uchuvchi):
#         self.model=model
#         self.tezlik=tezlik
#         self.uchuvchi = uchuvchi
#     def get_info(self):
#         return f"uchuvchi ismi {self.uchuvchi}, u uchgan samaliyot {self.model}, tezlik {self.tezlik}"
# class Uchuvchi(Haribiyuchuvchi):
#     def __init__(self, model, tezlik, uchuvchi,Ayraport):
#         super().__init__(model, tezlik, uchuvchi)
#         self.ayraport = Ayraport
#         self.malumotlar = []
#     def tezlikqosh_ayir(self,v,minus):
#         s = self.tezlik+v-minus
#         return f"samaliyot tezliki {s}km/h"
#     def yukla(self):
#         malumot = [self.model,self.tezlik,self.uchuvchi]
#         for m in malumot:
#             self.malumotlar.append(m)
#         return f"samaliyot malumotlari \n{self.malumotlar}"

# add = Uchuvchi("f-12",0,"Jeyms Bond","angar-35")
# print(add.yukla())
# print(add.tezlikqosh_ayir(12000,10000))

# 12

# class Darslik:
#     def __init__(self,nomi):
#         self.nomi = nomi
#     def get_info(self):
#         return f"darslik nomi {self.nomi}"
# class Kitob(Darslik):
#     def __init__(self, nomi,sahifa_soni):
#         super().__init__(nomi)
#         self.sahifa_soni = sahifa_soni
#     def info(self):
#         return f"kitob nomi {self.nomi} , sahifa nomi {self.sahifa_soni}"
# add = Kitob("matematika","213")
# print(add.info())

# 13

class Hayvon:
    def __init__(self,nomi,yoshi):
        self.nomi = nomi
        self.yoshi = yoshi
    def info(self):
        return f""