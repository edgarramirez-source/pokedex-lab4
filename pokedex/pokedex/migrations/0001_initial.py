import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Trainer",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("first_name", models.CharField(max_length=30)),
                ("last_name", models.CharField(max_length=30)),
                ("birth_date", models.DateField()),
                ("level", models.IntegerField(default=1)),
                ("picture", models.ImageField(blank=True, null=True, upload_to="trainer_images")),
            ],
        ),
        migrations.CreateModel(
            name="Pokemon",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=30)),
                (
                    "type",
                    models.CharField(
                        choices=[
                            ("A", "Agua"),
                            ("E", "Eléctrico"),
                            ("F", "Fuego"),
                            ("N", "Normal"),
                            ("P", "Planta"),
                            ("S", "Psíquico"),
                            ("T", "Tierra"),
                            ("V", "Volador"),
                        ],
                        max_length=30,
                    ),
                ),
                ("weight", models.DecimalField(decimal_places=2, default=1, max_digits=6)),
                ("height", models.DecimalField(decimal_places=2, default=1, max_digits=6)),
                ("picture", models.ImageField(blank=True, null=True, upload_to="pokemon_images")),
                (
                    "trainer",
                    models.ForeignKey(
                        blank=True,
                        null=True,
                        on_delete=django.db.models.deletion.SET_NULL,
                        related_name="pokemons",
                        to="pokedex.trainer",
                    ),
                ),
            ],
        ),
    ]
