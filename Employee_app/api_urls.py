from django.urls import path
from .views import (
    FormTemplateListCreate, FormTemplateDetail,
    EmployeeListCreate, EmployeeDetail
)

urlpatterns = [
    # Forms
    path('forms/', FormTemplateListCreate.as_view(), name='form-list-create'),
    path('forms/<int:pk>/', FormTemplateDetail.as_view(), name='form-detail'),

    # Employees
    path('employees/', EmployeeListCreate.as_view(), name='employee-list-create'),
    path('employees/<int:pk>/', EmployeeDetail.as_view(), name='employee-detail'),
]

