from django.shortcuts import get_object_or_404
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.meta.api_endpoints.Watchsession.WatchsessionList.serializer import WatchSessionListSerializer
from apps.meta.models import WatchSession

class WatchSessionListView(APIView):
    def get(self, request, pk):
        watchsession = get_object_or_404(WatchSession, id=pk)
        serializer = WatchSessionListSerializer(watchsession)
        return Response(serializer.data)
        
__all__ = ['WatchSessionListView']