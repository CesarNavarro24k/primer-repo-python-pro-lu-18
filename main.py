datos = {
    "nombre":"Cesar",
    "apellido":"navarro",
    "edad": 26
}
info = input("Que dato quieres ver:")
if info in datos:
    print(datos[info])
else:
    print("No tenemos ese dato")
