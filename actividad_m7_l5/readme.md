
### ¿Qué ventajas encuentras en usar el ORM frente a SQL tradicional?
El ORM permite escribir código independiente del motor de base de datos. Por ejemplo, en esta actividad pude configurar la conexión a PostgreSQL sin tener que alterar drásticamente la forma en que se consultan los modelos en Python.
Django ORM protege automáticamente contra vulnerabilidades comunes como la Inyección SQL, ya que parametriza las consultas por detrás.
Es mucho más legible y fácil de mantener usar métodos de Python como `.filter()` o `.exclude()` en lugar de concatenar largas cadenas de texto con sentencias SQL.

### ¿En qué situaciones te parece útil ejecutar SQL directamente desde Django? 
Cuando necesito realizar reportes estadísticos muy complejos que involucran múltiples uniones (JOINs) no lineales o subconsultas que el ORM genera de forma ineficiente.
Cuando quiero aprovechar características exclusivas del motor de base de datos que estoy usando (como las funciones geoespaciales o de búsqueda de texto completo avanzadas en PostgreSQL) que no están mapeadas en el ORM estándar.

### ¿Qué dificultades encontraste al trabajar con consultas más avanzadas? 
Una de las principales dificultades fue lograr ejecutar el script de consultas fuera del flujo normal de Django. Tuve que aprender a configurar correctamente el `sys.path` y usar `django.setup()` para evitar el error `ModuleNotFoundError` al importar la configuración de la carpeta `libreria`.
Al ejecutar SQL con `raw()` o `cursor()`, fue necesario recordar cómo Django nombra las tablas físicamente en la base de datos (en este caso, `libros_libro` combinando el nombre de la app y el modelo), algo de lo que el ORM normalmente nos abstrae.
Entender exactamente cómo funciona `.annotate()` junto con funciones de agregación como `Count` para agrupar los datos por autor, ya que la lógica es un poco diferente a un `GROUP BY` tradicional de SQL.