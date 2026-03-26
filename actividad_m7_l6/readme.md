## Descripción
Este proyecto es una aplicación web desarrollada con Django que implementa las operaciones básicas de un sistema CRUD (Crear, Leer, Actualizar y Eliminar) para gestionar un catálogo de libros, utilizando una base de datos relacional (PostgreSQL).

### ¿Cómo funciona el flujo completo de una operación CRUD? 
El flujo completo permite interactuar con la base de datos a través del ORM de Django siguiendo la siguiente logica 
**Create (Crear) & Update (Actualizar):** El usuario ingresa los datos y se envían mediante una petición POST. Django recibe la información en `views.py`, valida que los datos sean correctos y, si es así, los guarda en la base de datos.
**Read (Leer):** Django consulta todos los registros existentes mediante el ORM (ej. `Libro.objects.all()`) y los envía al template para renderizarlos en una tabla estructurada.
**Delete (Eliminar):** Tras una confirmación del usuario, se envía una petición POST que ubica el registro exacto y lo borra de la base de datos.

### Nota técnica sobre el diseño de las plantillas
El planteamiento tradicional de un CRUD suele requerir múltiples plantillas separadas (`formulario_libro.html`, `confirmar_eliminacion.html`, etc.). Sin embargo, para este esta actividad decidi dar un paso mas avanzado e implementar una interfaz más moderna y fluida utilizando ventanas emergentes conocidas como models dentro de la vista principal `listar_libros.html`.
La razon principal de realizar esto fuera para mejorar la expereciencia del usuario que evita recargar paginas para un formulario tan corto que no aportan mucho mas el flujo interno sigue usando las rutas y vistas solicitadas (`/crear/`, `/editar/`, `/eliminar/`), pero al finalizar de procesar los datos, el controlador utiliza `redirect` para devolver al usuario a la lista actualizada, mostrando mensajes de éxito o error en la misma pantalla sin perder tiempo 

### ¿Qué aprendiste sobre el enrutamiento y los parámetros dinámicos en URLs?
Aprendí que el archivo `urls.py` funciona como manejar las direcciones de la aplicación, conectando las peticiones del navegador con la lógica interna de `views.py`.
**Enrutamiento estructurado:** Comprendí cómo asignar rutas específicas (como `/libros/crear/`) a sus funciones correspondientes.
**Parámetros dinámicos (`<int:id>`):** Este fue el concepto más valioso. Aprendí que al utilizar etiquetas como `/libros/editar/<int:id>/`, la URL captura el ID numérico exacto del libro seleccionado por el usuario. Luego, Django busca ese ID directamente como un argumento en la función de la vista. Esto permite utilizar métodos como `get_object_or_404(Libro, id=id)` para aislar, editar o eliminar de forma segura una única fila en la base de datos sin afectar a las demás.