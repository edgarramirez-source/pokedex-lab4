from rest_framework import serializers

from .models import Pokemon, Trainer


class PokemonSerializer(serializers.ModelSerializer):
    type_display = serializers.CharField(source="get_type_display", read_only=True)
    trainer_name = serializers.StringRelatedField(source="trainer", read_only=True)

    class Meta:
        model = Pokemon
        fields = [
            "id",
            "name",
            "type",
            "type_display",
            "weight",
            "height",
            "trainer",
            "trainer_name",
            "picture",
        ]


class TrainerSerializer(serializers.ModelSerializer):
    pokemons = serializers.PrimaryKeyRelatedField(many=True, read_only=True)

    class Meta:
        model = Trainer
        fields = [
            "id",
            "first_name",
            "last_name",
            "birth_date",
            "level",
            "picture",
            "pokemons",
        ]
