from rest_framework import generics, permissions, status
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.response import Response
from django.shortcuts import render
from django.conf import settings
from django.utils import timezone
import requests
from datetime import timedelta

from .serializers import RegistroUsuarioSerializer
from .models import Chat, Mensaje
from .crypto import cifrar_texto, descifrar_texto

# --- Vistas de páginas HTML ---
def login_page(request):
    return render(request, 'usuarios/login.html')

def dashboard_page(request):
    return render(request, 'usuarios/dashboard.html')

def registro_page(request):
    return render(request, 'usuarios/registro.html')

# --- Vistas de la API ---
class RegistroUsuarioView(generics.CreateAPIView):
    serializer_class = RegistroUsuarioSerializer
    permission_classes = [permissions.AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response({"mensaje": "Usuario registrado exitosamente."}, status=status.HTTP_201_CREATED)

class PerfilUsuarioView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        return Response({
            "mensaje": f"Bienvenido {user.first_name} {user.last_name}",
            "email": user.email,
            "institucion": user.institucion_educativa,
            "plan": user.get_plan_suscripcion_display()
        })

class AdminDashboardView(APIView):
    permission_classes = [IsAuthenticated, IsAdminUser]

    def get(self, request):
        return Response({
            "mensaje": "Bienvenido al Panel de Administración de Tiza IA",
            "acceso": "Concedido. Eres un administrador.",
            "total_usuarios": "Aquí podrías poner un contador o lista de usuarios en el futuro."
        })

class ConsultaIAView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        prompt = request.data.get('prompt', '')
        chat_id = request.data.get('chat_id', None)
        
        if not prompt:
            return Response({"error": "El prompt no puede estar vacío."}, status=400)

        # 1. Si no hay chat_id, creamos un nuevo chat
        if not chat_id:
            chat = Chat.objects.create(usuario=request.user, titulo=prompt[:40])
            chat_id = chat.id
        else:
            chat = Chat.objects.get(id=chat_id, usuario=request.user)

        # 2. Guardamos el mensaje del usuario
        Mensaje.objects.create(chat=chat, rol='user', contenido_cifrado=cifrar_texto(prompt))

        # 3. Preparamos el historial para enviarlo a Gemini
        mensajes_db = Mensaje.objects.filter(chat=chat).order_by('fecha')
        contents = []
        for m in mensajes_db:
            rol_gemini = "user" if m.rol == 'user' else "model"
            contents.append({"role": rol_gemini, "parts": [{"text": descifrar_texto(m.contenido_cifrado)}]})

        # 4. Llamada a la API de Gemini con todo el contexto
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent?key={settings.GEMINI_API_KEY}"
        payload = {"contents": contents}
        
        try:
            response = requests.post(url, json=payload)
            data = response.json()
            texto_respuesta = data['candidates'][0]['content']['parts'][0]['text']
            
            # 5. Guardamos la respuesta de la IA
            Mensaje.objects.create(chat=chat, rol='assistant', contenido_cifrado=cifrar_texto(texto_respuesta))
            
            return Response({"respuesta": texto_respuesta, "chat_id": chat.id})
        except Exception as e:
            return Response({"error": f"Error al conectar con la IA: {str(e)}"}, status=500)

class HistorialUsuarioView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        chats = Chat.objects.filter(usuario=request.user).order_by('-fecha_creacion')
        data = []
        for chat in chats:
            data.append({
                'id': chat.id,
                'titulo': chat.titulo,
                'fecha': timezone.localtime(chat.fecha_creacion).strftime('%d/%m/%Y %I:%M %p')
            })
        return Response(data)

class MensajesChatView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, chat_id):
        try:
            chat = Chat.objects.get(id=chat_id, usuario=request.user)
        except Chat.DoesNotExist:
            return Response({"error": "Chat no encontrado."}, status=404)
        
        mensajes = Mensaje.objects.filter(chat=chat).order_by('fecha')
        data = []
        for m in mensajes:
            data.append({
                'rol': m.rol,
                'contenido': descifrar_texto(m.contenido_cifrado)
            })
        return Response(data)

# Vista para mostrar la página HTML de planes
def planes_page(request):
    return render(request, 'usuarios/planes.html')

# Vista de la API que simula el pago y actualiza el plan
class ActualizarPlanView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        nuevo_plan = request.data.get('plan')
        
        if nuevo_plan not in ['basico', 'avanzado']:
            return Response({"error": "Plan no válido."}, status=400)

        user = request.user
        user.plan_suscripcion = nuevo_plan
        # Si es avanzado, le damos 30 días de suscripción
        if nuevo_plan == 'avanzado':
            user.fecha_vencimiento_plan = timezone.now() + timedelta(days=30)
        else:
            user.fecha_vencimiento_plan = None
            
        user.save()
        
        return Response({
            "mensaje": f"¡Felicidades! Has cambiado exitosamente al plan {user.get_plan_suscripcion_display()}.",
            "nuevo_plan": user.plan_suscripcion
        })
    