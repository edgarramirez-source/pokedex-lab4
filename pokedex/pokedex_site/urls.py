from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    # API REST de la Pokedex (entrenadores y pokémons)
    path("api/", include("pokedex.urls")),
    # Endpoints de OAuth 2.0: /o/token/, /o/revoke_token/, /o/applications/ ...
    path("o/", include("oauth2_provider.urls", namespace="oauth2_provider")),
    # Login/logout para la API navegable de DRF
    path("api-auth/", include("rest_framework.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
