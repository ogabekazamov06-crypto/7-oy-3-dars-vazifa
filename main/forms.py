from django import forms
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator,MaxValueValidator
from datetime import datetime
from .models import Category, News,Comment


class NewsForm(forms.ModelForm):
    class Meta:
        model = News

        exclude = ['views']
        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'Nomi',
                'class': 'form-control',
            }),

            'text': forms.Textarea(attrs={

                'class': 'form-control',
            }),

            'image': forms.FileInput(attrs={

                'class': 'form-control',
            }),
            'category': forms.Select(attrs={

                'class': 'form-control',
            }),

        }
        labels = {
            'title': 'Mavzusi',
            'text': 'Matni',

            'category': 'Categoriyasi',

        }



    def clean_price(self):
        price = self.cleaned_data.get('price')

        min_validator = MinValueValidator(1)
        max_validator = MaxValueValidator(1000000)

        min_validator(price)
        max_validator(price)

        return price

    def clean_published_year(self):
        published_year = self.cleaned_data.get('published_year')
        current_year = datetime.now().year
        if published_year > current_year:
            raise ValidationError(f"yil {current_year} dan katta bolmasin Mol bolmang iltimos😊")
        return published_year


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        exclude = ['category']
        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Nomi',
                'class': 'form-control',
            }),
        }
        labels = {
            'name': 'Nomi'}

    def clean_name(self):
        name = self.cleaned_data.get('name')
        if len(name) < 6:
            raise ValidationError('Kategoriya Kamida 6 ta harfdan iborat bolish kerak!')
        return name

class CommentForm(forms.ModelForm):
    class Meta:
        model  = Comment
        fields = ('text',)
        widgets = {
            'text':forms.Textarea(attrs={
                'class':'form-control',
                'rows':3,

            })
        }
