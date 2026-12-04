#import os
from pymongo import MongoClient 
from flask import Flask, request

app = Flask(__name__)  

#MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
#Cliente = MongoClient(MONGO_URI)

Cliente = MongoClient('mongodb://root:root@mdb:27017/')
db = Cliente.Leyden
Solares = db.CalentadoresSolares

#Endpoint de Flask que define una ruta para la URL raíz ("/") y especifica que se aceptan solicitudes GET.
@app.route('/', methods=['GET'])
def index():
    return "Bienvenido a Leyden REST, ahora tambien en Kubernetes", 200

#Endpoint de Flask que define una ruta para la URL "/solares" y especifica que se aceptan solicitudes GET.
@app.route('/solares', methods=['GET'])
def solares():
    try:
        ListaSolares = list(Solares.find())
        solares_list = "<H1>Calentadores Solares disponibles:</H1>\n"
        for S in ListaSolares:
            solares_list += f"<p>\nid: {S['id']}\nnombre: {S['nombre']}\ntipo: {S['tipo']}\ncapacidad: {S['capLitros']}\nmaterial: {S['material']}\nregaderas: {S['usoRegaderas']}\nprecio: {S['precio']}\n</p>\n"
        return solares_list, 200
    except NameError:
        return "Coleccion no encontrada", 404

#Endpoint de Flask que define una ruta para la URL "/solares/:id" y especifica que se aceptan solicitudes GET.
@app.route('/solares/<int:id>', methods=['GET'])
def solar(id):
    if id:
        try:
            solar = Solares.find_one({"id": id})
            if solar:
                return f"<h1>\nnombre: {solar['nombre']}\ntipo: {solar['tipo']}\ncapacidad: {solar['capLitros']}\nmaterial: {solar['material']}\nregaderas: {solar['usoRegaderas']}\nprecio: {solar['precio']}\n</h1>", 200
            else:
                return "calentador solar no encontrado", 404
        except NameError:
            return "Error al buscar el calentador", 404
    else:
        return "Se requiere un id", 400

#Endpoint de Flask que define una ruta para la URL "/solares" y especifica que se aceptan solicitudes POST.
@app.route('/solares', methods=['POST'])
def agregar_solar():
    data = request.get_json()
    if 'nombre' in data and 'tipo' in data and 'capLitros' in data and 'material' in data and 'usoRegaderas' in data and 'precio' in data:
        nuevoSolar = {
            "id":data["id"],
            "nombre": data['nombre'],
            "tipo": data['tipo'],
            "capLitros": data['capLitros'],
            "material": data['material'],
            "usoRegaderas": data['usoRegaderas'],
            "precio": data['precio'],
        }
        Solares.insert_one(nuevoSolar)
        return f"Calentador Solar '{nuevoSolar['nombre']}' agregado exitosamente", 201
    else:
        return "Datos incompletos. Se requieren 'nombre' y 'tipo'.", 400

#Endpoint de Flask que define una ruta para la URL "/solares" y especifica que se aceptan solicitudes PUT.
@app.route('/solares/<int:id>', methods=['PUT'])
def actualizar_solar(id):
    data = request.get_json()
    if id:
        if 'nombre' in data and 'tipo' in data:
            busqueda = {"id": id}
            cambios = {"$set": {"nombre": data['nombre'], "tipo": data['tipo'], "capLitros": data['capLitros'],
                                "material": data['material'], "usoRegaderas": data['usoRegaderas'], "precio": data['precio'],}}
            actualizadoSolar = Solares.update_one(busqueda, cambios)

            return f"{actualizadoSolar.modified_count} Calentador Solar actualizado exitosamente", 200
        else:
            return "Datos incompletos. Se requieren 'nombre' y 'tipo'.", 400
    else:
        return "Se requiere un id", 400

#Endpoint de Flask que define una ruta para la URL "/solares" y especifica que se aceptan solicitudes DELETE.
@app.route('/solares/<int:id>', methods=['DELETE'])
def eliminar_solar(id):
    if id:
        busqueda = {"id": id}
        eliminadoSolar = Solares.delete_one(busqueda)

        return f"{eliminadoSolar.deleted_count} Calentador Solar eliminado exitosamente", 200
    else:
        return "Se requiere un id", 400
    

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8080)