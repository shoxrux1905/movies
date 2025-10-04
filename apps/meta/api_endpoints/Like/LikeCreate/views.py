from rest_framework.response import Response
from rest_framework.views import APIView
from apps.meta.api_endpoints.Like.LikeCreate.serializers import LikeCreateSerializer

class LikeCreateView(APIView):
    def post(self, request):
        serializer = LikeCreateSerializer(data=request.data)
    
        if serializer.is_valid(raise_exception=True):
            serializer.save()

        return Response({'status': 'ok'})