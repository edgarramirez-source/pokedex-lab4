"""
Crea una aplicación OAuth 2.0 (grant "password") y muestra su client_id y
client_secret en texto plano. El secreto solo se muestra una vez porque Django
OAuth Toolkit lo guarda cifrado (hash) en la base de datos.

Uso:
    python manage.py create_oauth_app --user admin
"""
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError
from oauth2_provider.generators import generate_client_id, generate_client_secret
from oauth2_provider.models import get_application_model


class Command(BaseCommand):
    help = "Crea una aplicación OAuth 2.0 para consumir la API de la Pokedex."

    def add_arguments(self, parser):
        parser.add_argument("--user", required=True, help="Usuario dueño de la aplicación")
        parser.add_argument("--name", default="Pokedex API", help="Nombre de la aplicación")

    def handle(self, *args, **options):
        User = get_user_model()
        try:
            user = User.objects.get(username=options["user"])
        except User.DoesNotExist as exc:
            raise CommandError(
                f"No existe el usuario '{options['user']}'. Créalo con createsuperuser."
            ) from exc

        Application = get_application_model()
        client_id = generate_client_id()
        client_secret = generate_client_secret()

        Application.objects.create(
            name=options["name"],
            user=user,
            client_id=client_id,
            client_secret=client_secret,
            client_type=Application.CLIENT_CONFIDENTIAL,
            authorization_grant_type=Application.GRANT_PASSWORD,
        )

        self.stdout.write(self.style.SUCCESS("Aplicación OAuth 2.0 creada:"))
        self.stdout.write(f"  CLIENT_ID     = {client_id}")
        self.stdout.write(f"  CLIENT_SECRET = {client_secret}")
        self.stdout.write("Guarda el CLIENT_SECRET ahora: no se podrá volver a ver.")
