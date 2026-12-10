from django.db import models
from django.contrib.auth.models import AbstractUser

class Usuario(AbstractUser):
    PLANES_CHOICES = [
        ('basico', 'Plan Básico'),
        ('avanzado', 'Plan Avanzado / RAG'),
    ]
    institucion_educativa = models.CharField(max_length=200, blank=True, null=True)
    plan_suscripcion = models.CharField(max_length=20, choices=PLANES_CHOICES, default='basico')
    fecha_vencimiento_plan = models.DateTimeField(blank=True, null=True)
    email = models.EmailField(unique=True)
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username'] 

    def __str__(self):
        return f"{self.email} - {self.get_plan_suscripcion_display()}"

class Chat(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    titulo = models.CharField(max_length=100, default="Nuevo Caso")
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.titulo} - {self.usuario.email}"

class Mensaje(models.Model):
    chat = models.ForeignKey(Chat, on_delete=models.CASCADE, related_name='mensajes')
    rol = models.CharField(max_length=10, choices=[('user', 'Usuario'), ('assistant', 'IA')])
    contenido_cifrado = models.TextField()
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.chat.usuario.email} - {self.rol} - {self.fecha.strftime('%Y-%m-%d %H:%M')}"