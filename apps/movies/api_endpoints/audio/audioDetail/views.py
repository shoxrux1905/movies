from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response

from apps.movies.api_endpoints.audio.audioDetail.serializers import MovieAudioMiniSerializer
from apps.movies.models import MovieAudio

class AudioDetailView(APIView):
    def get(self, request, pk):
        audio = get_object_or_404(MovieAudio, id=pk)
        serializer = MovieAudioMiniSerializer(audio)
        return Response(serializer.data)
    
__all__ = ['AudioDetailView']