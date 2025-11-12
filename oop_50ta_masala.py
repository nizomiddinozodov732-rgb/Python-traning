# # # 1
# # # class Talaba:
# # #     def __init__(self,ismi,kursi):
# # #         self.ismi = ismi
# # #         self.kursi = kursi
# # #         self.baza = []
# # #         self.T = 0
# # #     def get_info(self):
# # #         return f"Talaba ismi - {self.ismi} va uning Kursi - {self.kursi}"
# # #     def add_student(self):
# # #         self.baza.append(self.ismi)
    
# # # talaba1 = Talaba("Abduvaid",2)
# # # talaba2 = Talaba("Abdumajid",3)
# # # print(talaba1.get_info())
# # # print(talaba2.get_info())

# # # # 2
# # # class Doira:
# # #     def __init__(self,Model, rang,yili):
# # #         self.Model = Model
# # #         self.rang = rang
# # #         self.yili = yili
# # #         self.Avtomobil_garaj = []
# # #         self.Mashina_soni = 0
# # #     def get_info(self):
# # #         return f"Mashina Modeli - {self.Model}, ranggi - {self.rang} va yili - {self.yili}"
# # #     def add_car(self):
# # #         self.Avtomobil_garaj.append(self.Model)

# # # Garaj1 =  Doira("Gentra","qora",2022)
# # # print(Garaj1.get_info())

# # # 17/10/2025 
# # # ///////////////////////////////////////////////////////////////////////////////////////////////////////////////////   
# # # 3


# # # import math
# # # class Doria:
# # #     def __init__(self,radius):
# # #         self.radius = radius
# # #         self.m = []
# # #     def get_info(self):
# # #         return f"Doira radiusi {self.radius} va uning uzunligi - {2*math.pi*self.radius} va uning uzunligi - {math.pi*(self.radius**2)}"
# # #     def add_pi(self):
# # #         self.m.append(self.radius)
# # # pi1 = Doria(3)
# # # print(pi1.get_info())

# # # 4

# # # class Hisoblash:
# # #     def __init__(self,son1, son2):
# # #         self.son1 = son1
# # #         self.son2 = son2
# # #     def ayir_qosh(self):
# # #         qoshish = self.son1+self.son2
# # #         ayirish = self.son1-self.son2
# # #         return f"birinchi ammallar son 1 = {self.son1} va son 2 = {self.son2}, qoshish - {qoshish}, ayirish - {ayirish}"
# # #     def bol_kop(self):
# # #         bol = self.son1/self.son2
# # #         kop = self.son1*self.son2
# # #         return f"va ikkinchi amallar son 1 = {self.son1} va son 2 = {self.son2}, bolish - {bol}, kopaytirish - {kop}"
# # # obyekt1 = Hisoblash(121,34)
# # # print(obyekt1.ayir_qosh(),obyekt1.bol_kop())

# # # 5

# # # class Talaba:
# # #     def __init__(self, baho):
# # #         self.baho = baho
# # #     def yanigilash(self, yangi_baho):
# # #         self.yangi_baho = yangi_baho
# # #         self.baho = self.yangi_baho
# # #     def malumot(self):
# # #         return f"oquvchining bahosi - {self.baho}"

# # # talaba1 = Talaba(5)
# # # talaba1 = Talaba(4)
# # # print(talaba1.malumot())
# # #  7

# # # class Ishchi:
# # #     def __init__(self, soatlik_oyligi, kelgan_kuni, ishlagan_soati):
# # #         self.soatlik_oyligi = soatlik_oyligi
# # #         self.kelagan_kuni = kelgan_kuni
# # #         self.ishlagan_soati = ishlagan_soati
# # #     def hisob(self):
# # #         hisob1 = self.soatlik_oyligi * self.ishlagan_soati * self.kelagan_kuni
# # #         return f"\nIshchi - {self.kelagan_kuni} kun keldi \nu {self.ishlagan_soati} - soat ishladi \nsoatlik maosh {self.soatlik_oyligi} \nuning oyligi - {hisob1}"
 
