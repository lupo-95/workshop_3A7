from django.urls import path

from .views import *
urlpatterns=[
    path('home/<str:name>/',home,name='home page'),
    path('doctors/', listDoctorView.as_view(), name='listedoctors'),
    path('doctor/<int:doctor_id>/',detailDoctor,name='detail_doctor'),
    path('doctors/create/', addDoctorView.as_view(), name='createdoctor')
]