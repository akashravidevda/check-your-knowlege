from django.urls import path
from . import views

urlpatterns = [
    # Add your URL patterns here
    path("employee", views.employee_list, name="employee_list"),
    path("employee/<int:pk>/", views.employee_detail, name = "employee_detail")
]