# # # ishchi1 = Ishchi(12500,20,6)
# # # print(ishchi1.hisob())

# # # 8
# # # class Bank_Hisobi:
# # #     def __init__(self, balans, qoshish, ayirish):
# # #         self.balans = balans
# # #         self.qoshish = qoshish
# # #         self.ayirish = ayirish
# # #     def hisobga_qosh(self):    
# # #         return f"hisobga - {self.qoshish} so'm qo'shildi va unda {self.balans + self.qoshish} so'm bor"
    
# # #     def hisobdan_ayir(self):
# # #         return f"hisobdan - {self.ayirish} so'm ayrildi va unda {self.balans - self.ayirish} so'm qoldi"
# # #     def hibdabor(self):
# # #         return f"hionda - {self.balans} so'm bor"
# # # Bank_Hisobi1 = Bank_Hisobi(200000,10000,23000)
# # # print(Bank_Hisobi1.hibdabor())
# # # print(Bank_Hisobi1.hisobga_qosh())
# # # print(Bank_Hisobi1.hisobdan_ayir())

# # # 9

# # # class Kitob:
# # #     def __init__(self, kitob_nomi, kitob_muallifi, kitob_sahiflari):
# # #         self.k_n = kitob_nomi
# # #         self.k_m = kitob_muallifi
# # #         self.k_s = kitob_sahiflari
# # #     def give_info(self):
# # #         return f"Kitob nomi - {self.k_n}\nKitob muallifi - {self.k_m}\nKitob sahifalari son - {self.k_s}"

# # # kitob_1 = Kitob("Sariq devni minib", "Xudoyberdi To'xtabayev",'236')
# # # print(kitob_1.give_info())

# # # 10

# # # class Avtomobil:
# # #     def __init__(self, vaqt, tezlik):
# # #         self.vaqt = vaqt
# # #         self.tezlik = tezlik
# # #     def masofa_hisobla(self):
# # #         masofa = self.vaqt * self.tezlik
# # #         return f"Avtomobil - {self.tezlik}km/h tezlik bilan {self.vaqt} soat yurdi va u jami {masofa}km bosib o'tdi"
# # # avto_1 = Avtomobil(2,60)
# # # print(avto_1.masofa_hisobla())

# # # 20/10/2025
# # # /////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# # # 1
# # # class Student:
# # #     def __init__(self, name, age, ball):
# # #         self.name = name
# # #         self.age = age
# # #         self.ball = ball
# # #     def get_info(self):
# # #         return f"Talaba ismi {self.name}, uning yoshi {self.age} va uning bahosi {self.ball}"

# # # talab = Student("Ali",15,9)
# # # print(talab.get_info())

# # # 2
# # # class Doira:
# # #     def __init__(self,Model, rang,yili):
# # #         self.Model = Model
# # #         self.rang = rang
# # #         self.yili = yili
# # #         self.Avtomobil_garaj = []
# # #         self.Mashina_soni = 0
# # #     def get_info(self):
# # #         return f"Mashina Modeli - {self.Model}, ranggi - {self.rang} va yili - {self.yili}"
# # #     def add_car(self):
# # #         self.Avtomobil_garaj.append(self.Model)

# # # Garaj1 =  Doira("Gentra","qora",2022)
# # # print(Garaj1.get_info())

# # # 3

# # # class Bank_Hisobi:
# # #     def __init__(self, balans, qoshish, ayirish):
# # #         self.balans = balans
# # #         self.qoshish = qoshish
# # #         self.ayirish = ayirish
# # #     def hisobga_qosh(self):    
# # #         return f"hisobga - {self.qoshish} so'm qo'shildi va unda {self.balans + self.qoshish} so'm bor"
    
# # #     def hisobdan_ayir(self):
# # #         return f"hisobdan - {self.ayirish} so'm ayrildi va unda {self.balans - self.ayirish} so'm qoldi"
# # #     def hibdabor(self):
# # #         return f"hionda - {self.balans} so'm bor"
# # # Bank_Hisobi1 = Bank_Hisobi(200000,10000,23000)
# # # print(Bank_Hisobi1.hibdabor())
# # # print(Bank_Hisobi1.hisobga_qosh())
# # # print(Bank_Hisobi1.hisobdan_ayir())

# # # 4
# # # class Dokon:
# # #     def __init__(self,nomi,bahosi,):
# # #         self.nomi = nomi
# # #         self.bahosi= bahosi
# # #         self.mahsulotral = []
# # #     def mahsulot_qosh(self):
# # #         self.add = (self.nomi,self.bahosi)
# # #         self.mahsulotral.append(self.add)
# # #     def get_info(self):
# # #         return f"Mahsulotlar \n {self.mahsulotral}"    

# # # m = Dokon("olma",200)
# # # m = Dokon("suv",3000)
# # # print(m.mahsulot_qosh)
# # # print(m.get_info())


# # # 22/10/2025
# # # //////////////////////////////////////////////////////////////////////////////////////////

# # # 5
# # # class Kompaniya:
# # #     def __init__(self,ismi,T_k):
# # #         self.ismi = ismi
# # #         self.T_k = T_k
# # #         self.List = []

# # #     def qosh(self):
# # #         self.jamlamma = self.ismi,self.T_k
# # #         self.List.append(self.jamlamma)  
# # #         return self.List

# # # i1 = Kompaniya("G'ani","19/2/1991")
# # # i2 = Kompaniya("Abbos","23/3/2000")
# # # i3 = Kompaniya("ALi","19/2/2000")
# # # print(i1.qosh())
# # # print(i2.qosh())
# # # print(i3.qosh())
# # # print(i1.ayir(1))

# # # ////////////////////////////////////////////////////////////////////////////////////

# # # class Talaba:
# # #     def __init__(self, ismi, sinfi):
# # #         self.ismi = ismi
# # #         self.sinfi = sinfi
    
# # #     def get_student_info(self):
# # #         return f"Talaba ismi: {self.ismi} Talaba sinfi: {self.sinfi}"

# # # class Maktab:
# # #     def __init__(self , maktab_nomi , sinflar):
# # #         self.maktab_nomi = maktab_nomi
# # #         self.sinflar = sinflar
# # #         self.talaba_soni = 0
# # #         self.talabalar = []

# # #     def add_student(self , ismi , sinfi):

# # #         self.sinfi = sinfi
# # #         students = Talaba(ismi, sinfi)
# # #         self.talabalar.append(students) 
# # #         self.talaba_soni+=1

# # #     def malumot_ber(self, which_class):

# # #         self.which_class = which_class
# # #         student = "\n".join([tolib.get_student_info() for tolib in self.talabalar])
# # #         return f"{self.maktab_nomi} - maktabda {self.sinflar} - sinfda ta'lim oluvchi \n{student}"
    
# # # maktab_1 = Maktab("2", 8)

# # # maktab_1.add_student("Abduvaid",8)
# # # maktab_1.add_student("Abdumajid",8)
# # # maktab_1.add_student("Jamshid",9)
# # # maktab_1.add_student("Ro'za",10)

# # # maktab_2 = Maktab("1",7)
# # # maktab_2.add_student("Nizomjon",7)

# # # maktab_2.add_student("Salimbek",7)
# # # # print(maktab_1.malumot_ber(8))



# # # 6

# # # class Moshina:
# # #     def __init__(self,model, tezlik, qoshish, ayirish):
# # #         self.tezlik = tezlik
# # #         self.qoshish = qoshish
# # #         self.ayirish = ayirish
# # #         self.model = model
# # #     def qosh(self):    
# # #         return f"avtomobil rusumi - {self.model} tezlik - {self.qoshish} unga qo'shildi - {self.tezlik + self.qoshish}km/h"
    
# # #     def ayir(self):
# # #         return f"avtomobil rusumi - {self.model} tezlik - {self.ayirish} undan ayirildi - {self.tezlik - self.ayirish}km/h"
# # #     def info(self):
# # #         return f"avtomobil rusumi - {self.model} tezlik - {self.tezlik}km/h"
# # # B1 = Moshina("cobalt",20,10,23)
# # # print(B1.info())
# # # print(B1.qosh())
# # # print(B1.ayir())

