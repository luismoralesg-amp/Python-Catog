catalogo_perfumes = {
    "Aventus" : {
        "marca": "Creed",
        "categoria": "Niche",
        "potencia": "Eau de Parfum"
    },


    "Oud wood" : {
        "marca": "Tom Ford",
        "categoria": "Diseñador",
        "potencia":"Eau de Parfum"
    },


    "Aqua di gio":{
        "marca": "Armani",
        "categoria": "Diseñador",
        "potencia": "Parfum"
    }
 }
def agregar_perfume ():
    nombre = input("ingresa el nombre del perfume: ")
    marca = input("Ingresa la marca: ")
    categoria = input("Ingresa la categoria (Nicho o Diseñador):")
    potencia = input("Ingresa la concentración:")

    catalogo_perfumes[nombre] = {
    "marca": marca,
    "categoria": categoria,
    "potencia" : potencia
    }

print("\n Perfume agregado")
print(catalogo_perfumes)


while True:

    print("\n--- CATALOGO DE PERFUMES ---")
    print("1. Ver perfumes")
    print("2. Agregar perfume")
    print("3. Modificar perfume")
    print("4. Salir")

    opcion = input("Selecciona tu opción: ")
    
    if opcion == "1":

        for perfume in catalogo_perfumes:
            print("Perfume:",perfume)
            print("Marca:", catalogo_perfumes[perfume]["marca"])
            print("Categoria:", catalogo_perfumes[perfume]["categoria"])
            print("Potencia:", catalogo_perfumes[perfume]["potencia"])
 
    elif opcion == "2":

        nombre = input("Nombre del perfume: ")
        marca = input("Marca: ")
        categoria = input("Categoria: ")
        potencia = input("Potencia: ")

        catalogo_perfumes[nombre] = {
            "marca": marca,
            "categoria": categoria,
            "potencia": potencia
        }

        print("Perfume agregado")

    elif opcion == "3":

        nombre = input("Nombre del perfume que deseas modificar: ")

        if nombre in catalogo_perfumes:

            print("1. Marca")
            print("2. Categoria")
            print("3. Potencia")

            cambio = input("Que deseas modificar?: ")

            if cambio == "1":
                nueva_marca = input("Nueva marca: ")
                catalogo_perfumes[nombre]["marca"] = nueva_marca

            elif cambio == "2":
                nueva_categoria = input("Nueva categoria: ")
                catalogo_perfumes[nombre]["categoria"] = nueva_categoria

            elif cambio == "3":
                nueva_potencia = input("Nueva Potencia: ")
                catalogo_perfumes[nombre]["potencia"] = nueva_potencia

            print("Perfume modificado correctamente")

        else:
            print("El perfume no existe")

    elif opcion == "4":
        print("Programa finalizado")
        break
    else:
        print("Opcion Incorrecta")

