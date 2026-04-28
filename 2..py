# while True:
#     n=input("Menyuni kiriting:")
#     if n=="stop":
#         break
# print("add    -> mahsulot qo‘shish")
# print("show   -> mahsulotlarni ko‘rish")
# print("buy    -> savatga qo‘shish")
# print("card   -> kartaga pul tashash")
# print("pay    -> sotib olish")
# print("stop   -> chiqish")
# with open('filename.txt','w')as fayl:
#     maxsulot=input("maxsulotni kiriting:")
#     narxi=int(input("Narximi kiriting:"))
#     fayl.write(f"{maxsulot}:{narxi}")
# with open('filename.txt','r') as fayl:
#

args=["cat", "elephant", "dog", "tiger"]
max_matn=args[0]
for i in args:
    if i>max_matn:
        max_matn=i
print(max_matn)