# # # 7
# # # import time
# # # class Telefon:
# # #     def __init__(self,nom,brend,zaryad):
# # #         self.nom = nom
# # #         self.brend = brend
# # #         self.zaryad = zaryad
# # #     def zaryadla(self):
# # #         while True:
# # #             self.zaryad+=1
# # #             time.sleep(3)
# # #             print(f"Telefoninggiz zaryadi {self.zaryad}% va u - {((100-self.zaryad)*5)/60} minutda to'ladi")
# # #             if self.zaryad == 100:
# # #                 break
# # #     def get_info(self):
# # #         return f"Telefon nomi - {self.nom}, brend - {self.brend}, quvvati {self.zaryad}"

# # # tel1 = Telefon("a12","Samsung",5)

# # # print(tel1.get_info())
# # # print(tel1.zaryadla())
# # # 8
# # # class Oqituvchi:
# # #     def __init__(self,ism,fan,tajriba):
# # #         self.ism = ism
# # #         self.fan = fan
# # #         self.tajriba = tajriba
# # #     def get_info(self):
# # #         return f"O'qituvchi ismi {self.ism} va uning fani - {self.fan} uning tajribasi {self.tajriba}"
    
# # # o1 = Oqituvchi("Gulbadan","ona-tili","o'rta")
# # # print(o1.get_info())
# # # 9

# # # class Kompyuter:
# # #     def __init__(self,ram,hdd,cpu):
# # #         self.ram = ram
# # #         self.hdd = hdd
# # #         self.cpu = cpu
# # #     def info(self):
# # #         return f"kompyuter rami {self.ram} va qattiq disk {self.hdd} video karta {self.cpu}"
    
# # # cpu1 = Kompyuter("4gb","palon-palon","piston-piston")
# # # print(cpu1.info())

# # # 10
# # # class Sinf:
# # #     def __init__(self,ismsharif):
# # #         self.ismsharif = ismsharif
# # #         self.royhat = []
# # #         self.son = 0
# # #     def get_info(self):
# # #         return f"oquvchi ismi va familyasi {self.ismsharif}"
# # #     def qosh(self):
# # #         s = "\n".join([tolib.get_info() for tolib in self.royhat])
# # #         # self.royhat.append(self.ismsharif)
# # #         # self.son+=1
# # #         return f"Sinfda {self.son} ta o'quvchi bor va ular \n {self.royhat} {s}"

# # # t1 = Sinf("O.Abduvaid")
# # # t1 = Sinf("O.Ali")
# # # t1 = Sinf("O.Axror")
# # # print(t1.qosh())
# # # # print(t1.info())


# # # 12

# # # class Maktab:
# # #     def __init__(self,sinflar):
# # #         self.sinflar = sinflar
# # #         self.royhat = []
# # #     def sinf_qosh(self):
# # #         self.royhat.append(self.sinflar)
# # #         clases = "\n".join(self.royhat)
# # #         return f"Bu maktabda {clases} - sinf bor"
    
# # # m_1 = Maktab("8-b")
# # # m_1 = Maktab("8-a")
# # # print(m_1.sinf_qosh())

# # # 16
# # class Hayvon:
# #     def __init__(self,ism,tur):
# #         self.ism = ism
# #         self.tur = tur
# #     def get_info(self):
# #         return f"Hayvonning ismi {self.ism} va u {self.tur} - turiga mansub"

# # Hayvon1 = Hayvon("kit","sut_emizuvchilar")
# # print(Hayvon1.get_info())

# # # 17
# # class Uy:
# #     def __init__(self,manzil,xonalar):
# #         self.manzil = manzil
# #         self.xonalar = xonalar
# #     def info(self):
# #         return f"uyning manzili - {self.manzil} va undaki xonalar soni {self.xonalar}"
    
# # y1 = Uy("3/13","3")
# # print(y1.info())

