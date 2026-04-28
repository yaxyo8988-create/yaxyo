# #1-topshiriq
# class Name:
#     def __init__(self,name):
#         self.name=name
#     def print1(self):
#         return f"Salom {self.name}"
# a = Name("Ali")
# print(a.print1())
from numbers import Number

#2-topshiriq
# class Car:
#     def __init__(self,brand,year):
#         self.brand=brand
#         self.year=year
#     def print1(self):
#         return f"Bu mashinaning brendi {self.brand}, u {self.year} yilda ishlab chiqarilgan"
# b=Car("Gentra",2020)
# print(b.print1())

#3-topshiriq
# class Book:
#     def __init__(self,title):
#         self.title=title
#     def  print1(self):
#         return  f"Assalomu aleykun bu kitobning nomi {self.title}"
# c=Book("Oq Kema")
# print(c.print1())

#4-topshiriq
# class Phone:
#     def __call__(self, num):
#         self.num = num
#     def print1(self):
#             return f"Bu {self.num}"
# d = Phone()
# d("Calling")
# print(d.print1())

#5-topshiriq
# class Person:
#     def __init__(self, ism, age):
#         self.ism = ism
#         self.age = age
#     def set_age(self, yangi_yosh):
#         if yangi_yosh > 0:
#             self.age = yangi_yosh
#         else:
#             print("Yosh manfiy bo'lishi mumkin emas!")
# odam = Person("Ali", 18)
# print(f"Eski yosh: {odam.age}")
# odam.set_age(19)
# print(f"Yangi yosh: {odam.age}")

#6-topshiriq
# class Rectangle:
#     def __init__(self, uzunlik, eni):
#         self.uzunlik = int(uzunlik)
#         self.eni = int(eni)
#     def print1(self):
#         return f"Bu shaklning Yuzasi: S={self.uzunlik * self.eni}"
# a = Rectangle(12, 5)
# print(a.print1())

#7-topshiriq
# class Circle:
#     def __init__(self,radius):
#         self.radius=radius
#     def print1(self):
#         return f"Bu aylaning Yuzi: S={3.14*self.radius}"
# a=Circle(4)
# print(a.print1())

#8-topshiriq
# class Employee:
#     def __init__(self,foyiz,nechi_marta):
#         self.foyiz=foyiz
#         self.nechi_marta=nechi_marta
#     def print1(self):
#         return f"Ishchining maoshi : P={(1+self.foyiz/100)*self.nechi_marta}"
# a=Employee(10,2)
# print(a.print1())

#9-topshiriq
# class Laptop:
#     def __init__(self,brand):
#         self.brand=brand
#     def print1(self):
#         return f"Bu leptopning brendi: {self.brand}"
# a=Laptop("HP")
# print(a.print1())

#10-topshiriq
# class Animals:
#     def __init__(self,turi,nomi):
#         self.turi=turi
#         self.nomi=nomi
#     def print1(self):
#         return f"Bu hayvonning turi {self.turi} nomi esa {self.nomi}"
# a=Animals("it","reks")
# print(a.print1())

#11-topshiriq
# class Animals:
#     def __init__(self,turi,nomi):
#         self.turi=turi
#         self.nomi=nomi
#     def print1(self):
#         return f"Bu hayvonning turi {self.turi} nomi esa {self.nomi}"
# a=Animals("it","reks")
# print(a.print1())
# class Cat(Animals):
#     def get_info(self):
#         return f"Bu hayvonning parodasi  {self.turi} nomi {self.nomi}"
# b=Cat("mushuk","mosh")
# print(b.print1())

# products = {
#     "olma": 12,
#     "banan": 0,
#     "apelsin": 7,
#     "mango": 2,
#     "uzum": 0
# }
# for i in products.values():
#     if i>=5:
#         print("Yetarli")
#     elif 0<i<5:
#         print("Kam")
#     else:
#         print("Sotuvda yoq")

#1-topshiriq
# while True:
#     number = input("Sonni kiriting:")
#     if number=="stop":
#         break
# print(number)
#


# with open("shop.txt","w") as fayl:
