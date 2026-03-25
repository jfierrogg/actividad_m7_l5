import os
import sys
import django

ruta_proyecto = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(ruta_proyecto)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'libreria.settings')
django.setup()

from libros.models import Libro
from django.db import connection
from django.db.models import Count
print("--- INICIANDO CONSULTAS DE LA ACTIVIDAD ---\n")

# Recupera todos los libros registrados en la base de datos usando el ORM
todos = Libro.objects.all()
print(f"Todos los libros: {list(todos)}")

# Recupera solo los libros cuyo autor sea "Gabriel García Márquez"
libros_gabo = Libro.objects.filter(autor="Gabriel García Márquez")
print(f"Libros de Gabo: {list(libros_gabo)}")

# Recupera los libros que tienen más de 200 páginas
libros_largos = Libro.objects.filter(paginas__gt=200)
print(f"Libros > 200 páginas: {list(libros_largos)}")
print 


# Aplica un filtro para mostrar solo libros donde el campo booleano 'disponible'
disponibles = Libro.objects.filter(disponible=True)
print(f"Libros disponibles: {list(disponibles)}")

# Excluye todos los libros que tengan menos de 100 páginas
no_cortos = Libro.objects.exclude(paginas__lt=100)
print(f"Libros con 100 páginas o más: {list(no_cortos)}")



ordenados_sql = Libro.objects.raw('SELECT * FROM libros_libro ORDER BY titulo')
print(f"Ordenados por SQL Raw: {[l.titulo for l in ordenados_sql]}")


with connection.cursor() as cursor:
    cursor.execute("SELECT autor, COUNT(*) FROM libros_libro GROUP BY autor")
    conteo_sql = cursor.fetchall()
    print(f"Conteo por autor (SQL directo): {conteo_sql}")



solo_titulos = Libro.objects.values('titulo')
print(f"Títulos registrados: {list(solo_titulos)}")


conteo_orm = Libro.objects.values('autor').annotate(total=Count('id'))
print(f"Conteo por autor (ORM Annotate): {list(conteo_orm)}")

print("\n--- CONSULTAS FINALIZADAS ---")