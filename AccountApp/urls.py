from django.urls import path
from .views import home, listDoctor, detaildoctor, ListDoctorView, AddDoctorView

urlpatterns = [
    path('home/', home, name='homepage'),
    path('doctors/', listDoctor, name='listdoctors'),
    path('doctors/class/', ListDoctorView.as_view(), name='listdoctors_class'),
    path('doctors/add/', AddDoctorView.as_view(), name='adddoctor'),
    path('doctors/<int:id>/', detaildoctor, name='detaildoctor'),
]
