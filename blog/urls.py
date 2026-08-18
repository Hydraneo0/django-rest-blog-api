
from django.contrib import admin
from django.urls import include, path

from helloworld.views import PostListCreateView, PostDetailView


urlpatterns = [
    path('admin/', admin.site.urls),

    path('api-auth/', include('rest_framework.urls')),

    path(
        'api/posts/',
        PostListCreateView.as_view(),
        name='post-list-create'
    ),

    path(
        'api/posts/<int:pk>/',
        PostDetailView.as_view(),
        name='post-detail'
    ),
]

