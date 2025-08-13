from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import FormTemplate, Employee

User = get_user_model()
import json

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    class Meta:
        model = User
        fields = ('id','username','email','password')

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email'),
            password=validated_data['password']
        )
        return user




class FormTemplateSerializer(serializers.ModelSerializer):
    created_by = serializers.ReadOnlyField(source='created_by.username')

    class Meta:
        model = FormTemplate
        fields = ('id', 'name', 'schema', 'created_by', 'created_at')

    def to_representation(self, instance):
        """Convert schema string back to Python dict/list."""
        rep = super().to_representation(instance)
        try:
            rep['schema'] = json.loads(rep['schema'])
        except (json.JSONDecodeError, TypeError):
            pass
        return rep

    def validate_schema(self, value):
        """Ensure schema is stored as a JSON string."""
        if isinstance(value, (dict, list)):
            return json.dumps(value)
        return value








class EmployeeSerializer(serializers.ModelSerializer):
    created_by = serializers.ReadOnlyField(source='created_by.username')
    form_name = serializers.ReadOnlyField(source='form.name')
    class Meta:
        model = Employee
        fields = ('id','form','form_name','data','created_by','created_at')


class EmployeeCreateSerializer(serializers.Serializer):
    form_id = serializers.IntegerField()
    data = serializers.DictField()

    def validate(self, attrs):
        from .models import FormTemplate
        form_id = attrs['form_id']
        data = attrs['data']

        try:
            form = FormTemplate.objects.get(pk=form_id)
        except FormTemplate.DoesNotExist:
            raise serializers.ValidationError("Form template not found.")

        schema = form.schema or {}

        errors = {}
        for section in schema.get('sections', []):
            for f in section.get('fields', []):
                key = f.get('key')
                required = f.get('required', False)
                ftype = f.get('type', 'text')
                if required and key not in data:
                    errors[key] = 'This field is required.'
                else:
                    # basic type checks:
                    if key in data:
                        val = data[key]
                        if ftype == 'number':
                            try:
                                float(val)
                            except Exception:
                                errors[key] = 'Must be a number.'
                        if ftype == 'email':
                            if '@' not in str(val):
                                errors[key] = 'Must be a valid email.'


        if errors:
            raise serializers.ValidationError({'field_errors': errors})

        attrs['form_obj'] = form
        return attrs

    def create(self, validated_data):
        request = self.context.get('request')
        form = validated_data['form_obj']
        data = validated_data['data']
        emp = Employee.objects.create(form=form, data=data, created_by=request.user)
        return emp

    def update(self, instance, validated_data):
        instance.data = validated_data['data']
        instance.save()
        return instance
