
from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages

from django.db.models import Avg, Count, Q
from django.urls import reverse

from .models import Movie, Review
from .forms import MovieForm, ReviewForm


# ==========================
# HOME PAGE - MOVIE LIST
# ==========================

def movie_list(request):

    movies = Movie.objects.annotate(
        avg_rating=Avg('reviews__rating'),
        review_count=Count('reviews')
    )

    search = request.GET.get('search', '').strip()
    genre = request.GET.get('genre', '').strip()

    if search:
        movies = movies.filter(
            Q(title__icontains=search) |
            Q(description__icontains=search)
        )

    if genre:
        movies = movies.filter(genre=genre)

    context = {
        'movies': movies,
        'genres': Movie.GENRE_CHOICES,
        'selected_genre': genre,
        'search': search,
    }

    return render(request, 'movie_list.html', context)


# ==========================
# MOVIE DETAILS
# ==========================

def movie_detail(request, pk):

    movie = get_object_or_404(
        Movie.objects.annotate(
            avg_rating=Avg('reviews__rating'),
            review_count=Count('reviews')
        ),
        pk=pk
    )

    reviews = movie.reviews.select_related('user').all()

    my_review = None

    if request.user.is_authenticated:

        my_review = Review.objects.filter(
            movie=movie,
            user=request.user
        ).first()

    context = {
        'movie': movie,
        'reviews': reviews,
        'my_review': my_review,
    }

    return render(request, 'movie_detail.html', context)


# ==========================
# ADD MOVIE
# ==========================

@login_required
def add_movie(request):

    if request.method == 'POST':

        form = MovieForm(request.POST)

        if form.is_valid():

            movie = form.save(commit=False)

            movie.added_by = request.user

            movie.save()

            messages.success(
                request,
                'Movie added successfully!'
            )

            return redirect(
                'movie_detail',
                pk=movie.pk
            )

    else:

        form = MovieForm()

    return render(request, 'movie_form.html', {
        'form': form,
        'page_title': 'Add New Movie'
    })


# ==========================
# EDIT MOVIE
# ==========================

@login_required
def edit_movie(request, pk):

    movie = get_object_or_404(
        Movie,
        pk=pk,
        added_by=request.user
    )

    if request.method == 'POST':

        form = MovieForm(
            request.POST,
            instance=movie
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Movie updated successfully!'
            )

            return redirect(
                'movie_detail',
                pk=movie.pk
            )

    else:

        form = MovieForm(instance=movie)

    return render(request, 'movie_form.html', {
        'form': form,
        'page_title': 'Edit Movie'
    })


# ==========================
# DELETE MOVIE
# ==========================

@login_required
def delete_movie(request, pk):

    movie = get_object_or_404(
        Movie,
        pk=pk,
        added_by=request.user
    )

    if request.method == 'POST':

        movie.delete()

        messages.success(
            request,
            'Movie deleted successfully!'
        )

        return redirect('movie_list')

    context = {
        'item_name': movie.title,
        'page_title': 'Delete Movie',
        'cancel_url': reverse(
            'movie_detail',
            args=[movie.pk]
        )
    }

    return render(
        request,
        'confirm_delete.html',
        context
    )


# ==========================
# ADD REVIEW
# ==========================

@login_required
def add_review(request, movie_id):

    movie = get_object_or_404(
        Movie,
        pk=movie_id
    )

    # Check whether user already reviewed this movie

    existing_review = Review.objects.filter(
        movie=movie,
        user=request.user
    ).first()

    if existing_review:

        return redirect(
            'edit_review',
            pk=existing_review.pk
        )

    if request.method == 'POST':

        form = ReviewForm(request.POST)

        if form.is_valid():

            review = form.save(commit=False)

            review.movie = movie

            review.user = request.user

            review.save()

            messages.success(
                request,
                'Review added successfully!'
            )

            return redirect(
                'movie_detail',
                pk=movie.pk
            )

    else:

        form = ReviewForm()

    context = {
        'form': form,
        'movie': movie,
        'page_title': 'Write a Review'
    }

    return render(
        request,
        'review_form.html',
        context
    )


# ==========================
# EDIT REVIEW
# ==========================

@login_required
def edit_review(request, pk):

    review = get_object_or_404(
        Review,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':

        form = ReviewForm(
            request.POST,
            instance=review
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Review updated successfully!'
            )

            return redirect(
                'movie_detail',
                pk=review.movie.pk
            )

    else:

        form = ReviewForm(instance=review)

    context = {
        'form': form,
        'movie': review.movie,
        'page_title': 'Edit Review'
    }

    return render(
        request,
        'review_form.html',
        context
    )


# ==========================
# DELETE REVIEW
# ==========================

@login_required
def delete_review(request, pk):

    review = get_object_or_404(
        Review,
        pk=pk,
        user=request.user
    )

    movie_id = review.movie.pk

    if request.method == 'POST':

        review.delete()

        messages.success(
            request,
            'Review deleted successfully!'
        )

        return redirect(
            'movie_detail',
            pk=movie_id
        )

    context = {
        'item_name': 'your review for ' + review.movie.title,
        'page_title': 'Delete Review',
        'cancel_url': reverse(
            'movie_detail',
            args=[movie_id]
        )
    }

    return render(
        request,
        'confirm_delete.html',
        context
    )


# ==========================
# USER REGISTRATION
# ==========================

def register(request):

    if request.user.is_authenticated:

        return redirect('movie_list')

    if request.method == 'POST':

        form = UserCreationForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(request, user)

            messages.success(
                request,
                'Account created successfully!'

            )

            return redirect('movie_list')

    else:

        form = UserCreationForm()

    return render(
        request,
        'registration/register.html',
        {'form': form}
    )

