from django.shortcuts import get_object_or_404
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.meta.models import Like
from apps.meta.api_endpoints.Like.LikeList.serializer import LikeListSerializer

class LikeListView(APIView):
    def get(self, request, pk):
        like = get_object_or_404(Like, id=pk)
        serializer = LikeListSerializer(like)
        return Response(serializer.data)
    
__all__ = ['LikeListView']