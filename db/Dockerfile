FROM mongo:latest
ENV MONGO_INITDB_DATABASE=Leyden
ENV MONGO_INITDB_ROOT_USERNAME=root
ENV MONGO_INITDB_ROOT_PASSWORD=root

VOLUME /data/db
COPY ./datosPersistentes.js /docker-entrypoint-initdb.d/

EXPOSE 27017