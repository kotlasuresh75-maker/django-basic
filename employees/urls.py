from django.urls import path
from . import views

urlpatterns = [
    # ✅ Employee detail page
    path('<int:pk>/', views.employee_detail, name='employee_detail'),
]
