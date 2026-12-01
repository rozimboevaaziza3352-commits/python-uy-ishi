# faylnomi = 'matn.txt'
# with open(faylnomi,'r') as fayl:
#     sozlar = fayl.read()
#     uzun_sozlar =[soz for soz in sozlar if len(soz) > 5]
# with open("natija.txt", "w") as f:
#     for soz in uzun_sozlar:
#         f.write(soz + "\n")
# yuqori_talabalar = []
# past_talabalar = []
# eng_yuqori_ball = None
# eng_yuqori_talaba = ""
#
# with open("talabalar.txt", "r") as f:
#     for qator in f:
#         qator = qator.strip()
#         if not qator:
#             continue
#
#         ism, ball_str = qator.split()
#         ball = int(ball_str)
#
#         if ball >= 80:
#             yuqori_talabalar.append((ism, ball))
#         else:
#             past_talabalar.append((ism, ball))
#
#         if eng_yuqori_ball is None or ball > eng_yuqori_ball:
#             eng_yuqori_ball = ball
#             eng_yuqori_talaba = ism
#
# with open("yuqori.txt", "w") as f:
#     for ism, ball in yuqori_talabalar:
#         f.write(f"{ism} {ball}\n")
#
# with open("past.txt", "w") as f:
#     for ism, ball in past_talabalar:
#         f.write(f"{ism} {ball}\n")
#
# if eng_yuqori_talaba:
#     print(f"Eng yuqori ball olgan talaba: {eng_yuqori_talaba} ({eng_yuqori_ball} ball)")
# else:
#     print("Faylda ma'lumot topilmadi.")

from collections import Counter
import string

with open("matn.txt", "r") as f:
    matn = f.read()

tozalangan = matn.translate(str.maketrans("", "", string.punctuation)).lower()
sozlar = tozalangan.split()

sanash = Counter(sozlar)

takroriy_sozlar = [soz for soz, soni in sanash.items() if soni > 1]

with open("takrorlar.txt", "w") as f:
    for soz in takroriy_sozlar:
        f.write(soz + "\n")

print("Tayyor! Takroriy so'zlar takrorlar.txt fayliga yozildi.")