from rest_framework import serializers

from apps.meta.models import WatchSession

class WatchSessionListSerializer(serializers.ModelSerializer):
    class Meta:
        model = WatchSession
        fields = '__all__'