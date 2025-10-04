from django.contrib import admin

from apps.meta.models import Comment, Like, WatchSession

admin.site.register(WatchSession)
admin.site.register(Like)
admin.site.register(Comment)