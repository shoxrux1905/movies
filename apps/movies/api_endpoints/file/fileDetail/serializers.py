from rest_framework import serializers

from apps.movies.api_endpoints.language.serializers import LanguageMiniSerializer
from apps.movies.models import MovieFile


class MovieFileMiniSerializer(serializers.ModelSerializer):
    language = LanguageMiniSerializer()
    
    class Meta:
        model = MovieFile
        fields = ['id', 'language', 'file', 'quality']