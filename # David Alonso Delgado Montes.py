# David Alonso Delgado Montes
# solicitamos el nombre del usuario, con el if creamos un bluce con el que no se puede dejar vacioel espacio, y solicitamos nuevamente el ingreso del nombre mediante un bluce while
while True:
    nombre = input("Ingresa tu nombre: ").strip()
    if nombre != "":
        break
    print("Campo obligatorio, ingresa tu nombre.")

# Pedimos el apellido paterno, igual como hicimos con el anterior campo, Creamos un bluce que no permite dejar vacio el espacio y solicitamos nuevamente el ingreso del apellido paterno
while True:
    apellido_paterno = input("Ingresa tu apellido paterno: ").strip()
    if apellido_paterno != "":
        break
    print("El apellido paterno no puede estar vacío, ingresa tu apellido paterno.")

# Requerimos al usuario el apellido materno, al igual que en el anterior campo, creamos un bluce que no permite dejar vacio el espacio y solicitamos nuevamente el ingreso del apellido materno
while True:
    apellido_materno = input("Ingresa tu apellido materno: ").strip()
    if apellido_materno != "":
        break
    print("El apellido materno no puede estar vacío, ingresa tu apellido materno.")

# Pedimos la edad y validamos que sea un número entero mediante el if
while True:
    edad = input("Ingresa tu edad: ").strip()
    if edad.isdigit():
        edad = int(edad)
        break
    print("La edad debe ser un número entero, ingresa tu edad nuevamente.")

# Pedimos el peso y validamos que sea un número mediante el try except en el cual si no es un numero nos manda un mensaje de error
while True:
    try:
        peso = float(input("Ingresa tu peso en kg: ").strip())
        break
    except ValueError:
        print("El peso debe ser un número, ingresa tu peso nuevamente.")

# Pedimos la estatura y validamos que sea un número mediante el try except en el cual si no es un numero nos manda un mensaje de error
while True:
    try:
        estatura = float(input("Ingresa tu estatura en metros: ").strip())
        break
    except ValueError:
        print("La estatura debe ser un número, ingresa tu estatura nuevamente.")

# Calculamos el IMC (Índice de Masa Corporal)
imc = peso / (estatura ** 2)

# Mostramos los datos en pantalla medainte f-strings para una mejor presentación y aplicando el print con saltos de linea
print("\n--- DATOS DEL USUARIO ---")
print(f"Nombre completo: {nombre} {apellido_paterno} {apellido_materno}")
print(f"Edad: {edad} años")
print(f"Peso: {peso} kg")
print(f"Estatura: {estatura} m")
print(f"Índice de Masa Corporal (IMC): {imc:.2f}")
