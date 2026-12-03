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
    return "Bienvenido a Leyden, ahora tambien en Kubernetes", 200 #Función que se ejecuta cuando se accede a la URL raíz. Devuelve un mensaje de bienvenida y un código de estado HTTP 200 (OK).

#Endpoint de Flask que define una ruta para la URL "/solares" y especifica que se aceptan solicitudes GET.
@app.route('/solares', methods=['GET'])
def solares():
    if request.args.get('id'): #Verifica si se ha proporcionado un parámetro de consulta "id" en la solicitud GET. Si es así, se ejecuta el bloque de código dentro del if.
        id = int(request.args.get('id')) #Obtiene el valor del parámetro de consulta "id" y lo asigna a la variable id.
        solar = Solares.find_one({"id": id}) #Realiza una consulta a la colección "Libros" para encontrar un documento que tenga un campo "_id" igual al valor de id. El resultado se almacena en la variable libro.
        if solar: #Verifica si se encontró un libro con el ID proporcionado. Si es así, se ejecuta el bloque de código dentro del if.
            return f"<H1>{solar['nombre']} - {solar['tipo']}</H1>", 200 #Devuelve una cadena HTML que muestra el título y el autor del libro encontrado, junto con un código de estado HTTP 200 (OK).
        else: #Si no se encontró ningún libro con el ID proporcionado, se ejecuta el bloque de código dentro del else.
            return "calentador solar no encontrado", 404 #Devuelve un mensaje indicando que el libro no fue encontrado y un código de estado HTTP 404 (Not Found). 
    else:
        ListaSolares = list(Solares.find())
        solares_list = "<H1>Calentadores Solares disponibles:</H1>\n"
        for S in ListaSolares:
            solares_list += f"<p>{S['nombre']} - {S['tipo']}</p>\n" #Itera sobre la lista de libros obtenida de la base de datos y construye una cadena HTML que muestra el título y el autor de cada libro en un formato de párrafo.  
        return solares_list, 200

#Endpoint de Flask que define una ruta para la URL "/electricos" y especifica que se aceptan solicitudes GET.
@app.route('/electricos', methods=['GET'])
def electricos():
    if request.args.get('id'): #Verifica si se ha proporcionado un parámetro de consulta "id" en la solicitud GET. Si es así, se ejecuta el bloque de código dentro del if.
        id = int(request.args.get('id')) #Obtiene el valor del parámetro de consulta "id" y lo asigna a la variable id.
        electrico = Electricos.find_one({"id": id}) #Realiza una consulta a la colección "Libros" para encontrar un documento que tenga un campo "_id" igual al valor de id. El resultado se almacena en la variable libro.
        if electrico: #Verifica si se encontró un libro con el ID proporcionado. Si es así, se ejecuta el bloque de código dentro del if.
            return f"<H1>{electrico['nombre']} - {electrico['tipo']}</H1>", 200 #Devuelve una cadena HTML que muestra el título y el autor del libro encontrado, junto con un código de estado HTTP 200 (OK).
        else: #Si no se encontró ningún libro con el ID proporcionado, se ejecuta el bloque de código dentro del else.
            return "calentador solar no encontrado", 404 #Devuelve un mensaje indicando que el libro no fue encontrado y un código de estado HTTP 404 (Not Found). 
    else:
        ListaElectricos = list(Electricos.find())
        electricos_list = "<H1>Calentadores Solares disponibles:</H1>\n"
        for E in ListaElectricos:
            electricos_list += f"<p>{E['nombre']} - {E['tipo']}</p>\n" #Itera sobre la lista de libros obtenida de la base de datos y construye una cadena HTML que muestra el título y el autor de cada libro en un formato de párrafo.  
        return electricos_list, 200

#Endpoint de Flask que define una ruta para la URL "/solares" y especifica que se aceptan solicitudes POST.
@app.route('/solares', methods=['POST'])
def agregar_solar():
    data = request.get_json() #Obtiene los datos enviados en la solicitud POST en formato JSON y los almacena en la variable data.
    if 'nombre' in data and 'tipo' in data: #Verifica si los campos "title" y "author" están presentes en los datos recibidos. Si es así, se ejecuta el bloque de código dentro del if.
        nuevoSolar = {
            "id":data["id"], #Asigna el valor del campo "id" de los datos recibidos al campo "id" del nuevo libro.
            "nombre": data['title'], #Asigna el valor del campo "title" de los datos recibidos al campo "title" del nuevo libro.
            "tipo": data['author'] #Asigna el valor del campo "author" de los datos recibidos al campo "author" del nuevo libro.
        }
        Solares.insert_one(nuevoSolar) #Inserta el nuevo libro en la colección "Libros" de la base de datos MongoDB utilizando el método insert_one().
        return f"Calentador Solar '{nuevoSolar['nombre']}' agregado exitosamente", 201 #Devuelve un mensaje indicando que el libro fue agregado exitosamente, junto con un código de estado HTTP 201 (Created).
    else:
        return "Datos incompletos. Se requieren 'nombre' y 'tipo'.", 400 #Si los campos necesarios no están presentes en los datos recibidos, devuelve un mensaje indicando que los datos son incompletos y un código de estado HTTP 400 (Bad Request).

@app.route('/electricos', methods=['POST'])
def agregar_electricos():
    data = request.get_json() #Obtiene los datos enviados en la solicitud POST en formato JSON y los almacena en la variable data.
    if 'nombre' in data and 'tipo' in data: #Verifica si los campos "title" y "author" están presentes en los datos recibidos. Si es así, se ejecuta el bloque de código dentro del if.
        nuevoElectrico = {
            "id":data["id"], #Asigna el valor del campo "id" de los datos recibidos al campo "id" del nuevo libro.
            "nombre": data['title'], #Asigna el valor del campo "title" de los datos recibidos al campo "title" del nuevo libro.
            "tipo": data['author'] #Asigna el valor del campo "author" de los datos recibidos al campo "author" del nuevo libro.
        }
        Electricos.insert_one(nuevoElectrico) #Inserta el nuevo libro en la colección "Libros" de la base de datos MongoDB utilizando el método insert_one().
        return f"Calentador Solar '{nuevoElectrico['nombre']}' agregado exitosamente", 201 #Devuelve un mensaje indicando que el libro fue agregado exitosamente, junto con un código de estado HTTP 201 (Created).
    else:
        return "Datos incompletos. Se requieren 'nombre' y 'tipo'.", 400 #Si los campos necesarios no están presentes en los datos recibidos, devuelve un mensaje indicando que los datos son incompletos y un código de estado HTTP 400 (Bad Request).


if __name__ == '__main__': # Verifica si el script se está ejecutando directamente (en lugar de ser importado como un módulo) y, en ese caso, inicia la aplicación Flask.
    app.run(debug=True, host='0.0.0.0', port=8080) #Inicia la aplicación Flask en modo de depuración, lo que permite ver mensajes de error detallados en caso de que ocurra algún problema durante la ejecución de la aplicación.