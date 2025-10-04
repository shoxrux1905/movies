from rest_framework import serializers

from apps.movies.models import Movie

from apps.movies.api_endpoints.audio import MovieAudioMiniSerializer
from apps.movies.api_endpoints.file import MovieFileMiniSerializer
from apps.movies.api_endpoints.posterimage import PosterImageMiniSerializer
from apps.movies.api_endpoints.subtitle import MovieSubtitleMiniSerializer


class MovieDetailSerializer(serializers.ModelSerializer):
    moviesubtitle_set = MovieSubtitleMiniSerializer(many=True)
    movieaudio_set = MovieAudioMiniSerializer(many=True)
    moviefile_set = MovieFileMiniSerializer(many=True)
    posterimage_set = PosterImageMiniSerializer(many=True)
    
    class Meta:
        model = Movie
        fields = ['id', 'title', 'country', 'description',
                  'age_restriction', 'release_year', 'genres',
                  'moviesubtitle_set', 'movieaudio_set',
                  'posterimage_set', 'moviefile_set']
