from django.urls import path

from . import views


urlpatterns =[
    path("", views.index, name="index"),
    path("<str:name>", views.greet, name='greet'),
    path("albert", views.albert, name="albert"),
    path('brian', views.brian, name='brian')
]