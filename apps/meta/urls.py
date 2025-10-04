from django.urls import path
from apps.meta.api_endpoints import LikeCreateView, WatchSessionCreateView, WatchSessionListView, LikeListView

urlpatterns = [
    path('watch-session-create/', WatchSessionCreateView.as_view(), name='watch_session_create'),
    path('watch-session-list/<int:pk>/', WatchSessionListView.as_view(), name='watch_session_list'),
    path('like-create/', LikeCreateView.as_view(), name='Like_create'),
    path('like-list/<int:pk>/', LikeListView.as_view(), name='Like_list')
]