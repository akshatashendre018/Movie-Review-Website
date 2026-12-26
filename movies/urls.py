from django.urls import path
from . import views

urlpatterns = [

    path(
        '',
        views.movie_list,
        name='movie_list'
    ),

    path(
        'movie/add/',
        views.add_movie,
        name='add_movie'
    ),

    path(
        'movie/<int:pk>/',
        views.movie_detail,
        name='movie_detail'
    ),

    path(
        'movie/edit/<int:pk>/',
        views.edit_movie,
        name='edit_movie'
    ),

    path(
        'movie/delete/<int:pk>/',
        views.delete_movie,
        name='delete_movie'
    ),

    path(
        'movie/<int:movie_id>/review/add/',
        views.add_review,
        name='add_review'
    ),

    path(
        'review/edit/<int:pk>/',
        views.edit_review,
        name='edit_review'
    ),

    path(
        'review/delete/<int:pk>/',
        views.delete_review,
        name='delete_review'
    ),

    path(
        'register/',
        views.register,
        name='register'
    ),

]