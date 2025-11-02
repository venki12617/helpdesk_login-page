from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('warden-dashboard/', views.warden_dashboard, name='warden_dashboard'),
    path('student-dashboard/', views.student_dashboard, name='student_dashboard'),
]