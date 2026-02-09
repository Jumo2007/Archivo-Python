archivo = open("personas.txt")

print("ID | Nombre  | Edad | Sexo | Teléfono")
print("----------------------------------")

for linea in archivo:
    linea = linea.strip()
    datos = linea.split(",")

    id = datos[0]
    nombre = datos[1]
    edad = datos[2]
    genero = datos[3]
    telefono = datos[4]

    print(id, nombre, edad, genero, telefono)

archivo.close()
