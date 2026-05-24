from django.db import models
from django.contrib.auth.models import User
from cloudinary.models import CloudinaryField


class Album(models.Model):
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='albums'
    )

    title = models.CharField(max_length=200)
    _image = models.ImageField(upload_to='albums/', default='placeholder.jpg')
    description = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title


class Photo(models.Model):
    album = models.ForeignKey(
        Album,
        on_delete=models.CASCADE,
        related_name='photos'
    )

    image = models.ImageField(upload_to='photos/')

    caption = models.CharField(
        max_length=255,
        blank=True
    )

    uploaded_at = models.DateTimeField(
        auto_now_add=True
    )

    # FAVORITES FEATURE
    is_favorite = models.BooleanField(
        default=False
    )

    class Meta:
        ordering = ['-uploaded_at']

    def __str__(self):
        return f"{self.album.title} Photo"
