from django.shortcuts import render
from django.http import Http404, HttpResponse
from django.urls import reverse_lazy
from django.views.generic import ListView , CreateView
from .models import Doctor
# Create your views here.
def home(req,name):
    return HttpResponse(f"Hello {name}")
'''
def listDoctor(request):
    liste=Doctor.objects.all()
    return render(request,'accounts/liste.html', {
        'doctors': liste
    })
'''
class listDoctorView(ListView):
    model = Doctor
    template_name = 'accounts/liste.html'
    context_object_name = 'doctors'

class addDoctorView(CreateView):
    model = Doctor
    template_name = 'accounts/form.html'
    fields = '__all__'
    success_url = reverse_lazy('listedoctors')


def detailDoctor(request,doctor_id):
    try:
        doctor=Doctor.objects.get(pk=doctor_id)
        liste_app=doctor.appointments.all()
    except Doctor.DoesNotExist:
        raise Http404("Doctor not found")
    return render(request,'accounts/detail_doctor.html', {
        'doctor': doctor,
        'liste': liste_app
    })