from django.urls import path
from .views import RegistroUsuarioView, PerfilUsuarioView, AdminDashboardView, ConsultaIAView, HistorialUsuarioView, MensajesChatView, ActualizarPlanView
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    # Ruta para registrarse
    path('registro/', RegistroUsuarioView.as_view(), name='registro'),
    
    # Rutas para el Login (JWT)
    path('login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('login/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('perfil/', PerfilUsuarioView.as_view(), name='perfil'),
    path('admin-dashboard/', AdminDashboardView.as_view(), name='admin_dashboard'),
    path('consulta/', ConsultaIAView.as_view(), name='consulta_ia'),
    path('historial/', HistorialUsuarioView.as_view(), name='historial'),
    path('chat/<int:chat_id>/', MensajesChatView.as_view(), name='mensajes_chat'),
    path('actualizar-plan/', ActualizarPlanView.as_view(), name='actualizar_plan'),
]