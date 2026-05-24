from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)

from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth import login
from django.contrib.auth.models import User
from django.shortcuts import redirect, get_object_or_404
from django.views import View

from .models import Album, Photo
from .mixins import OwnerRequiredMixin
from .forms import SignUpForm, PhotoForm


# =========================
# SIGNUP
# =========================

class SignUpView(CreateView):
    model = User
    form_class = SignUpForm
    template_name = 'albums/signup.html'
    success_url = reverse_lazy('album_list')

    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)
        return response


# =========================
# ALBUM LIST
# =========================

class AlbumListView(LoginRequiredMixin, ListView):
    model = Album
    template_name = 'albums/album_list.html'
    context_object_name = 'albums'

    def get_queryset(self):
        if self.request.user.is_superuser:
            return Album.objects.all()

        return Album.objects.filter(
            owner=self.request.user
        )


# =========================
# ALBUM DETAIL
# =========================

class AlbumDetailView(LoginRequiredMixin, DetailView):
    model = Album
    template_name = 'albums/album_detail.html'
    context_object_name = 'album'


# =========================
# CREATE ALBUM
# =========================

class AlbumCreateView(LoginRequiredMixin, CreateView):
    model = Album
    fields = ['title', 'description']
    template_name = 'albums/album_form.html'
    success_url = reverse_lazy('album_list')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


# =========================
# UPDATE ALBUM
# =========================

class AlbumUpdateView(
    LoginRequiredMixin,
    OwnerRequiredMixin,
    UpdateView
):
    model = Album
    fields = ['title', 'description']
    template_name = 'albums/album_form.html'
    success_url = reverse_lazy('album_list')


# =========================
# DELETE ALBUM
# =========================

class AlbumDeleteView(
    LoginRequiredMixin,
    OwnerRequiredMixin,
    DeleteView
):
    model = Album
    template_name = 'albums/album_confirm_delete.html'
    success_url = reverse_lazy('album_list')


# =========================
# PHOTO UPLOAD
# =========================

class PhotoUploadView(LoginRequiredMixin, CreateView):
    model = Photo
    form_class = PhotoForm
    template_name = 'albums/photo_form.html'

    def dispatch(self, request, *args, **kwargs):
        self.album = get_object_or_404(
            Album,
            pk=kwargs['album_pk']
        )

        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.album = self.album
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy(
            'album_detail',
            kwargs={'pk': self.album.pk}
        )


# =========================
# FAVORITES PAGE
# =========================

class FavoritePhotosView(LoginRequiredMixin, ListView):
    model = Photo
    template_name = 'albums/favorites.html'
    context_object_name = 'photos'

    def get_queryset(self):
        return Photo.objects.filter(
            album__owner=self.request.user,
            is_favorite=True
        )


# =========================
# RECENT PHOTOS PAGE
# =========================

class RecentPhotosView(LoginRequiredMixin, ListView):
    model = Photo
    template_name = 'albums/recent.html'
    context_object_name = 'photos'

    def get_queryset(self):
        return Photo.objects.filter(
            album__owner=self.request.user
        ).order_by('-uploaded_at')[:20]


# =========================
# TOGGLE FAVORITE
# =========================

class ToggleFavoriteView(LoginRequiredMixin, View):

    def get(self, request, pk):

        photo = get_object_or_404(
            Photo,
            pk=pk,
            album__owner=request.user
        )

        photo.is_favorite = not photo.is_favorite
        photo.save()

        return redirect(
            'album_detail',
            pk=photo.album.pk
        )
