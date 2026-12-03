from pymongo import MongoClient 
from flask import Flask, request

app = Flask(__name__)  

Cliente = MongoClient('mongodb://root:root@mdb:27017/')
db = Cliente.Leyden
Solares = db.CalentadoresSolares
Electricos = db.CalentadoresElectricos

#Endpoint de Flask que define una ruta para la URL raíz ("/") y especifica que se aceptan solicitudes GET.
@app.route('/', methods=['GET'])
def index():
    return "Bienvenido a Leyden, ahora tambien en Kubernetes", 200

#Endpoint de Flask que define una ruta para la URL "/solares" y especifica que se aceptan solicitudes GET.
@app.route('/solares', methods=['GET'])
def solares():
    if request.args.get('id'):
        try:
            id = int(request.args.get('id'))
            solar = Solares.find_one({"id": id})
            if solar:
                return f"<H1>{solar['nombre']} - {solar['tipo']}</H1>", 200
            else:
                return "calentador solar no encontrado", 404
        except NameError:
            print(NameError)
    else:
        try:
            ListaSolares = list(Solares.find())
            solares_list = "<H1>Calentadores Solares disponibles:</H1>\n"
            for S in ListaSolares:
                solares_list += f"<p>{S['nombre']} - {S['tipo']}</p>\n"
            return solares_list, 200
        except NameError:
            print(NameError)

#Endpoint de Flask que define una ruta para la URL "/electricos" y especifica que se aceptan solicitudes GET.
@app.route('/electricos', methods=['GET'])
def electricos():
    if request.args.get('id'):
        id = int(request.args.get('id'))
        electrico = Electricos.find_one({"id": id})
        if electrico:
            return f"<H1>{electrico['nombre']} - {electrico['tipo']}</H1>", 200
        else:
            return "calentador electrico no encontrado", 404
    else:
        ListaElectricos = list(Electricos.find())
        electricos_list = "<H1>Calentadores Electricos disponibles:</H1>\n"
        for E in ListaElectricos:
            electricos_list += f"<p>{E['nombre']} - {E['tipo']}</p>\n"

#Endpoint de Flask que define una ruta para la URL "/solares" y especifica que se aceptan solicitudes POST.
@app.route('/solares', methods=['POST'])
def agregar_solar():
    data = request.get_json()
    if 'nombre' in data and 'tipo' in data:
        nuevoSolar = {
            "id":data["id"],
            "nombre": data['nombre'],
            "tipo": data['tipo']
        }
        Solares.insert_one(nuevoSolar)
        return f"Calentador Solar '{nuevoSolar['nombre']}' agregado exitosamente", 201
    else:
        return "Datos incompletos. Se requieren 'nombre' y 'tipo'.", 400

@app.route('/electricos', methods=['POST'])
def agregar_electricos():
    data = request.get_json()
    if 'nombre' in data and 'tipo' in data:
        nuevoElectrico = {
            "id":data["id"],
            "nombre": data['nombre'],
            "tipo": data['tipo']
        }
        Electricos.insert_one(nuevoElectrico)
        return f"Calentador Solar '{nuevoElectrico['nombre']}' agregado exitosamente", 201
    else:
        return "Datos incompletos. Se requieren 'nombre' y 'tipo'.", 400


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8080)