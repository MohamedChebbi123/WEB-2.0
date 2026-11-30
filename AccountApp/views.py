from django.http import HttpResponse, Http404
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView
from .models import Doctor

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
