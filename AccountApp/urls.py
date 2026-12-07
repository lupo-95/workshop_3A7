from django.urls import path
from .views import *
urlpatterns = [
    path('home/<str:name>/',home,name='homePage'),
    path('doctors/',ListDoctorView.as_view(),name='listedoctors'),
    path('doctors/<int:id>',detailDoctor,
         name='detaildoctor'),
    path('doctors/create/',AddDoctorView.as_view(),
                  name='createdoctor'),
     path('patients/',ListPatientView.as_view(),name='listepatients'),
     path('patients/<int:user_id>/rendezvous/',MesRdvs.as_view(),name='mesrdvs'),
     path('patients/<int:pk>/rendezvous/update/',UpdateRdvView.as_view(),name='updaterdv'),
     path('patients/<int:pk>/rendezvous/delete/',DeleteAppointementView.as_view(),name='deleterdv'),
     
]