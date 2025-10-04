from django.urls import path
from apps.movies.api_endpoints import genre
from apps.movies.api_endpoints.audio.audioDetail.views import AudioDetailView
from apps.movies.api_endpoints.file.fileDetail.views import fileDetailView
from apps.movies.api_endpoints.movie import MovieDetail

urlpatterns = [
    path('<int:pk>/', MovieDetail.MovieDetailView.as_view(), name='movie_detail'),
    path('genres/', genre.GenreListView.as_view(), name='genres_list'),
    path('audio/<int:pk>/', AudioDetailView.as_view(), name='audio_detail'),
    path('file/<int:pk>/', fileDetailView.as_view(), name='file_detail'),
]

