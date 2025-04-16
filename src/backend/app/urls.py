from django.contrib import admin
from django.urls import path, include
from .views import *
from rest_framework import routers

router = routers.DefaultRouter()

urlpatterns = [
    path('', include(router.urls)),
    path('admin/', admin.site.urls),
    path('api-auth/', include('rest_framework.urls', namespace='rest_framework')),
    path('chat/', callGPT, name='callGPT'),
    path('thread/', getThread, name="getThread"),
    path('register/', registerUser, name="registerUser"),
    path('login/', validateUser, name="validateUser"),
]