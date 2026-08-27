
from django.urls import path
from .views import list_employe,ajouter_employe,modifier_employe,supprimer_employe

urlpatterns = [
   
    path('',list_employe,name='list_employe'),
    path('ajouter-employe',ajouter_employe,name='ajouter_employe'),
    path('modifie-employe/<int:id>',modifier_employe,name='modifier_empl'),
    path('suppression-employe/<int:id>',supprimer_employe,name='sup_empl'),
]
