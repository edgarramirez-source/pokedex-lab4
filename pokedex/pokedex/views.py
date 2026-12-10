from oauth2_provider.contrib.rest_framework import OAuth2Authentication
from rest_framework import permissions, viewsets

from .models import Pokemon, Trainer
from .serializers import PokemonSerializer, TrainerSerializer


class PokemonViewSet(viewsets.ModelViewSet):
    """
    API de Pokémons.

    - GET    /api/pokemons/        lista (público)
    - GET    /api/pokemons/{id}/   detalle (público)
    - POST   /api/pokemons/        crear      (requiere OAuth 2.0)
    - PUT    /api/pokemons/{id}/   actualizar (requiere OAuth 2.0)
    - DELETE /api/pokemons/{id}/   eliminar   (requiere OAuth 2.0)
    """

    queryset = Pokemon.objects.select_related("trainer").order_by("id")
    serializer_class = PokemonSerializer
    authentication_classes = [OAuth2Authentication]
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class TrainerViewSet(viewsets.ModelViewSet):
    """
    API de Entrenadores.

    - GET    /api/trainers/        lista (público)
    - GET    /api/trainers/{id}/   detalle (público)
    - POST   /api/trainers/        crear      (requiere OAuth 2.0)
    - PUT    /api/trainers/{id}/   actualizar (requiere OAuth 2.0)
    - DELETE /api/trainers/{id}/   eliminar   (requiere OAuth 2.0)
    """

    queryset = Trainer.objects.prefetch_related("pokemons").order_by("id")
    serializer_class = TrainerSerializer
    authentication_classes = [OAuth2Authentication]
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
