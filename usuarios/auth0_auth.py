import jwt
import requests
from django.conf import settings
from rest_framework import authentication, exceptions
from django.contrib.auth import get_user_model

Usuario = get_user_model()

class Auth0Authentication(authentication.BaseAuthentication):
    def authenticate(self, request):
        auth_header = request.META.get('HTTP_AUTHORIZATION')
        if not auth_header:
            return None

        try:
            prefix, token = auth_header.split(' ')
            if prefix.lower() != 'bearer':
                return None
        except ValueError:
            return None

        try:
            # Obtener las llaves públicas (JWKS) de Auth0
            jwks_url = f"https://{settings.AUTH0_DOMAIN}/.well-known/jwks.json"
            jwks = requests.get(jwks_url).json()
            
            unverified_header = jwt.get_unverified_header(token)
            rsa_key = {}
            for key in jwks.get("keys", []):
                if key["kid"] == unverified_header.get("kid"):
                    rsa_key = {
                        "kty": key["kty"],
                        "kid": key["kid"],
                        "use": key["use"],
                        "n": key["n"],
                        "e": key["e"]
                    }
            
            if rsa_key:
                public_key = jwt.algorithms.RSAAlgorithm.from_jwk(rsa_key)
                payload = jwt.decode(
                    token,
                    public_key,
                    algorithms=["RS256"],
                    audience=settings.AUTH0_API_AUDIENCE,
                    issuer=f"https://{settings.AUTH0_DOMAIN}/"
                )
            else:
                # Si no encontramos la llave en Auth0, no es un token de Auth0.
                # Devolvemos None para que DRF intente con el siguiente validador (SimpleJWT).
                return None

        except jwt.ExpiredSignatureError:
            raise exceptions.AuthenticationFailed("El token de Auth0 ha expirado.")
        except jwt.InvalidTokenError:
            # Si el token es inválido para Auth0, asumimos que es local y pasamos al siguiente validador.
            return None
        except Exception:
            # Cualquier otro error (red, formato), pasamos al siguiente validador.
            return None

        # Si llegamos aquí, el token era válido y venía de Auth0
        email = payload.get('email') or payload.get('sub') + '@auth0.com'
        try:
            user = Usuario.objects.get(email=email)
        except Usuario.DoesNotExist:
            user = Usuario.objects.create_user(
                email=email,
                username=payload.get('sub'),
                first_name=payload.get('given_name', ''),
                last_name=payload.get('family_name', ''),
                password='Auth0UserNoPassword123!'
            )

        return (user, token)