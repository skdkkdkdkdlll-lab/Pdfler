#Eli muellim PDF 5
#____________________________________________________
#Ev tapsiriqi: 1
#____________________________________________________

# sayi = int(input("nece ad daxil edeceksiniz: "))
# Adlar=[]
# for i in range(sayi):
#     gelen= input("Adi daxil edin: ")
#     Adlar.append(gelen)
# print("--- Daxil edilen adlar ---")
# for no,name in enumerate(Adlar,start=1):
#     print(no,":",name)

#____________________________________________________
#Ev tapsiriqi: 2
#____________________________________________________

# Qsay= int(input("Nece qiymet daxil edeceksen:"))
# Qiymetler=[]
# if Qsay > 0:
#     for i in range(Qsay):
#         qiymet= int(input("Ededleri daxil edin:"))
#         Qiymetler.append(qiymet)

#     print("Butun qiymetler:",Qiymetler)
#     print("Qiymetlerin cemi:",sum(Qiymetler))
#     print("Ortalam qiymet:",sum(Qiymetler)/Qsay)
#     print("En asagi qiymeq:",max(Qiymetler))
#     print("En yuksuk qiymet:",min(Qiymetler))
# else:
#     print("Say duzgun deyil")

#____________________________________________________
#Ev tapsiriqi: 3
# ___________________________________________________

# rengler=["red","blue","red","green","blue","red"]
# print("red sayi:",rengler.count("red"))
# print("blue sayi:",rengler.count("blue"))
# print("green sayi:",rengler.count("green"))

#____________________________________________________
#Ev tapsiriqi: 4
# ___________________________________________________

# Element=[]
# while True:
#     secim= int(input("1-Element elave et,2-Elemenenltleri goster,3-Elementleri sil,4-Siyahani temizle,5-cixis: "))
#     if secim == 1:
#         x = input("Element elave et:")
#         Element.append(x)
#     elif secim == 2:
#         print(Element)
#     elif secim == 3:
#         sil=input("Element daxil edin silsin: ")
#         if sil in Element:
#             Element.remove
#         else:
#             print("bul element yoxdur element bazasinda")
#     if secim == 4:
#         Element.clear()
#     elif secim == 5:
#         cixis=input("Eminsiniz[Y]/[N]").upper()
#         if cixis == "Y":
#             break
#     else:
#         print("Ancaq gosterilen ededleri daxil edin!")

#____________________________________________________
#Ev tapsiriqi: 5
#____________________________________________________

# Soz = input("soz daxil edin: ").strip()
# saitler=[]
# samitler=[]
# for i in Soz:
#     if i in "a,e,i,o,u":
#         saitler.append(i)
#     else:
#         samitler.append(i)
# print("Saitler: ",saitler)
# print("Samitler: ",samitler)

#____________________________________________________
#Ev tapsiriqi: 6
#____________________________________________________

# List = []
# for i in range(5):
#     x=input("Listeye daxil edeceyinlerini yaz: ")
#     List.append(x)
# List.reverse()
# print(List)
#
# List = []
# for i in range(5):
#     x=input("Listeye daxil edeceyinlerini yaz: ")
#     List.append(x)
# print(List[::-1])

#____________________________________________________
#Ev tapsiriqi: 7
#____________________________________________________

# list1=[1,2,3,4,5]
# list2=[4,5,6,7,8]
# for i in list1:
#     if i in list2:
#         print(i)
#____________________________________________________
#Ev tapsiriqi: 8
#____________________________________________________

# Musbet_ededler=[]
# Menfi_ededler=[]
# o=0
# for w in range(10):
#     ededler = list(map(int, input("Ededler daxil et: ").split()))
#     for i in ededler:
#         if i > 0:
#             Musbet_ededler.append(i)
#         if i < 0:
#             Menfi_ededler.append(i)
#         if i == 0:
#             o+=1
# print("Musbet ededler-",Musbet_ededler)
# print("Menfi ededler-",Menfi_ededler)
# print("Sifirlarin sayi-",o)

#____________________________________________________
#Ev tapsiriqi: 9
#____________________________________________________

# eded=int(input("istediyin gunun ededin daxil et: "))
# days=("bazar ertesi","Cersenbe axsami","Cersenbe","Cume axsami","Cume","Senbe","Bazar")
# if eded <= 7:
#     for i in days:
#         if eded == 1:
#             print(days[0])
#             break
#         elif eded == 2:
#             print(days[1])
#             break
#         elif eded == 3:
#             print(days[2])
#             break
#         elif eded == 4:
#             print(days[3])
#             break
#         elif eded == 5:
#             print(days[4])
#             break
#         elif eded == 6:
#             print(days[5])
#             break
#         elif eded == 7:
#             print(days[6])
#             break

#Ikinci variant olaraq:

# eded = list(map(int, input("istediyin gunun ededin daxil et: ").split()))
#
# days = ("bazar ertesi","Cersenbe axsami","Cersenbe","Cume axsami","Cume","Senbe","Bazar")
# for ededler in eded:
#     for gunler in days:
#         if days.index(gunler) + 1 == ededler:
#             print(gunler)

#____________________________________________________
#Ev tapsiriqi: 10
#____________________________________________________

# Qeyd_defteri=[]
# while True:
#     giris=int(input("1-Qeyd elave et,2-Qeydleri goster,3-Qeydleri sil,4-Qeyd axrar,5-Cixis: "))
#     if giris == 1:
#         elave=input("Qeyd elave et: ")
#         Qeyd_defteri.append(elave)
#     elif giris == 2:
#         for no,name in enumerate(Qeyd_defteri,start=1):
#             print(no,":",name)
#     elif giris == 3:
#         silinen_say = int(input("Nece qeyd sileceksiniz?:"))
#         print(Qeyd_defteri)
#         for i in range(silinen_say):
#             silinecek=int(input("silmek istediyini nomresini daxil ele:"))
#             Qeyd_defteri.pop(silinecek-1)
#             print(Qeyd_defteri)
#     elif giris == 4:
#         axtaris = input("Soz daxil edin: ")
#         if axtaris in Qeyd_defteri:
#             for k in Qeyd_defteri:
#                 if k == axtaris:
#                     print(k)
#         else :
#             print("Yoxdur bu soz!")
#     elif giris == 5:
#         print("Ozunuze yaxsi baxin Eli muellim")
#         break


#____________________________________________________
#Ev tapsiriqi:Cetin tapsiriq
#____________________________________________________
#burda tam programi ozun qur deyirsiz men onu menim yolumdan istifade etmeden  duzelt olaraq algiliyirem eger dediyniz bu deyilse mb biraz uzun du optimallasdiram me intasi yazacaq daha cox sey var

# ededler = []
# for i in range(10):
#     gelen = int(input("Ededleri daxil edin :"))
#     if gelen <= 0:
#         print("xais olunur 0 yada menfi daxil etmeyin!")
#     else:
#         if gelen not in ededler:
#             ededler.append(gelen)
#
# print(ededler)

#_______________________________________________














































































































