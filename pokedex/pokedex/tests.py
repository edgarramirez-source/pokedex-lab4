from datetime import timedelta

from django.contrib.auth import get_user_model
from django.utils import timezone
from oauth2_provider.models import get_access_token_model, get_application_model
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Pokemon, Trainer

NO_AUTH = (status.HTTP_401_UNAUTHORIZED, status.HTTP_403_FORBIDDEN)


class PokedexAPITests(APITestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user("ash", password="pikachu123")
        Application = get_application_model()
        self.app = Application.objects.create(
            name="test",
            user=self.user,
            client_type=Application.CLIENT_CONFIDENTIAL,
            authorization_grant_type=Application.GRANT_PASSWORD,
        )
        self.token = get_access_token_model().objects.create(
            user=self.user,
            application=self.app,
            token="token-de-prueba",
            expires=timezone.now() + timedelta(hours=1),
            scope="read write",
        )
        self.trainer = Trainer.objects.create(
            first_name="Ash", last_name="Ketchum", birth_date="1997-04-01", level=10
        )
        self.pokemon = Pokemon.objects.create(
            name="Pikachu", type="E", weight=6, height=0.4, trainer=self.trainer
        )

    def auth(self):
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {self.token.token}")

    # ---- GET público --------------------------------------------------------
    def test_get_lists_are_public(self):
        self.assertEqual(self.client.get("/api/pokemons/").status_code, status.HTTP_200_OK)
        self.assertEqual(self.client.get("/api/trainers/").status_code, status.HTTP_200_OK)

    def test_get_detail_is_public(self):
        r = self.client.get(f"/api/pokemons/{self.pokemon.id}/")
        self.assertEqual(r.status_code, status.HTTP_200_OK)
        self.assertEqual(r.data["name"], "Pikachu")

    # ---- Escritura sin token -> rechazada -----------------------------------
    def test_write_without_token_is_rejected(self):
        self.assertIn(
            self.client.post("/api/pokemons/", {"name": "X", "type": "F"}).status_code, NO_AUTH
        )
        self.assertIn(
            self.client.put(
                f"/api/trainers/{self.trainer.id}/",
                {"first_name": "A", "last_name": "B", "birth_date": "2000-01-01", "level": 1},
            ).status_code,
            NO_AUTH,
        )
        self.assertIn(self.client.delete(f"/api/pokemons/{self.pokemon.id}/").status_code, NO_AUTH)

    # ---- Escritura con token OAuth 2.0 --------------------------------------
    def test_post_pokemon_with_token(self):
        self.auth()
        r = self.client.post(
            "/api/pokemons/",
            {"name": "Charmander", "type": "F", "weight": 8.5, "height": 0.6, "trainer": self.trainer.id},
            format="json",
        )
        self.assertEqual(r.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Pokemon.objects.count(), 2)

    def test_put_trainer_with_token(self):
        self.auth()
        r = self.client.put(
            f"/api/trainers/{self.trainer.id}/",
            {"first_name": "Ash", "last_name": "Ketchum", "birth_date": "1997-04-01", "level": 50},
            format="json",
        )
        self.assertEqual(r.status_code, status.HTTP_200_OK)
        self.trainer.refresh_from_db()
        self.assertEqual(self.trainer.level, 50)

    def test_delete_pokemon_with_token(self):
        self.auth()
        r = self.client.delete(f"/api/pokemons/{self.pokemon.id}/")
        self.assertEqual(r.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Pokemon.objects.exists())

    def test_invalid_token_is_rejected(self):
        self.client.credentials(HTTP_AUTHORIZATION="Bearer token-falso")
        r = self.client.post("/api/trainers/", {}, format="json")
        self.assertIn(r.status_code, NO_AUTH)
