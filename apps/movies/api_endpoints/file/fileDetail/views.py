from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from rest_framework.views import APIView

from apps.movies.api_endpoints.file.fileDetail.serializers import MovieFileMiniSerializer
from apps.movies.models import MovieFile

class fileDetailView(APIView):
    def get(self, request, pk):
        file = get_object_or_404(MovieFile, id=pk)
        serializer = MovieFileMiniSerializer(file)
        return Response(serializer.data)
    
__all__ = ['fileDetailView']