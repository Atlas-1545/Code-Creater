import random
characther = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
code = int(input("Şifre uzunluğunu giriniz"))
code_hider = ""

for code in range(code):
    code_hider += random.choice(characther)
print(code_hider)

 
