from django.contrib import admin

from .models import Pokemon, Trainer


@admin.register(Trainer)
class TrainerAdmin(admin.ModelAdmin):
    list_display = ("id", "first_name", "last_name", "level", "birth_date")
    search_fields = ("first_name", "last_name")


@admin.register(Pokemon)
class PokemonAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "type", "weight", "height", "trainer")
    list_filter = ("type",)
    search_fields = ("name",)
