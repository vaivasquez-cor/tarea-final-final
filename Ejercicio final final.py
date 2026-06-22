#codigo prestamo
prestamos=[]
def validar_codigo_prestamo(valor,lista):
    if "P" in valor[0]:
        if len(valor)==6:
            if " " not in valor:
                for prestamo in lista:
                    if prestamo["codigo_prestamo"]==valor:
                        return False
                    
                return True
            else:
                print("Codigo no puede contener espacios")
        else:
            print("Codigo debe ser de 6 caracteres")
    else:
        print("Codigo debe iniciar con la letra P")

#titulo libro
def validar_titulo_libro(valor):
    if len(valor)>=5:
        if valor.isnumeric():
            return False
        else:
            return True
    else:
        print("Titulo del libro necesita minimo 5 caracteres")


#categoria

def validar_categoria(valor):
    if valor.upper() in ["A","L","C"]:
        return True
    else:
        return False
#dias prestamo

def validar_dias_prestamo(valor):
    if valor>=1 and valor <= 30:
        return True
    else:
        return False
#multa pendiente
def validar_multa_pendiente(valor):
    if valor>= 0:
        return True
    else:
        return False


def agregar_prestamo():
    while True:
        codigo_prestamo=input("Ingrese codigo").upper()
        if validar_codigo_prestamo(codigo_prestamo,prestamos):
            break
        else:
            print("Codigo incorrecto")

    while True:
        titulo_libro=input("Ingrese titulo del libro")
        if validar_titulo_libro(titulo_libro):
            break
        else:
            print("Titulo no puede ser solo numeros")

    while True:
        categoria=input("Ingrese categoria")
        if validar_categoria(categoria):
            break
        else:
            print("Error! Ingrese un categoria existente (A,L,C)")

    while True:
        try:
            dias_prestamo=input("Ingrese dias de prestamo")
            if validar_dias_prestamo(dias_prestamo):
                break
            else:
                print("Error! Dias de prestamo incorrectos, tienen que ser de 1 a 30 dias")
        except:
            print("Error! Ingrese numeros")

    while True:
        try:
            multa_pendiente=input("Ingrese multa pendiente")
            if validar_multa_pendiente(multa_pendiente):
                break
            else:
                print("Error! Multa no puede ser menor a 0")
        except:
            print("Error! Ingrese numeros")
    prestamo={
        "codigo_prestamo":codigo_prestamo,
        "titulo_libro":titulo_libro,
        "categoria":categoria,
        "dias_prestamo":dias_prestamo,
        "multa_pendiente":multa_pendiente,
        "seguimiento":False
    }
    prestamos.append(prestamo)
    print("prestamo guardado")

def buscar_prestamo(prestamos, valor):
    for posicion in range(len(prestamos)):
        if prestamos[posicion]["codigo_prestamo"]==valor:
            return posicion
    return -1

def mostrar_menu():
    menu=""" 
=== MENÚ PRINCIPAL ===
1. Registrar préstamo 
2. Buscar préstamo 
3. Eliminar préstamo 
4. Actualizar seguimiento 
5. Mostrar préstamos 
6. Salir
"""
    print(menu)

def leer_opciones():
    while True:
        try:
            opcion = int(input("Ingrese opción (1-6): "))
            if opcion>=1 and opcion<=6:
                return opcion
            print("Error: opción debe estar entre 1 y 6.")
        except:
            print("Error: opción incorrecta.")

def eliminar_prestamo(prestamos, valor):
    posicion = buscar_prestamo(prestamos,valor)
    if posicion == -1:
        print("Prestamo no existe.")
    else:
        prestamos.pop(posicion)
        print("Prestamo eliminado con éxito.")

def actualizar_prestamos(prestamos):
    for prestamo in prestamos:
        if prestamo["multa_pendiente"] >= 5000:
            prestamo["seguimiento"] = True
        else:
            prestamo["seguimiento"] = False
    print("Estados de seguimiento actualizados.")

def mostrar_prestamos(prestamos):
    if not prestamos:
        print("No existen prestamos")
        return
    for prestamo in prestamos:
        print("Código prestamo:", prestamo["codigo_prestamo"] )
        print("Titulo de libro:", prestamo["titulo_libro"] )
        print("Categoria:", prestamo["categoria"] )
        print("Dias de prestamo:", prestamo["dias_prestamo"] )
        print("Multa pendiente:", prestamo["multa_pendiente"] )
        print("Seguimiento:", prestamo["seguimiento"] )

while True:
    mostrar_menu()
    opcion=leer_opciones()
    if opcion==1:
        print("Registrar prestamo")
        agregar_prestamo()
    elif opcion==2:
        print("Buscar prestamo")
        codigo_prestamo=input("Ingrese codigo del prestamo")
        posicion = buscar_prestamo(prestamos, codigo_prestamo)
        if posicion==-1:
            print("Codigo no encontrado")
        else:
            print("Codigo se encuentra en ",prestamos[posicion])
        
    elif opcion==3:
        print("Eliminar prestamo")
        codigo_prestamo = input("Ingrese código de prestamo a eliminar: ")
        eliminar_prestamo(prestamos,codigo_prestamo)
    elif opcion==4:
        print("Actualizar seguimiento")
        actualizar_prestamos(prestamos)
    elif opcion==5:
        print("Mostrar prestamos")
        mostrar_prestamos(prestamos)
    elif opcion==6:
        print("Adios")
        exit()
    
    