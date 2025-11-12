# # class Talaba:
# #     def __init__(self , ismi,yoshi,kursi):
# #         self.ismi = ismi
# #         self.yoshi = yoshi
# #         self.kursi = kursi

# #     def kursi_kotar(self):
# #         self.kursi +=1
# #         self.yoshi +=1
# #     def graduate_uni(self):
# #         bitirganmi = False
# #         if self.kursi == 4:
# #             bitirganmi = True
# #             return "Birtiruvchi talaba"
# #         else:
# #             return "hali o'qiydi"
# #     def get_student(self):
# #         return f"Talaba : {self.ismi} va uning yoshi {self.yoshi} da.{self.kursi} kursda taxsil oladi"

# # talaba1 = Talaba("Abdulla" ,20,2)
# # talaba1.kursi_kotar()
# # talaba1.kursi_kotar()

# # print(talaba1.get_student())
# # print(talaba1.graduate_uni())

# # ////////////////////////////////////////////////////////////////////////////////////////////////////////

# # class Dokon:
# #     def __init__(self,nomi,narxi):
# #         self.nomi = nomi
# #         self.narxi = narxi     
    
# #     def nom(self):
    
# #         return f"mahsulot nomi"
# #     def narxi_kotar(self):
# #         self.narxi += 1000
        
# #     def get_mahsulotlar(self):
# #         return f"XARID : {self.nomi} va uning narxi {self.narxi} so'm"

# # xarid1 = Dokon("olma",10000)
# # xarid1.narxi_kotar()

# # print(xarid1.get_mahsulotlar())
# # print(xarid1.narxi_kotar())





# # # def insert_table(self)

# # for i in range(1,11):
# #     if i%2==0:
# #         print(i)

# # word_menus = ["File","Insert" , "Design" , 'Layout']

# # for menu in word_menus:
# #     print(menu)


# # class Word:
# #     def __init__(self, fayl_nomi):
# #         self.fayl = fayl_nomi
# #         self.file = 'file'
# #         self.insert = 'insert'
# #         self.design = 'design'
# #         self.layout = 'layout'

# #     def files(self):
# #         return "File bolimidasiz"
    
# #     def inserts(self):
# #         return "Insert bolimidasiz"
    
# #     def designs(self):
# #         return "Design  bolimidasiz"
    
# #     def layouts(self):
# #         return "Layout bolimidasiz"
    

# # user1 = Word("python")

# # print(user1.files())
# # /////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# # maqsad: istalgan sinfga oquvchi qo'shish
# 1 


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


# # 10/13/2025 
# ////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


# class Kompyuter_shop:
#     def __init__(self, kompyuter, narxi):
#         self.kompyuter = kompyuter
#         self.narxi = narxi
#         self.kompyuterlar = []
#         self.narxlar = 0
#     def kompyuter_nomi(self):
#         return f"kompyuter nomi - {self.kompyuterlar} narxi"
        
#     def bilib_ol(self, k_name):
#         self.k_name = k_name
        
# 13/10/2025 
# //////////////////////////////////////////////////////////////////////////////////////////////////////////////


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
# print(kitob2.get_year(2025))
# print(kitob1.add_favorite())
# print(kitob2.add_favorite())




# ism = str(input("ism:"))
# print(f"ismda {len().set(ism)} ta harf bor")



