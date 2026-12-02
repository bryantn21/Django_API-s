import requests
from decouple import config
from rest_framework.views import APIView
from rest_framework.response import Response

IPSTACK_KEY = config('GITHUB_API_KEY_IpStack')
MEDIASTACK_KEY = config('GITHUB_API_KEY_Media')
RAPIDAPI_MOVIE_KEY = config('RAPIDAPI_KEY_Movie')
RAPIDAPI_SPORTSBOOK_KEY = config('RAPIDAPI_KEY_SportsBook')


class IpStackView(APIView):
    """GET /api/v1/ipstack/<ip>/"""
    def get(self, request, ip):
        response = requests.get(
            f"https://api.ipstack.com/{ip}",
            params={"access_key": IPSTACK_KEY},
            timeout=10,
        )
        return Response(response.json())


class MediaStackView(APIView):
    """GET /api/v1/mediastack/?keywords=tennis"""
    def get(self, request):
        keywords = request.query_params.get("keywords", "")
        response = requests.get(
            "https://api.mediastack.com/v1/news",
            params={"access_key": MEDIASTACK_KEY, "keywords": keywords},
            timeout=10,
        )
        return Response(response.json())


class MovieView(APIView):
    """
    GET /api/v1/movie/<imdb_id>/
    e.g. /api/v1/movie/tt0068646/  (The Godfather)
    Streaming Availability API via RapidAPI: https://docs.movieofthenight.com/guide/quickstart
    """
    def get(self, request, imdb_id):
        RAPIDAPI_MOVIE_HOST = "streaming-availability.p.rapidapi.com"
        response = requests.get(
            f"https://{RAPIDAPI_MOVIE_HOST}/shows/{imdb_id}",
            headers={
                "x-rapidapi-key": RAPIDAPI_MOVIE_KEY,
                "x-rapidapi-host": RAPIDAPI_MOVIE_HOST,
            },
            timeout=10,
        )
        return Response(response.json())


class SportsbookView(APIView):
    """
    GET /api/v1/sportsbook/
    Optional: /api/v1/sportsbook/?eventKeys=foo&eventKeys=bar
    Sportsbook API (RapidAPI) - GET /v0/events/
    """
    def get(self, request):
        RAPIDAPI_SPORTSBOOK_HOST = "sportsbook-api2.p.rapidapi.com"
        event_keys = request.query_params.getlist("eventKeys") or [
            "dd36-xjbe-0kZt", "lLaC-xjbe-co7l", "0x1q-xler-yS0u",
        ]
        params = [("returnType", "array")] + [("eventKeys", key) for key in event_keys]
        response = requests.get(
            f"https://{RAPIDAPI_SPORTSBOOK_HOST}/v0/events/",
            params=params,
            headers={
                "x-rapidapi-key": RAPIDAPI_SPORTSBOOK_KEY,
                "x-rapidapi-host": RAPIDAPI_SPORTSBOOK_HOST,
            },
            timeout=10,
        )
        return Response(response.json())
