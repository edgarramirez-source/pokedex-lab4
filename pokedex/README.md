# Pokedex – Laboratorio 4: API REST con Django + OAuth 2.0

API REST para administrar **Pokémons** y **Entrenadores** usando Django REST Framework
(ViewSets + Router) y Django OAuth Toolkit.

| Método | Endpoint | Autenticación |
|---|---|---|
| GET | `/api/pokemons/`, `/api/pokemons/{id}/` | Pública |
| GET | `/api/trainers/`, `/api/trainers/{id}/` | Pública |
| POST | `/api/pokemons/`, `/api/trainers/` | **OAuth 2.0 (Bearer token)** |
| PUT / PATCH | `/api/pokemons/{id}/`, `/api/trainers/{id}/` | **OAuth 2.0 (Bearer token)** |
| DELETE | `/api/pokemons/{id}/`, `/api/trainers/{id}/` | **OAuth 2.0 (Bearer token)** |
| POST | `/o/token/` | Obtener token (client_id + client_secret + usuario) |

Sin token, POST/PUT/DELETE responden **401 Unauthorized**.

## Estructura

```
pokedex/
├── manage.py
├── requirements.txt
├── pokedex_site/          # configuración del proyecto
│   ├── settings.py        # DRF + OAuth2 configurados
│   └── urls.py            # /admin, /api, /o (OAuth)
└── pokedex/               # app
    ├── models.py          # Trainer, Pokemon
    ├── serializers.py
    ├── views.py           # PokemonViewSet, TrainerViewSet
    ├── urls.py            # DefaultRouter
    ├── tests.py           # pruebas de GET público y escritura con OAuth
    └── management/commands/create_oauth_app.py
```

## Instalación

```bash
python -m venv venv
# Windows: venv\Scripts\activate    |   Linux/Mac: source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser        # ej. usuario: admin
python manage.py runserver
```

## Configurar OAuth 2.0

1. Crea la aplicación OAuth (grant tipo *password*):

   ```bash
   python manage.py create_oauth_app --user admin
   ```

   Copia el `CLIENT_ID` y el `CLIENT_SECRET` que imprime (el secreto solo se muestra una vez).

   *Alternativa:* en `http://127.0.0.1:8000/admin/` → **Django OAuth Toolkit → Applications → Add**,
   con *Client type* = Confidential y *Authorization grant type* = Resource owner password-based.
   Copia el secreto **antes** de guardar.

2. Pide un token:

   ```bash
   curl -X POST http://127.0.0.1:8000/o/token/ \
     -d "grant_type=password&username=admin&password=TU_PASSWORD&scope=read write" \
     -u "CLIENT_ID:CLIENT_SECRET"
   ```

   Respuesta:
   ```json
   {"access_token": "abc123...", "expires_in": 36000, "token_type": "Bearer", "scope": "read write", "refresh_token": "..."}
   ```

## Probar la API

```bash
# GET (público)
curl http://127.0.0.1:8000/api/trainers/
curl http://127.0.0.1:8000/api/pokemons/

# POST sin token -> 401
curl -X POST http://127.0.0.1:8000/api/trainers/ -H "Content-Type: application/json" \
  -d '{"first_name":"Ash","last_name":"Ketchum","birth_date":"1997-04-01","level":10}'

# POST con token -> 201
curl -X POST http://127.0.0.1:8000/api/trainers/ \
  -H "Authorization: Bearer ACCESS_TOKEN" -H "Content-Type: application/json" \
  -d '{"first_name":"Ash","last_name":"Ketchum","birth_date":"1997-04-01","level":10}'

curl -X POST http://127.0.0.1:8000/api/pokemons/ \
  -H "Authorization: Bearer ACCESS_TOKEN" -H "Content-Type: application/json" \
  -d '{"name":"Pikachu","type":"E","weight":6.0,"height":0.4,"trainer":1}'

# PUT con token -> 200
curl -X PUT http://127.0.0.1:8000/api/pokemons/1/ \
  -H "Authorization: Bearer ACCESS_TOKEN" -H "Content-Type: application/json" \
  -d '{"name":"Raichu","type":"E","weight":30.0,"height":0.8,"trainer":1}'

# DELETE con token -> 204
curl -X DELETE http://127.0.0.1:8000/api/pokemons/1/ -H "Authorization: Bearer ACCESS_TOKEN"
```

Tipos de Pokémon válidos: `A` Agua, `E` Eléctrico, `F` Fuego, `N` Normal, `P` Planta,
`S` Psíquico, `T` Tierra, `V` Volador.

En **Postman**: pestaña *Authorization* → *OAuth 2.0* (o *Bearer Token*) y pega el `access_token`.

Las imágenes (`picture`) son opcionales; para subirlas usa `multipart/form-data` en lugar de JSON.

## Pruebas automáticas

```bash
python manage.py test pokedex
```
