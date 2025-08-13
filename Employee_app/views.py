from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from rest_framework.generics import CreateAPIView
from .models import FormTemplate, Employee
from .serializers import (
    FormTemplateSerializer, EmployeeSerializer,
    EmployeeCreateSerializer, RegisterSerializer
)


from django.shortcuts import render
from django.contrib.auth.decorators import login_required
import json





def home_page(request):
    return render(request, "home.html")

def login_page(request):
    return render(request, "login.html")

def register_page(request):
    return render(request, "employee_create.html")


def form_builder_page(request):
    return render(request, "form_builder.html")


def employees_page(request):
    return render(request, "employee_list.html")


class RegisterView(CreateAPIView):

    permission_classes = [permissions.AllowAny]
    serializer_class = RegisterSerializer







class FormTemplateListCreate(APIView):

    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        forms = FormTemplate.objects.all().order_by('-created_at')
        serializer = FormTemplateSerializer(forms, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()


        if isinstance(data.get('schema'), (dict, list)):
            data['schema'] = json.dumps(data['schema'])

        serializer = FormTemplateSerializer(data=data)
        if serializer.is_valid():
            serializer.save(created_by=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)







class FormTemplateDetail(APIView):

    permission_classes = [permissions.IsAuthenticated]

    def get_object(self, pk):
        return get_object_or_404(FormTemplate, pk=pk)

    def get(self, request, pk):
        form = self.get_object(pk)
        serializer = FormTemplateSerializer(form)
        return Response(serializer.data)

    def put(self, request, pk):
        form = self.get_object(pk)
        serializer = FormTemplateSerializer(form, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        form = self.get_object(pk)
        form.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# 3. Employees
class EmployeeListCreate(APIView):

    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        employees = Employee.objects.all().order_by('-created_at')


        for k, v in request.query_params.items():
            if k.startswith('filter__'):
                key = k.split('__', 1)[1]
                employees = employees.filter(**{f"data__{key}__icontains": v})

        serializer = EmployeeSerializer(employees, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = EmployeeCreateSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            emp = serializer.save()
            return Response(EmployeeSerializer(emp).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class EmployeeDetail(APIView):

    permission_classes = [permissions.IsAuthenticated]

    def get_object(self, pk):
        return get_object_or_404(Employee, pk=pk)

    def get(self, request, pk):
        emp = self.get_object(pk)
        serializer = EmployeeSerializer(emp)
        return Response(serializer.data)

    def put(self, request, pk):
        emp = self.get_object(pk)
        serializer = EmployeeCreateSerializer(emp, data=request.data, context={'request': request})
        if serializer.is_valid():
            emp = serializer.save()
            return Response(EmployeeSerializer(emp).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        emp = self.get_object(pk)
        emp.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
