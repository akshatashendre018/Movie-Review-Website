from django import forms
from .models import Movie, Review


class MovieForm(forms.ModelForm):

    class Meta:
        model = Movie

        fields = [
            'title',
            'genre',
            'release_year',
            'description',
            'poster_url'
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter movie name'
            }),

            'genre': forms.Select(attrs={
                'class': 'form-select'
            }),

            'release_year': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Example: 2025'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Enter movie description'
            }),

            'poster_url': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter poster image URL'
            }),
        }


class ReviewForm(forms.ModelForm):

    rating = forms.TypedChoiceField(
        choices=[
            (1, '1 - Poor'),
            (2, '2 - Average'),
            (3, '3 - Good'),
            (4, '4 - Very Good'),
            (5, '5 - Excellent'),
        ],
        coerce=int,
        widget=forms.Select(attrs={
            'class': 'form-select'
        })
    )

    class Meta:
        model = Review

        fields = ['rating', 'comment']

        widgets = {
            'comment': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Write your review here...'
            }),
        }