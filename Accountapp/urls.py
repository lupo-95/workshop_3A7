from django.urls import path
<<<<<<< HEAD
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
     
=======

from .views import *
urlpatterns=[
    path('home/<str:name>/',home,name='home page'),
    path('doctors/', listDoctorView.as_view(), name='listedoctors'),
    path('doctor/<int:doctor_id>/',detailDoctor,name='detail_doctor'),
    path('doctors/create/', addDoctorView.as_view(), name='createdoctor')
>>>>>>> de36d5ac09ad1df2cb4ac6378ac8fa528c922a2e
]