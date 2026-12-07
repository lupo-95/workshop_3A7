from django.shortcuts import get_object_or_404, render 
from django.http import HttpResponse
from django.urls import reverse, reverse_lazy
from django.views.generic import DeleteView, ListView , CreateView, UpdateView

from Accountapp.models import Doctor, Patient
from Appointmentapp.forms import AppointmentForm
from Appointmentapp.models import Appointment

# Create your views here.
def home(req,name):
    return HttpResponse(f"hellllllowwwwwwww{name}")
'''
def listDoctor(request):
    liste=Doctor.objects.all()
    return render(request,'accounts/liste.html', {'doctors': liste })
'''

class ListDoctorView(ListView):
    model=Doctor
    template_name='accounts/liste.html'
    context_object_name='doctors'

class AddDoctorView(CreateView):
    model=Doctor
    template_name='accounts/form.html'
    fields='__all__'
    success_url= reverse_lazy('listedoctors')

def detailDoctor(req,id):
    try:
        doctor=Doctor.objects.get(pk=id)
        liste_app=doctor.appointments.all()

    except Doctor.DoesNotExist:
        return HttpResponse("le docteur n'existe pas")
    return render(req,'accounts/detail_doctor.html',{'doc':doctor , 'liste_app':liste_app})

class ListPatientView(ListView):
    model=Patient
    template_name='accounts/liste_patient.html'
    context_object_name='patients'

class MesRdvs(ListView):
    model = Appointment
    context_object_name = 'listerendezvous'
    template_name = 'accounts/RendezVousbyPatient.html'

    def get_queryset(self):
        self.patient = get_object_or_404(Patient, pk=self.kwargs['user_id'])
        return (Appointment.objects.filter(patient=self.patient).select_related('doctor'))
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['patient'] = self.patient
        return context

class UpdateRdvView(UpdateView):
    model = Appointment
    #fields = ['appointment_date','status']
    form_class = AppointmentForm
    template_name = 'accounts/update_rdv.html'
    success_url = reverse_lazy('listepatients')
    def get_success_url(self):
        return reverse ('listerendezVousByPatient' , args=[self.object.patient.id])

class DeleteAppointementView(DeleteView):
    model = Appointment
    template_name = 'accounts/delete_rdv.html'
    success_url = reverse_lazy('listepatients')
    def get_success_url(self):
        return reverse ('listerendezVousByPatient' , args=[self.object.patient.id])