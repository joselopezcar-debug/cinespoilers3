from django.urls import path

from .views import (
    api_root,
    MovieListCreateView,
    MovieRetrieveUpdateDestroyView
)

urlpatterns = [
    path('', api_root, name='api-root'),

    path(
        'movies/',
        MovieListCreateView.as_view(),
        name='movie-list'
    ),

    path(
        'movies/<int:pk>/',
        MovieRetrieveUpdateDestroyView.as_view(),
        name='movie-detail'
),
]