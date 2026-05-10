import random

def gen_pass(pass_length):
    elements = "+-/*!&$#?=@<>"
    password = ""

    for i in range(pass_length):
        password += random.choice(elements)

    return password
def moneda():
    numero = random.randint(1,2)
    if numero == 1:
        lanzamiento = "Cara"
    elif numero == 2:
        lanzamiento = "Sello"
    return lanzamiento