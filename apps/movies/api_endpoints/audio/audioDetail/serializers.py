from rest_framework import serializers

from apps.movies.api_endpoints.language.serializers import LanguageMiniSerializer
from apps.movies.models import MovieAudio


class MovieAudioMiniSerializer(serializers.ModelSerializer):
    language = LanguageMiniSerializer()
    
    class Meta:
        model = MovieAudio
        fields = ['id', 'movie', 'name', 'language', 'quality']
        