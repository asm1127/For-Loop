# #1
# for sonlar in range(1,11):
#     print(sonlar)

# #2
# ismlar = ["Ali", "Vali", "Hasan", "Malika", "Zuhra"]
# print("Do'stlarim:")
#
# for s in ismlar:
#     print(f"Salom", s)

# #3
# for number in range(2, 101, 2):
#     if number % 2 == 0:
#         print(number)

# #4
# yigindi = 0
# for i in range(1,51):
#     yigindi += i
#
# print(f"1 + 2 + 3 + 4 + 5...........+ 50 =", yigindi)

# #5
# matn = input("Matn kiriting: ")
# uzunlik = 0
#
# for belgi in matn:
#   uzunlik += 1
# print(f"Matn uzunligi: {uzunlik} belgi")

# #6
# sanoq = 0
# print("1 dan 50 gacha 3 ga bo'linadigan sonlar:")
#
# for son in range(1, 51):
#   if son % 3 == 0:
#     print(son)
#     sanoq = sanoq + 1
# print("Jami:", sanoq, " ta son")

# #7
# m = input("Matn kiriting: ").lower()
# unlilar = "a e i o u а е ё и о у ы э ю я"
# hisob = 0
#
# for belgi in m:
#     if belgi in unlilar:
#         hisob += 1
# print(f"Jami unlilar : {hisob} ta")

# #8
# sonlar = [23, 67, 12, 89, 45, 34, 91, 56, 78]
# eng_katta_son = sonlar[0]
#
# for son in sonlar:
#     if son > eng_katta_son:
#         eng_katta_son = son
#         print(f"Yangi eng katta son: {eng_katta_son}")
# print(f"Listdagi eng katta son: {eng_katta_son}")

# #9
# son = input("Son kiriting: ")
# yigindi = 0
#
# for raqam in son:
#   if raqam.isdigit():
#     raqam = int(raqam)
#     yigindi += raqam
#
# print(f"{son} sonining raqamlari yig'indisi: {yigindi}")

# #10
# son = int(input("Sonni kiriting: "))
# if son < 0:
#     print("Manfiy sonning faktoriali topilmagan")
# else:
#     fakt = 1
#     for i in range(1, son + 1):
#         fakt *= i
#     print(son, "ning faktoriali =", fakt)