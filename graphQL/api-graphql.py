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


class Calnt(graphene.ObjectType):
    id = graphene.ID()
    name = graphene.String()
    capCal = graphene.String()
    amp = graphene.String()
    kw = graphene.String()
    calibre = graphene.Int()
    interruptor = graphene.String()
    capAgua = graphene.String()
    medidas = graphene.String()
    capTermica = graphene.String()
    precio = graphene.String()


class Query(graphene.ObjectType):
    Calentador = graphene.Field(Calnt, id=graphene.ID(required=True))
    Calentadores = graphene.List(Calnt)

    def resolve_Calentador(self, info, id):
        calentador_data = collection.find_one({'_id': ObjectId(id)})
        if calentador_data:
            return Calnt(
                id=str(calentador_data['_id']),
                name=calentador_data['name'],
                capCal=calentador_data['capCal'],
                amp=calentador_data['amp'],
                kw=calentador_data['kw'],
                calibre=calentador_data['calibre'],
                interruptor=calentador_data['interruptor'],
                capAgua=calentador_data['capAgua'],
                medidas=calentador_data['medidas'],
                capTermica=calentador_data['capTermica'],
                precio=calentador_data['precio']
            )
        return None

    def resolve_Calentadores(self, info):
        calentadores_data = collection.find()
        return [
            Calnt(
                id=str(calentador['_id']),
                name=calentador['name'],
                capCal=calentador['capCal'],
                amp=calentador['amp'],
                kw=calentador['kw'],
                calibre=calentador['calibre'],
                interruptor=calentador['interruptor'],
                capAgua=calentador['capAgua'],
                medidas=calentador['medidas'],
                capTermica=calentador['capTermica'],
                precio=calentador['precio']
            )
            for calentador in calentadores_data
        ]

class newCalent(graphene.Mutation):
    class Arguments:
        name = graphene.String(required=True)
        capCal = graphene.String(required=True)
        amp = graphene.String(required=True)
        kw = graphene.String(required=True)
        calibre = graphene.Int(required=True)
        interruptor = graphene.String(required=True)
        capAgua = graphene.String(required=True)
        medidas = graphene.String(required=True)
        capTermica = graphene.String(required=True)
        precio = graphene.String(required=True)

    calentador = graphene.Field(Calnt)

    def mutate(self, info, name, capCal, amp, kw, calibre, interruptor, capAgua, medidas, capTermica, precio):
        calentador_data = {
            'name': name,
            'capCal': capCal,
            'amp': amp,
            'kw': kw,
            'calibre': calibre,
            'interruptor': interruptor,
            'capAgua': capAgua,
            'medidas': medidas,
            'capTermica': capTermica,
            'precio': precio
        }
        result = collection.insert_one(calentador_data)
        calentador_data['_id'] = result.inserted_id
        return newCalent(calentador=Calnt(
            id=str(calentador_data['_id']),
            name=calentador_data['name'],
            capCal=calentador_data['capCal'],
            amp=calentador_data['amp'],
            kw=calentador_data['kw'],
            calibre=calentador_data['calibre'],
            interruptor=calentador_data['interruptor'],
            capAgua=calentador_data['capAgua'],
            medidas=calentador_data['medidas'],
            capTermica=calentador_data['capTermica'],
            precio=calentador_data['precio']
        ))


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

    def mutate(self, info, id, name=None, capCal=None, amp=None, kw=None, calibre=None, interruptor=None, capAgua=None, medidas=None, capTermica=None, precio=None):
        update_data = {}
        if name is not None:
            update_data['name'] = name
        if capCal is not None:
            update_data['capCal'] = capCal
        if amp is not None:
            update_data['amp'] = amp
        if kw is not None:
            update_data['kw'] = kw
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
        schema=schema.graphql_schema,  # <-- Agrega .graphql_schema aquí
        graphiql=True
    )
)
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)