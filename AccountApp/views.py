from multiprocessing import context

from django.shortcuts import get_object_or_404, render
from django.urls import reverse, reverse_lazy
from django.http import HttpResponse,Http404

from AppointementApp.forms import AppointementForm
from AppointementApp.models import Appointement
from .models import Doctor, Patient
from django.views.generic import ListView,CreateView
from django.views.generic.edit import DeleteView, UpdateView
# Create your views here.
def home(req,name):
    return HttpResponse(f"Hello {name}")
'''
def listDoctor(request):
    liste=Doctor.objects.all()
    return render(request, 'accounts/liste.html', {
        'doctors': liste
    })'''
class ListDoctorView(ListView):
    model=Doctor
    template_name='accounts/liste.html'
    context_object_name ='doctors'

class AddDoctorView(CreateView):
    model=Doctor
    template_name='accounts/form.html'
    fields= '__all__'
    success_url = reverse_lazy('listedoctors')
def detailDoctor(req,id):
    try:
        doctor=Doctor.objects.get(pk=id)
        liste_app=doctor.appointements.all()
    except Doctor.DoesNotExist:
        raise Http404("le docteur n'existe pas")
    return render(req,'accounts/detail_doctor.html', {
        'doc':doctor , 'liste':liste_app
    })
class ListPatientView(ListView):
    model=Patient
    template_name='accounts/listePatient.html'
    context_object_name ='patients'

class MesRdvs(ListView):
    #model=Appointement
    context_object_name ='listerendezvous'
    template_name='accounts/RendezvousPatient.html'
    def get_queryset(self):
        self.patien= get_object_or_404(Patient, pk=self.kwargs['user_id'])
        return (Appointement.objects.filter(patient=self.patien).select_related('doctor'))
    def get_context_data(self, **kwargs):
        context= super().get_context_data(**kwargs)
        context['patient']=self.patien
        return context

class UpdateRdvView(UpdateView):
    model=Appointement
    #fields= ['appointment_date' , 'status' ]
    form_class=AppointementForm
    template_name='accounts/rdv_patient_form.html'
    def get_success_url(self):
        return reverse('mesrdvs', args=[self.object.patient.id])

class DeleteAppointementView(DeleteView):
    model=Appointement
    template_name='accounts/confirm_rdv.html'
    def get_success_url(self):
        return reverse('mesrdvs', args=[self.object.patient.id])
    