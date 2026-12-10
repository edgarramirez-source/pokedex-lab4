from django.db import models


class Trainer(models.Model):
    first_name = models.CharField(max_length=30, null=False)
    last_name = models.CharField(max_length=30, null=False)
    birth_date = models.DateField(null=False)
    level = models.IntegerField(default=1)
    picture = models.ImageField(upload_to="trainer_images", null=True, blank=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Pokemon(models.Model):
    POKEMON_TYPES = {
        ("A", "Agua"),
        ("F", "Fuego"),
        ("T", "Tierra"),
        ("P", "Planta"),
        ("E", "Eléctrico"),
        ("V", "Volador"),
        ("S", "Psíquico"),
        ("N", "Normal"),
    }

    name = models.CharField(max_length=30, null=False)
    type = models.CharField(max_length=30, choices=sorted(POKEMON_TYPES), null=False)
    weight = models.DecimalField(max_digits=6, decimal_places=2, default=1)
    height = models.DecimalField(max_digits=6, decimal_places=2, default=1)
    trainer = models.ForeignKey(
        Trainer,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="pokemons",
    )
    picture = models.ImageField(upload_to="pokemon_images", null=True, blank=True)

    def __str__(self):
        return self.name
