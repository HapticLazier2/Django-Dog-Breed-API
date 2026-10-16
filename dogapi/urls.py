from django.urls import re_path

from . import controllers

urlpatterns = [
    re_path(r"^dogs/?$", controllers.DogList.as_view(), name="dog-list"),
    re_path(r"^dogs/(?P<pk>[0-9]+)/?$", controllers.DogDetail.as_view(), name="dog-detail"),
    re_path(r"^breeds/?$", controllers.BreedList.as_view(), name="breed-list"),
    re_path(r"^breeds/(?P<pk>[0-9]+)/?$", controllers.BreedDetail.as_view(), name="breed-detail"),
]