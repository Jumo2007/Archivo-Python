"""Diseñe un programa que simule el envío de mensajes a los correos que aparecen en el From: de mbox-short. 
El primer mensaje que se enviará es a la última dirección de correo que aparece en en el mbox, el siguiente es el anterior y así sucesivamente
El mensaje que se muestra en la pantalla es el que aparece a la derecha
"""
# archivo
archivo = open("mbox (1).txt")

correos = []

#  cada línea del archivo
for linea in archivo:
    linea = linea.strip()
    if linea.startswith("From:"):
        partes = linea.split()
        correos.append(partes[1])

archivo.close()

#Inverso
for correo in reversed(correos):
    print(f"Sending mail to {correo}")

