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


