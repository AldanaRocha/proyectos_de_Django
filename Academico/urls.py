from django.urls import path
from . import views


urlpatterns=[
    path('', views.home),
    path('registrarcurso/', views.registrarcurso),
    path('edicioncurso/<codigo>' , views.edicioncurso),
    path('editarcurso/', views.editarcurso),
    path('eliminacioncurso/<codigo>', views.eliminarcurso),
]