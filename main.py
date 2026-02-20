# 1
def salom_ber(ism="Dost"):
    return f"Salom, {ism}!"

# 2
def daraja(raqam, d=2):
    return raqam ** d

print(daraja(5))

# 3
def takrorlanish(matn, a=2):
    return matn * a

b = takrorlanish("salom")
print(b)

# 4
def ism_yosh(a, b):
    return a, b

c = ism_yosh("Jamshid", 16)
print(c)

# 5
def raqam(a, b=10):
    return a + b

c = raqam(4, 6)
print(c)

# 6
def kopaytma(raqam, a=2):
    return raqam * a

b = kopaytma(2, 4)
print(b)

# 7
def matn(a="Xabar yoq!"):
    return a

b = matn("sdisuchh")
print(b)

# 8
def raqam(a, chegara=0):
    return a > chegara

b = raqam(2)
print(b)

# 9
def matn_qoshish(matn, qoshimcha="!"):
    return matn + qoshimcha

print(matn_qoshish("Salom"))

# 10
def ism(ism="Mexmon"):
    return f"Xush kelibsiz {ism}"

a = ism("Jamshid")
print(a)