# # # 18
# # class shaxs:
# #     def __init__(self,ismi,familyasi,yoshi,tugilgansanasi):
# #         self.ismi = ismi
# #         self.familyasi = familyasi
# #         self.yoshi = yoshi 
# #         self.tugilgansanasi = tugilgansanasi
# #     def info(self):
# #         return f"ismi - {self.ismi}, familyasi - {self.familyasi}, yoshi - {self.yoshi}, tugilgansanasi - {self.tugilgansanasi}"

# # shaxs1=shaxs("Nizomjon","Ozodov","15","15.05.2011")
# # print(shaxs1.info())

# # # 19
# # class sportchi:
# #     def __init__(self,ism,sport,natija):
# #         self.ism = ism
# #         self.sport = sport
# #         self.natija = natija
        
# #     def info(self):
# #         return f"ismi - {self.ism}, sport - {self.sport}, natija - {self.natija}"
    
# # v2 = sportchi("salim","tennis","yomon")

# # print(v2.info())

# # 20

# # class Stadiyon:
# #     def __init__(self,Sportturi,ismi,tk):
# #         self.Sportturi = Sportturi
# #         self.ismi = ismi
# #         self.tk = tk
# #         self.royhat = []
# #     def Malumot_yukla(self):
# #         jamlamma = Stadiyon(self.Sportturi,self.ismi,self.tk)
# #         self.royhat.append(jamlamma)
# #         return f"ishchining malumotlari {self.royhat}"
# #     def Malumot_ochir(self):
# #         self.royhat = " f"
# #         return f"qoldi {self.royhat} "
# #     def get_info(self):
# #         return f"Sportichining ismi {self.ismi} va uning sport turi {self.Sportturi} va u {self.tk} sanada tug'ilgan"

# # sportchi_1 = Stadiyon("football","A.Khusanov","12/2/2025")

# # print(sportchi_1.get_info())
# # print(sportchi_1.Malumot_ochir())

# # 32


# # class Restoran:
# #     def __init__(self,restaran):
# #        self.restaran = restaran
# #        self.menu = []

# #     def info(self):
# #         return f"bizning royhatda {self.taom} mavjud"
    
# #     def menuga_qosh(self,taom):
# #         self.menu.append(taom)
        
# #     def get(self):
# #         taomlar = "\n".join([t for t in self.menu])
# #         return f"{self.restaran} menusida quyidagilar mavjud {taomlar}"
    
# # t2 = Restoran("Saltanat")
# # t2.menuga_qosh("Osh")
# # t2.menuga_qosh("Kabob")

# # print(t2.get())

# # 11/3/2025
# # ///////////////////////////////////////////////////////////////////////////////////

# # 33
# # class Kompyuter:
# #     def __init__(self,kompyuter):
# #         self.kompyuter = kompyuter
# #         self.dasturlar_r = []

# #     def dastur_yukla(self,yangi_dastur):
# #         self.dasturlar_r.append(yangi_dastur)

# #     def get_info(self):
# #         royhat = "\n".join(i for i in self.dasturlar_r)
# #         return f"Qurilma nomi - {self.kompyuter} va unda quyidgi dasturlar mavjud \n {royhat}"

# # D = Kompyuter("HP windows 11")
# # D.dastur_yukla("Telegram")
# # D.dastur_yukla("MUSIC player")
# # print(D.get_info())
    
# # 34
# # class Dastur:
# #     def __init__(self,dastur):
# #         self.dastur = dastur
# #         self.malumotlar = []

# #     def add_info(self,nva):
# #         self.malumotlar.append(nva)
# #     def get_info(self):
# #         p = "\n".join([e for e in self.malumotlar])
# #         return f"{self.dastur} - nomli dastur,\nUning malumotari - {p}"
    
# # a = Dastur("facebook")
# # a.add_info("facebook 2.3004 MarkSukerberk")
# # a.add_info("w,w,w")
# # print(a.get_info())

# # 35
# class Bank:
#     def __init__(self,bank_nomi):
#         self.bank_nomi = bank_nomi
#         self.m_royhat = []
#     def add(self,mijoz):
#         self.m_royhat.append(mijoz)
#     def get(self):
#         s = "\n".join(i for i in self.m_royhat)
#         return f"kelib ketuvchi mijozlar - {s}"



