#import os
import graphene

from pymongo import MongoClient 
from flask import Flask
from graphql_server.flask.views import GraphQLView
from bson.objectid import ObjectId

app = Flask(__name__)   

#MONGO_URI = os.getenv('MONGO_URI', "mongodb://localhost:27017/")
#client = MongoClient(MONGO_URI)

Cliente = MongoClient('mongodb://root:root@mdb:27017/')
db = Cliente.Leyden
collection = db.CalentadoresElectricos

@app.route('/', methods=['GET'])
def index():
    return "Bienvenido a Leyden GraphQL, ahora tambien en Kubernetes", 200

class Calnt(graphene.ObjectType):
    id = graphene.ID()
    name = graphene.String()
    type = graphene.String()
    capCal = graphene.String()
    amp = graphene.String()
    kw = graphene.String()
    calibre = graphene.Int()
    interruptor = graphene.String()
    capAgua = graphene.String()
    medidas = graphene.String()
    capTermica = graphene.String()
    precio = graphene.String()

def doc_a_calnt(doc):
    return Calnt(
        id=str(doc.get('_id')),
        name=doc.get('nombre'),
        type=doc.get('tipo'),
        capCal=doc.get('capCalentamiento'),
        amp=doc.get('amperaje'),
        kw=doc.get('potencia'),
        calibre=doc.get('calibre'),
        interruptor=doc.get('interruptor'),
        capAgua=doc.get('capAgua'),
        medidas=doc.get('medidas'),
        capTermica=doc.get('capTermica'),
        precio=doc.get('precio')
    )

class Query(graphene.ObjectType):
    Calentador = graphene.Field(Calnt, id=graphene.ID(required=True))
    Calentadores = graphene.List(Calnt)

    def resolve_Calentador(self, info, id):
        calentador_data = collection.find_one({'_id': ObjectId(id)})
        if calentador_data:
            return doc_a_calnt(calentador_data)
        return None

    def resolve_Calentadores(self, info):
        calentadores_data = collection.find()
        return [doc_a_calnt(calentador) for calentador in calentadores_data]

class newCalent(graphene.Mutation):
    class Arguments:
        name = graphene.String(required=True)
        capCal = graphene.String(required=True)
        type = graphene.String(required=True)
        amp = graphene.String(required=True)
        kw = graphene.String(required=True)
        calibre = graphene.Int(required=True)
        interruptor = graphene.String(required=True)
        capAgua = graphene.String(required=True)
        medidas = graphene.String(required=True)
        capTermica = graphene.String(required=True)
        precio = graphene.String(required=True)

    calentador = graphene.Field(Calnt)

    def mutate(self, info, name, type, capCal, amp, kw, calibre, interruptor, capAgua, medidas, capTermica, precio):
        calentador_data = {
            'nombre': name,
            'tipo': type,
            'capCalentamiento': capCal,
            'amperaje': amp,
            'potencia': kw,
            'calibre': calibre,
            'interruptor': interruptor,
            'capAgua': capAgua,
            'medidas': medidas,
            'capTermica': capTermica,
            'precio': precio
        }
        result = collection.insert_one(calentador_data)
        calentador_data['_id'] = result.inserted_id
        return newCalent(calentador=doc_a_calnt(calentador_data))


class deleteCalent(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)

    ok = graphene.Boolean()

    def mutate(self, info, id):
        result = collection.delete_one({'_id': ObjectId(id)})
        return deleteCalent(ok=result.deleted_count > 0)

class updateCalent(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)
        name = graphene.String()
        type = graphene.String()
        capCal = graphene.String()
        amp = graphene.String()
        kw = graphene.String()
        calibre = graphene.Int()
        interruptor = graphene.String()
        capAgua = graphene.String()
        medidas = graphene.String()
        capTermica = graphene.String()
        precio = graphene.String()

    ok = graphene.Boolean()

    def mutate(self, info, id, name=None, type=None, capCal=None, amp=None, kw=None, calibre=None, interruptor=None, capAgua=None, medidas=None, capTermica=None, precio=None):
        update_data = {}
        if name is not None:
            update_data['nombre'] = name
        if type is not None:
            update_data['tipo'] = type
        if capCal is not None:
            update_data['capCalentamiento'] = capCal
        if amp is not None:
            update_data['amperaje'] = amp
        if kw is not None:
            update_data['potencia'] = kw
        if calibre is not None:
            update_data['calibre'] = calibre
        if interruptor is not None:
            update_data['interruptor'] = interruptor
        if capAgua is not None:
            update_data['capAgua'] = capAgua
        if medidas is not None:
            update_data['medidas'] = medidas
        if capTermica is not None:
            update_data['capTermica'] = capTermica
        if precio is not None:
            update_data['precio'] = precio

        result = collection.update_one({'_id': ObjectId(id)}, {'$set': update_data})
        return updateCalent(ok=result.modified_count > 0)

class Mutation(graphene.ObjectType):
    newCalent = newCalent.Field()
    deleteCalent = deleteCalent.Field()
    updateCalent = updateCalent.Field()

schema = graphene.Schema(query=Query, mutation=Mutation)

app.add_url_rule(
    '/graphql',
    view_func=GraphQLView.as_view(
        'graphql',
        schema=schema.graphql_schema,
        graphiql=True
    )
)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)