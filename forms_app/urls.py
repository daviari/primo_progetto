from django.urls import path
from forms_app.views import contatti, lista_contatti, elimina_contatto, modifica_contatto

app_name="forms_app"

urlpatterns=[
    path('contattaci/', contatti, name='contatti'),
    path('lista_contatti/', lista_contatti, name='lista_contatti'),
    path('elimina_contatti/<int:pk>', elimina_contatto, name='elimina-contatto'),
    path('modifica_contatti/<int:pk>', modifica_contatto, name='modifica-contatto'),
]