# a = Bank("Xalqbank")
# a.add_info("salimbek")
# a.add_info("w")
# print(a.get())

# 37
# class Sinf:
#     def __init__(self,darsjadval):
#         self.darsjadval = darsjadval
#         self.fan_royhat = []
#     def add(self,darslik):
#         self.fan_royhat.append(darslik)
#     def get(self):
#         s = "\n".join(i for i in self.fan_royhat)
#         return f"darsliklar \n{s}"

# a = Sinf("8-b")
# a.add("ona_tili")
# a.add("ota_tili")
# print(a.get())

# # 38
# class Sinf:
#     def __init__(self,darsjadval):
#         self.darsjadval = darsjadval
#         self.fan_ustoz = []
#     def add(self,darslik):
#         self.fan_ustoz.append(darslik)
#     def get(self):
#         s = "\n".join(i for i in self.fan_royhat)
#         return f"darsliklar \n{s}"

# a = Sinf("8-b")
# a.add("ona_tili - gulbadan")
# a.add("matematik - temur")
# print(a.get())

# 39

# class Talaba:
#     def __init__(self, ismi, sinfi):
#         self.ismi = ismi
#         self.sinfi = sinfi
    
#     def get_student_info(self):
#         return f"Talaba ismi: {self.ismi} Talaba sinfi: {self.sinfi}"

# class Maktab:
#     def __init__(self , maktab_nomi , sinflar):
#         self.maktab_nomi = maktab_nomi
#         self.sinflar = sinflar
#         self.talaba_soni = 0
#         self.talabalar = []

#     def add_student(self , ismi , sinfi):

#         self.sinfi = sinfi
#         students = Talaba(ismi, sinfi)
#         if self.sinfi == 8:
#             self.talabalar.append(students) 
#             self.talaba_soni+=1

#     def malumot_ber(self, which_class):

#         self.which_class = which_class
#         student = "\n".join([tolib.get_student_info() for tolib in self.talabalar])
#         return f"{self.maktab_nomi} - maktabda {self.sinflar} - sinfda ta'lim oluvchi \n{student}"
    
# maktab_1 = Maktab("2", 8)

# maktab_1.add_student("Abduvaid",8)
# maktab_1.add_student("Abdumajid",8)
# maktab_1.add_student("Jamshid",9)
# maktab_1.add_student("Ro'za",10)

# maktab_2 = Maktab("1",7)
# maktab_2.add_student("Nizomjon",7)

# maktab_2.add_student("Salimbek",7)
# print(maktab_1.malumot_ber(8))
# 40

# class Mijoz:
#     def __init__(self,ismi):
#         self.ismi = ismi
#     def get_info(self):
#         return f"Mijoz ismi - {self.ismi}"
# class Xarid:
#     def __init__(self,x_nomi):
#         self.x_nomi = x_nomi
#     def get_object(self):
#         return f"Mijoz xaridi {self.x_nomi}"
# class Dokon:
#     def __init__(self,dokon_nomi):
#         self.dokon_nomi = dokon_nomi
#         self.royhat = []
#         self.m_royhat = []
#     def add_mijoz(self,ismi):
#         mijoz = Mijoz(ismi)
#         self.m_royhat.append(mijoz)
#     def add__obejcet(self,x_nomi):
#         xaridlar = Xarid(x_nomi)
#         self.royhat.append(xaridlar)
#     def get_info_human(self):
#         human_join = "\n".join([i.get_info() for i in self.m_royhat])
#         return f"{self.dokon_nomi} - nomli dokon \n{human_join }\n"
#     def get_info_object(self):
#         object_join = "\n".join([i.get_object() for i in self.royhat])
#         return f"{self.dokon_nomi} - nomli dokonda {object_join} ni  xarid qildi "
    
# abs1 = Dokon("magnit")
# abs1.add_mijoz("Salimbek")
# abs1.add__obejcet("COCA COLA")
# print(abs1.get_info_human())
# print(abs1.get_info_object())

