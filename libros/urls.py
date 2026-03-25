from django.urls import path
from . import views

# ¡Importante! La variable debe llamarse exactamente 'urlpatterns'
urlpatterns = [
    # Ruta principal: http://127.0.0.1:8000/libros/
    path('', views.listar_libros, name='listar_libros'),
    
    # Ruta para crear: http://127.0.0.1:8000/libros/crear/
    path('crear/', views.crear_libro, name='crear_libro'),
    
    # Ruta para editar: http://127.0.0.1:8000/libros/editar/<id>/
    path('editar/<int:id>/', views.editar_libro, name='editar_libro'),
    
    # Ruta para eliminar: http://127.0.0.1:8000/libros/eliminar/<id>/
    path('eliminar/<int:id>/', views.eliminar_libro, name='eliminar_libro'),
]