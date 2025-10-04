from rest_framework import serializers

from apps.movies.api_endpoints.language.serializers import LanguageMiniSerializer
from apps.movies.models import PosterImage


class PosterImageMiniSerializer(serializers.ModelSerializer):
    language = LanguageMiniSerializer()
    
    class Meta:
        model = PosterImage
        fields = ['id', 'language', 'image']
        
__all__ = ['PosterImageMiniSerializer']