# 41

# class Teatr:
#     def __init__(self,teatr):
#         self.teatr = teatr
#         self.kino_royhat = []
#     def add(self,kino):
#         self.kino_royhat.append(kino)
#     def get(self):
#         joiin = "\n".join([i for i in self.kino_royhat])
#         return f"{self.teatr} nomli kinoteatrda {joiin} nomli filmlar mavjud"

# movie = Teatr("O'zbekiston milliy kino teatr")
# movie.add("Kelinlar qo'zg'aloni")
# print(movie.get())

# 42

# class Spektakl:
#     def __init__(self , nom , muallif , davomiylik):
#         self.nom = nom
#         self.muallif = muallif
#         self.davomiylik = davomiylik
#     def malumot(self):
#         return f"'{self.nom}' , muallifi {self.muallif} , {self.davomiylik} davom qiladi"
    
# class Spektakl_qosh:
#     def __init__(self ):
#         self.royhat = []
#     def add_spektakl(self , nom , muallif , davomiylik):
#         spektakl = Spektakl(nom , muallif , davomiylik)
#         self.royhat.append(spektakl)
#     def info(self):
#         chiqar = '\n'.join([i.malumot() for i in self.royhat])
#         return f'Spektakllar: \n{chiqar}\n'

# teatr1 = Spektakl_qosh()
# teatr1.add_spektakl("Kelinlar qo'zg'aloni" , 'Salim' , 1.5)
# print(teatr1.info())                                                             

# 43

# class Qishloq:
#     def __init__(self,qishloq):
#         self.qishloq = qishloq
#         self.royhat = []
#     def add(self,uylar):
#         self.royhat.append(uylar)
#     def get(self):
#         ss = "\n".join([i for i in self.royhat])
#         return f"{self.qishloq} - nomli qishloqda \n{ss}\nlar bor"

# q = Qishloq("Ovshar")
# q.add("3-uy")
# print(q.get())

# # 44
# class Bankomat:
#     def __init__(self,bankomat):
#         self.bankomat = bankomat
#         self.pul_miqdor = 0
#     def add(self,bankhisob):
#         self.pul_miqdor+=bankhisob
#         return f"bankhisobiga {bankhisob} - so'm qoshildi va {self.pul_miqdor} - so'm mavjud"
#     def ayir(self,bankhisob):
#         self.pul_miqdor-=bankhisob
#         return f"bankhisobidan {bankhisob} - so'm ayrildi va {self.pul_miqdor} - so'm mavjud"
#     def get(self):
#         return f"bank hisobida {self.pul_miqdor} mavjud"

# s = Bankomat("1 - bankomat")
# s.add(3000000)
# s.ayir(1000)
# print(s.get())

# 45
# class Kitob:
#     def __init__(self, kitob_nomi, kitob_muallifi, kitob_sahiflari):
#         self.k_n = kitob_nomi
#         self.k_m = kitob_muallifi
#         self.k_s = kitob_sahiflari
#         self.r = []
#     def add(self):
#         self.r.append(self.k_n,self.k_m,self.k_s)
#     def give_info(self):
#         s = "\n".join([i for i in self.r])

#         return f"Kitob nomi Kitob muallifi va Kitob sahifalari soni{s}"

# kitob_1 = Kitob("Sariq devni minib", "Xudoyberdi To'xtabayev",'236')
# print(kitob_1.give_info())
# 46


# class Talaba:
#     def __init__(self, ismi, sinfi):
#         self.ismi = ismi
#         self.sinfi = sinfi
    
#     def get_student_info(self):
#         return f"Talaba ismi: {self.ismi} Talaba sinfi: {self.sinfi}"

# class Maktab:
#     def __init__(self , maktab_nomi , sinflar):
#         self.maktab_nomi = maktab_nomi
#         self.sinflar = sinflar
#         self.talaba_soni = 0
#         self.talabalar = []

#     def add_student(self , ismi , sinfi):

