URL pública: https://directorio-turistico-bojaca.onrender.com
Repositorio: https://github.com/simmon116/directorio-turistico-bojaca
Comando para correrla: docker build -t app-bojaca . && docker run --rm -p 8765:8765 -e NOMBRE_APP="Directorio Turístico de Bojacá" -e CLAVE_ADMIN=una-clave app-bojaca
Fuente de los datos: Directorio Turístico Bojacá - Cundinamarca, Alcaldía Municipal de Bojacá, Datos Abiertos Colombia (datos.gov.co, Licencia CC BY-SA 4.0)
Variables de entorno: NOMBRE_APP, CLAVE_ADMIN, PORT
