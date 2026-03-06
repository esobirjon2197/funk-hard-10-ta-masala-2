
# 11-m
def gapni_tekshir(matn):
    if matn[0].isupper() and matn.endswith("."):
        return "To‘g‘ri gap"
    else:
        return "Xato format"


print(gapni_tekshir("Salom dunyo."))
print(gapni_tekshir("salom dunyo"))


# 12-m
def email_tekshir(email):
    if "@" in email and "." in email:
        return "Email to'g‘ri"
    else:
        return "Email noto‘g‘ri"

x = email_tekshir("SSSSSSSSSH@jGFKjewgkg.")
print(x)


# 13-m
def ism(i):
    if len(i) > 3:
        return "Juda qisqa"
    elif 3 < len(i) <= 10:
        return "Normal"
    else:
        return "Juda uzun"

x = ism("Sobirjon")
print(x)


# 14-m
def tekshir_son(x):
    if x > 100 and x % 2 == 0:
        return "Katta juft"
    else:
        return "Shartga mos emas"

x = tekshir_son(106)
print(x)


# 15-m
def tekshir_matn(matn):
    if matn.replace(" ", "").isalpha():
        return "Toza matn"
    else:
        return "Ortiqcha belgilar bor"

x = tekshir_matn("salom")
print(x)


# 16-m
def tekshir_ikki(a, b):
    if a % 2 == 0 and b % 2 == 0:
        return "Ikkalasi juft"
    elif a % 2 == 1 and b % 2 == 1:
        return "Ikkalasi toq"
    else:
        return "Aralash"

x = tekshir_ikki(12,13)
print(x)


# 17-m
def telefon_tekshir(raqam):
    if len(raqam) == 9 and raqam.isdigit():
        return "To‘g‘ri raqam"
    else:
        return "Noto‘g‘ri raqam"

x = telefon_tekshir('4')
print(x)


# 18-m
def palindrom_tekshir(matn):
    if matn == matn[::-1] and len(matn) > 5:
        return "Katta palindrom"
    else:
        return "Oddiy yoki palindrom emas"

x = palindrom_tekshir("aziza")
print(x)


# 19-m
def son_tekshir(x):
    if x > 0 and x < 50:
        return "Kichik musbat"
    elif x > 50:
        return "Katta musbat"
    else:
        return "Manfiy yoki nol"

x = son_tekshir(60)
print(x)


# 20-m
def login_tekshir(username, password):
    if len(username) >= 6 and len(password) >= 6:
        return "Qabul qilindi"
    else:
        return "Ma'lumotlar juda qisqa"

x = login_tekshir('sobirjon', '12345678901234567890123456789011345679132456789098765433243567890986754324567890867564123456778890-=-09876543211qazxcvbnm,lhgfdsaqwrtyuiol,mnbbvcxzaqwsedfghjkil;'
                              'uytreqa1234567890pl,m')
print(x)
