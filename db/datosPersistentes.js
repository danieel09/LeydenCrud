db.CalentadoresElectricos.insertMany([
    {
        "id": 1,
        "nombre": "KW36",
        "tipo": "Electrico a 220 VCA de 3 Fases",
        "capCalentamiento": "1080 L/h",
        "amperaje": "80 A",
        "potencia": "30 kW",
        "calibre": 4,
        "interruptor": "3 x 100",
        "capAgua": "6 baños simultaneos",
        "medidas": "60cm x 40cm x 20cm",
        "capTermica": "102,000 BTU'S",
        "precio": "$48 380"
    },
    {
        "id": 2,
        "nombre": "KW12",
        "tipo": "Electrico a 220 VCA de 1 Fase",
        "capCalentamiento": "360 L/h",
        "amperaje": "46 A",
        "potencia": "10 kW",
        "calibre": 8,
        "interruptor": "2 x 50",
        "capAgua": "2 baños simultaneos",
        "medidas": "50cm x 30cm x 13cm",
        "capTermica": "34,000 BTU'S",
        "precio": "$27,376"
    },
    {
        "id": 3,
        "nombre": "AR12 (60 L)",
        "tipo": "Electrico de Alta Recuperación a 220 VCA de 1 Fase",
        "capCalentamiento": "180 L/h",
        "amperaje": "23 A",
        "potencia": "5 kW",
        "calibre": 12,
        "interruptor": "2 x 30",
        "capAgua": "Hasta 7 baños simultaneos",
        "medidas": "44cm x 70cm",
        "capTermica": "34,000 BTU'S",
        "precio": "$23,600"
    }
]);

db.CalentadoresSolares.insertMany([
    {
        "id": 1,
        "nombre": "SEI-30-1800/58",
        "tipo": "Solar de 30 Tubos",
        "capLitros": "394 L",
        "material": "Acero Inoxidable",
        "usoRegaderas": "8 a 9 Personas de Forma Simultanea",
        "precio": "$8,946"
    },
    {
        "id": 2,
        "nombre": "SEI-24-1800/58",
        "tipo": "Solar de 24 Tubos",
        "capLitros": "285 L",
        "material": "Acero Inoxidable",
        "usoRegaderas": "6 a 7 Personas de Forma Simultanea",
        "precio": "$7,524"
    },
    {
        "id": 3,
        "nombre": "SEI-20-1800/58",
        "tipo": "Solar de 20 Tubos",
        "capLitros": "240 L",
        "material": "Acero Inoxidable",
        "usoRegaderas": "5 a 6 Personas de Forma Simultanea",
        "precio": "$6,408"
    }
]);