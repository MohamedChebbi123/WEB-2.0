from django.urls import path
from django.contrib.auth import views as auth_views
from .views import home, listDoctor, detaildoctor, ListDoctorView, AddDoctorView, ListPatientView, mesrdv, UpdateRdvView, DeleteRdvView

urlpatterns = [
    path('home/', home, name='homepage'),
    path('doctors/', listDoctor, name='listdoctors'),
    path('doctors/class/', ListDoctorView.as_view(), name='listdoctors_class'),
    path('doctors/add/', AddDoctorView.as_view(), name='adddoctor'),
    path('patients/', ListPatientView.as_view(), name='listpatients'),
    path('doctors/<int:id>/', detaildoctor, name='detaildoctor'),
    path('patients/<int:user_id>/rdv/', mesrdv.as_view(), name='mesrdv'),
    path('rdv/<int:pk>/update/', UpdateRdvView.as_view(), name='updaterdv'),
    path('rdv/<int:pk>/delete/', DeleteRdvView.as_view(), name='deleterdv'),
    path('login/', auth_views.LoginView.as_view(template_name='accounts/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]
