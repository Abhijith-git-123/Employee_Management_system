"""Employee URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/2.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from Employee_app.views import RegisterView
from Employee_app import views as ui_views

urlpatterns = [
    path('admin/', admin.site.urls),

    # === UI Pages ===
    path('home', ui_views.home_page, name='home'),
    path('form-builder/', ui_views.form_builder_page, name='form-builder'),
    path('employees/', ui_views.employees_page, name='employees'),
    path('employees/create/', ui_views.register_page, name='employee_create_page'),
    path('', ui_views.login_page, name='login-page'),

    # === API Auth ===
    path('api/auth/register/', RegisterView.as_view(), name='auth-register'),
    path('api/auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # === API Endpoints ===
    path('api/', include('Employee_app.api_urls')),
]

