from django.http import HttpResponse, Http404
from django.shortcuts import render, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Doctor, Patient
from AppointmentApp.models import Appointment
from AppointmentApp.forms import UpdateAppointmentForm
# Create your views here.
def home(req, name=""):
    return HttpResponse(f"hello{name}")



def listDoctor(request):
    liste=Doctor.objects.all()
    return render(request,'liste.html',{
        'doctors':liste
    })

def detaildoctor(req, id):
    try:
        doctor = Doctor.objects.get(pk=id)
    except Doctor.DoesNotExist:
        raise Http404("le doc nexiste pas")
    liste_app = doctor.appointments.all()
    return render(req, "accounts/detaildoctor.html", {
        'doc': doctor,
        'liste': liste_app,
    })

class ListDoctorView(ListView):
    model = Doctor
    template_name = 'accounts/list.html'
    context_object_name = 'doctors'


class AddDoctorView(CreateView):
    model = Doctor
    template_name = 'accounts/form.html'
    fields = '__all__'
    success_url = reverse_lazy('listdoctors_class')


class ListPatientView(ListView):
    model = Patient
    template_name = 'accounts/listpatients.html'
    context_object_name = 'patients'

class mesrdv(ListView):
    model = Appointment
    template_name = 'accounts/mesrdv.html'

    def get_queryset(self):
        self.patient = get_object_or_404(Patient, pk=self.kwargs['user_id'])
        return (Appointment.objects.filter(patient=self.patient)).select_related('doctor')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['patient'] = self.patient
        return context


class UpdateRdvView(UpdateView):
    model = Appointment
    form_class = UpdateAppointmentForm
    template_name = 'accounts/updaterdvform.html'

    def get_queryset(self):
        # Seuls les rendez-vous en attente sont modifiables (sinon 404)
        return Appointment.objects.filter(status=Appointment.Status.PENDING)

    def get_success_url(self):
        # Retour à la liste des rendez-vous du patient concerné
        return reverse_lazy('mesrdv', kwargs={'user_id': self.object.patient.pk})


class DeleteRdvView(DeleteView):
    model = Appointment
    template_name = 'accounts/confirmrdvdelete.html'

    def get_success_url(self):
        # Retour à la liste des rendez-vous du patient concerné
        return reverse_lazy('mesrdv', kwargs={'user_id': self.object.patient.pk})
