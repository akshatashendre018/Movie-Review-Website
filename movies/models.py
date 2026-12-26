from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator


class Movie(models.Model):

    GENRE_CHOICES = [
        ('Action', 'Action'),
        ('Comedy', 'Comedy'),
        ('Drama', 'Drama'),
        ('Horror', 'Horror'),
        ('Romance', 'Romance'),
        ('Thriller', 'Thriller'),
        ('Sci-Fi', 'Sci-Fi'),
        ('Other', 'Other'),
    ]

    title = models.CharField(max_length=150)

    genre = models.CharField(
        max_length=30,
        choices=GENRE_CHOICES
    )

    release_year = models.PositiveSmallIntegerField()

    description = models.TextField()

    poster_url = models.URLField(blank=True)

    added_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='movies_added'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['title']

    def __str__(self):
        return self.title


class Review(models.Model):

    movie = models.ForeignKey(
        Movie,
        on_delete=models.CASCADE,
        related_name='reviews'
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='movie_reviews'
    )

    rating = models.PositiveSmallIntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(5)
        ]
    )

    comment = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

        constraints = [
            models.UniqueConstraint(
                fields=['movie', 'user'],
                name='unique_user_movie_review'
            )
        ]

    def __str__(self):
        return f"{self.movie.title} - {self.user.username}"