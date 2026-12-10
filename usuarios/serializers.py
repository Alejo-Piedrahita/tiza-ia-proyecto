from rest_framework import serializers
from django.contrib.auth import get_user_model

Usuario = get_user_model()

class RegistroUsuarioSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, style={'input_type': 'password'})
    password2 = serializers.CharField(write_only=True, required=True, style={'input_type': 'password'})

    class Meta:
        model = Usuario
        fields = ('email', 'username', 'first_name', 'last_name', 'institucion_educativa', 'password', 'password2')
        extra_kwargs = {
            'first_name': {'required': True},
            'last_name': {'required': True}
        }

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({"password": "Las contraseñas no coinciden."})
        return attrs

    def create(self, validated_data):
        # Removemos password2 porque no se guarda en la base de datos
        validated_data.pop('password2')
        
        # Usamos el manager de Django para crear el usuario (esto hashea la contraseña automáticamente)
        user = Usuario.objects.create_user(
            email=validated_data['email'],
            username=validated_data['username'],
            password=validated_data['password'],
            first_name=validated_data.get('first_name', ''),
            last_name=validated_data.get('last_name', ''),
            institucion_educativa=validated_data.get('institucion_educativa', '')
        )
        return user