from django.db import models
from datetime import datetime
from django.core.validators import FileExtensionValidator
from django.contrib.auth.models import User,AnonymousUser


class Category(models.Model):
    name = models.CharField(max_length=110, unique=True)
    published = models.BooleanField(default=True)

    def __str__(self):
        return self.name

    def __repr__(self):
        return f"Pk: {self.pk}. Name: {self.name}"


class News(models.Model):
    price = models.IntegerField()
    title = models.CharField(max_length=255)
    text = models.TextField(blank=True, null=True)
    views = models.IntegerField(default=0)
    published_year = models.SmallIntegerField(default=datetime.now().year)
    image = models.ImageField(upload_to='images/', null=True, blank=True)
    video = models.FileField(upload_to='videos/', null=True, blank=True,
                             validators=[FileExtensionValidator(['mp4', 'avi'],
                                                                'faqat .mp4 va .avi formatidagi videolarga ruxsat beriladi')])
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='news')
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    published = models.BooleanField(default=True)

    def __str__(self):
        return self.title

    def __repr__(self):
        return f"Pk: {self.pk}. Name: {self.title}"


class Comment(models.Model):
    text = models.TextField(blank=True,null=True)
    created = models.DateTimeField(auto_now=True)
    new = models.ForeignKey(News,on_delete=models.CASCADE)
    user = models.ForeignKey(User,on_delete=models.CASCADE)

    def __str__(self):
        return self.text

    def __repr__(self):
        return f"Pk :{self.pk}. Name: {self.text}"