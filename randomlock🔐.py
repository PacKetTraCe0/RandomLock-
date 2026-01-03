import string
import random
import time
import sys

print('''
====================================
   🔐 GENERADOR DE CONTRASEÑAS 🔐
====================================
''')
time.sleep(1)

archivo = open("passwords.txt", "w")

numero_contraseñas = int(input("NUMERO DE CONTRASEÑAS A GENERAR(1/1499): ").strip())
if numero_contraseñas >= 1500:
    print("el maximo de contraseñas que se puede generar es de 1500")
    sys.exit()
    
print(f"numero de contraseñas a generar: {numero_contraseñas}")
largo_password = int(input("LARGO DE CONTRASEÑA(1/63): ").strip())
if largo_password >= 64:
    print("maximo de largo de contraseña es 32.") 
    sys.exit()
print(f"largo de contraseñas elegido: {largo_password}")
print("generando contraseñas...")
time.sleep(1)

caracteres = string.ascii_letters + string.digits + "!@#$%&*"

for j in range(numero_contraseñas):
    password = ""
    for i in range(largo_password):
        password += random.choice(caracteres)
    print(password)
    archivo.write(password + "\n")  # <--- Guardar en el archivo

archivo.close()

