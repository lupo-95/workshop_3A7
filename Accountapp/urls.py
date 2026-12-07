from django.urls import path 
from .views import *
from django.contrib.auth.views import LoginView, LogoutView

urlpatterns = [
    path('home/<str:name>/',home,name='Homepage'),
    path('doctors/',ListDoctorView.as_view(),name='listedoctors'),
    path('doctors/<int:id>',detailDoctor,name='detailDoctor'),
    path('doctors/create/', AddDoctorView.as_view(),name='createdoctor'),
    path('patients/',ListPatientView.as_view(),name='listepatients'),
    path('patients/<int:user_id>/rendezvous/', MesRdvs.as_view(), name='listerendezVousByPatient'),
    #path('patients/<int:pk>/update/', updatePatientView.as_view(), name='updatePatient'),
    path('patients/<int:pk>/update/', UpdateRdvView.as_view(), name='updateRdv'),
    path('patients/<int:pk>/delete/', DeleteAppointementView.as_view(), name='deleteRdv'),
    path('login/', LoginView.as_view(template_name='accounts/login.html'), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
]