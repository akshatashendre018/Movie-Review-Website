from django.contrib import admin
from .models import Movie, Review


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'genre',
        'release_year',
        'added_by',
        'created_at'
    )

    list_filter = (
        'genre',
        'release_year'
    )

    search_fields = (
        'title',
        'description'
    )


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):

    list_display = (
        'movie',
        'user',
        'rating',
        'created_at'
    )

    list_filter = (
        'rating',
        'created_at'
    )

    search_fields = (
        'movie__title',
        'user__username'
    )
