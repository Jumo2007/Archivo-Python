archivo = open("personas.txt", "r+")
archivo.seek(0)

personal = {}

# Cargar datos existentes
for linea in archivo:
    linea = linea.strip()
    datos = linea.split(",")

    nombre = datos[0]
    edad = datos[1]
    sexo = datos[2]
    telefono = datos[3]

    personal[nombre] = [edad, sexo, telefono]

archivo.close()

# Pedir datos 
nombre = input("Nombre: ")
edad = input("Edad: ")
sexo = input("Sexo: ")
telefono = input("Teléfono: ")

# Crear o actualizar
personal[nombre] = [edad, sexo, telefono]

# Guardar nuevamente en disco
archivo = open("personal.txt", "w")

for nombre, datos in personal.items():
    archivo.write(nombre + "," + datos[0] + "," + datos[1] + "," + datos[2] + "\n")

archivo.close()

print("Datos guardados correctamente.")
