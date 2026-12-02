from django.urls import path
from .views import IpStackView, MediaStackView, MovieView, SportsbookView

urlpatterns = [
    path('ipstack/<str:ip>/', IpStackView.as_view(), name="ipstack"),
    path('mediastack/', MediaStackView.as_view(), name="mediastack"),
    path('movie/<str:imdb_id>/', MovieView.as_view(), name="movie"),
    path('sportsbook/', SportsbookView.as_view(), name="sportsbook"),
]
