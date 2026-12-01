# Program menghitung pangkat dan modulus
def pangkat(a, b):
    return a ** b

def modulus(a, b):
    if b == 0:
        return "Error: Tidak bisa modulus dengan nol!"
    return a % b