#         self.sinfi = sinfi
#         students = Talaba(ismi, sinfi)
#         if self.sinfi == 8:
#             self.talabalar.append(students) 
#             self.talaba_soni+=1

#     def malumot_ber(self, which_class):

#         self.which_class = which_class
#         student = "\n".join([tolib.get_student_info() for tolib in self.talabalar])
#         return f"{self.maktab_nomi} - maktabda {self.sinflar} - sinfda ta'lim oluvchi \n{student}"
    
# maktab_1 = Maktab("2", 8)

# maktab_1.add_student("Abduvaid",8)
# maktab_1.add_student("Abdumajid",8)
# maktab_1.add_student("Jamshid",9)
# maktab_1.add_student("Ro'za",10)

# maktab_2 = Maktab("1",7)
# maktab_2.add_student("Nizomjon",7)

# maktab_2.add_student("Salimbek",7)
# print(maktab_1.malumot_ber(8))

# 11/7/2025
# ///////////////////////////////////////////////////////////////////////////////////////////////////////////
# 47


# # 49
# class Shartnoma:
#     def __init__(self,shartnoma_nomi,shartnoma_sanasi):
#         self.sh_n = shartnoma_nomi
#         self.sh_s = shartnoma_sanasi
#     def get_info(self):
#         return f"sharnoma nomi {self.sh_n} va u {self.sh_s} - sanada tuzildi"

# class Firma:
#     def __init__(self,firma):
#         self.firma = firma
#         self.royhat = []
#     def yukla(self,shartnoma_nomi,shartnoma_sanasi):
#         h = Shartnoma(shartnoma_nomi,shartnoma_sanasi)
#         self.royhat.append(h)
#     def info_ber(self):
#         s = "\n".join(i.get_info() for i in self.royhat)
#         return f"shartnomalar \n{s}"

# sh1 = Firma("Taxta")
# sh1.yukla("yuksalish","11/7/2025")
# print(sh1.info_ber())

# 50
# class Ishtirokchi:
#     def __init__(self,ishtirokchilar):
#         self.i = ishtirokchilar
#     def get_info(self):
#         return f"ishtirokchilar {self.i}"
        
# class Loyiha:
#     def __init__(self,loyiha):
#         self.loyiha = loyiha
#         self.royhat = []    
#     def qosh(self,ishtirokchilar):
#         h = Ishtirokchi(ishtirokchilar)
#         self.royhat.append(h)
#     def info(self):
#         ss = "\n".join(a.get_info() for a in self.royhat)
#         return f"loyiha nomi {self.loyiha} va ishtirokchilar \n{ss}"
# i1 = Loyiha("A.X.V")
# i1.qosh("Ozodov Nizomjon")
# print(i1.info())

# 44
# /////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# import time
# class Bankomat:
#     def __init__(self,bankomat,karta_hisob = 0):
#         self.bankomat = bankomat
#         self.Karta_hisob = karta_hisob
#         self.h_p_q_s = []
#         self.h_p_a_s = []
#     def toldir(self,summa):
#         ab = self.Karta_hisob+summa
#         s = f"Sizning hisobingizga {summa} - so'm qo'shildi va {ab} - so'm bor va sanasi\n   {time.localtime()}"
#         self.h_p_q_s.append(s)

#     def ayir(self,sum):
#         ae = self.Karta_hisob-sum
#         a = f"Sizning hisobingizdan {sum} - so'm ayrildi va  {ae} - so'm qoldi va sanasi\n   {time.localtime()}"
#         self.h_p_a_s.append(a)

#     def get_info(self):
#         pul_ayir = "\n".join([i for i in self.h_p_a_s])
#         pul_qosh = "\n".join([e for e in self.h_p_q_s])
#         return f"{self.bankomat}\nsizning hisobingizdan quydagi sanalarda pul yechildi\npul qo'shilgan sanalar {pul_qosh}\npul olingan sanalar {pul_ayir}"
    
# Bankomat1 = Bankomat("Xalq banki nomidagi 2 - bankomat",10000000)
# Bankomat1.toldir(1000000)
# Bankomat1.ayir(200000)
# print(Bankomat1.get_info())