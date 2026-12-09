# LeydenCrud
Proyecto de arquitectura de software desarrollado por
* **Sophía Danahe Dominguez Mendoza**
* **Victor Uriel García Plascencia**
* **Claudia Camila Nuño Coral**
* **Héctor Daniel Santiago Gómez**

---
## Contexto
Este proyecto está diseñado para una empresa mexicana de calentadores eléctricos y solares llamada LEYDEN, elaborando imágenes de contenedores de un CRUD en API REST, uno en GraphQL y uno para gestionar la persistencia de datos en MongoDB.

---

## Estructura del proyecto
El repositorio está organizado separando cada microservicio con su archivo Dockerfile de configuración de despliegue:

```text
LeydenCrud/
├── api-rest/                     # Código fuente y Dockerfile de la API REST
│   ├── api-rest.py
│   ├── Requirements.txt
│   └── Dockerfile
├── api-graphql/                  # Código fuente y Dockerfile de la API GraphQL
│   ├── api-graphql.py
│   ├── requirements.txt
│   └── Dockerfile
├── db/                           # Dockerfile y scripts de inicialización de MongoDB
│   ├── datosPersistentes.js      # Datos iniciales (calentadores, clientes, etc.)
│   └── Dockerfile
├── Despliegue.txt
├── docker-compose.yml            # Orquestación de contenedores y red interna
└── README.md                     # Documentación del proyecto
```
---
## Prueba el proyecto con kubernetes (Fase 2)
### Paso 1: Clonar el repositorio
### Paso 2: Aplicar el manifiesto yaml
Ejecuta el siguiente comando para hacer el despliegue del clúster de Kubernetes
```bash
kubectl apply -f .\k8s\leyden.yaml
```
### Paso 3: Revisar que los pods estén corriendo
Ejecuta el siguiente comando para solicitar la lista de pods activos
```bash
kubectl -n leyden get pods
```
### Paso 4: Exponer los puertos para hacer pruebas en Postman
Ejecuta el siguiente comando para abrir en tu entorno el puerto conectado al servicio para poder hacer pruebas localmente.

---
Para la API REST
```bash
kubectl -n leyden port-forward svc/leyden-rest 8080:8080
```
---
Para la Api GraphQL
```bash
kubectl -n leyden port-forward svc/leyden-graphql 5000:5000
```
---
## Prueba las imágenes con Docker Desktop (Fase 1)
### Paso 1: Clonar el repositorio
### Paso 2: Crear una cadena de conexión
---
Ejecuta los siguientes comandos para crear la red de docker: 
```bash
cd db                             # Nos lleva a la carpeta de la base de datos
docker network create leyden-net  # Comando de docker para crear una conexión de red
```
### Paso 3: Crear las imágenes para los contenedores

Ejecuta los siguientes comandos:

---
Para la base de datos
```bash
cd db                               # Nos lleva a la carpeta de la base de datos
docker build -t leyden-db:1.0 .    # Comando de docker para crear una imagen
```
---
Para la API REST
```bash
cd web                              # Nos lleva a la carpeta donde está la api-rest
docker build -t api-rest:1.0 .     # Comando de docker para crear una imagen
```
---
Para la Api GraphQL
```bash
cd graphQL                          # Nos lleva a la carpeta donde está la api-graphql
docker build -t api-graphql:1.0 .  # Comando de docker para crear una imagen
```
---
### Paso 4: Ejecutar los contenedores
Utiliza los siguientes comandos para poner en marcha los contenedores:

```bash
docker run -d --name mdb --network leyden-net -p 27017:27017 leyden-db:1.0
docker run -d --name rest --network leyden-net -p 8080:8080 api-rest:1.0
docker run -d --name graph --network leyden-net -p 5000:5000 api-graphql:1.0
```
---
## Conclusiones del equipo de desarrolladores
Esta práctica nos permitió comprender la importancia de los contenedores y de Kubernetes en un ambiente profesional, ya que pasamos de contenedores locales a un despliegue escalable. Logramos unir lo visto en clase al desplegar varios servicios, una API REST y una API GraphQL, sobre una misma base de datos. Asimismo, aprendimos a construir proyectos portables y fáciles de mantener gracias al uso de contenedores, pasando después a utilizar un archivo .yaml para levantar todo el proyecto de forma ordenada en Kubernetes. Al final, lo más valioso es entender cómo es que encajan todas esas capas como un todo, y tener claro dónde revisar para resolver cualquier tipo de problema.
