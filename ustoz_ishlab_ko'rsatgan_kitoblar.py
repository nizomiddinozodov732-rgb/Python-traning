# # 13/10/2025 
# # //////////////////////////////////////////////////////////////////////////////////////////////////////////////

# class Book:
#     def __init__(self, book_name, book_author, book_year):
#         self.name = book_name
#         self.author = book_author
#         self.year = book_year
#         self.yoqimlilar = []

#     def get_info(self):
#         return f"Kitob nomi: {self.name} \n Kitob yozuvchisi : {self.author} \n Kitob yozilgan yil : {self.year}"
#     def get_year(self, yil):
#         self.yil = yil
#         return f"Kitob yozilganiga {self.yil - self.year} yil bo'ldi"
#     def add_favorite(self):
#         self.yoqimlilar.append(self.name)
#         return f"Menga yoqgan kitob {self.yoqimlilar} va u haqida to'liq ma'lumot \n {self.get_info()} \n{self.get_year(2025)}"

# kitob1 = Book("Al - Jabr", "Al-Xorazmiy", 800)
# kitob2 = Book("Sariq devni minib", "Xudoyberdi To'xtabayev", 1995)
# print(kitob1.get_year(2025))
# # print(kitob2.get_year(2025))
# print(kitob1.add_favorite())
# # print(kitob2.add_favorite())

# # ////////////////////////////////////////////////////////////////////////////////////////////////////////////////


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




# 20/10/2025 
# //////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


# class Hisobraqam:
#     def __init__(self,balans = 0):
#         self.balans = balans
    
#     def pul_qosh(self,pul_miqdori):
#         self.pul_miqdori = pul_miqdori
#         self.balans += self.pul_miqdori
#         return f"Sizning hisobda {self.balans} miqdorda pul bor va yana qo'shildi {self.pul_miqdori}"
#     def pul_ol(self,qiymati):
#         self.qiymati = qiymati
#         if self.balans < self.qiymati:
#             return f"{self.qiymati - self.balans} cha pul yetmaydi"
#         else:
#             self.balans -= self.qiymati
#             return f"Sizning hisobda {self.balans} miqdorda pul bor va yechib olindi {self.pul_miqdori}"
        
#     def hisobot_ber(self):
#         return f"Hozirda sizning hisobingizda {self.balans} miqdorda pul bor {self.qiymati}"
    
# jamshid = Hisobraqam(150)
# print(jamshid.pul_qosh(20))
# print(jamshid.pul_ol(160))
# print(jamshid.hisobot_ber())
