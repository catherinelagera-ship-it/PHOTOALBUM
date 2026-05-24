from django.urls import path
from django.contrib.auth import views as auth_views
from django.views.generic import RedirectView
from django.conf import settings
from django.conf.urls.static import static

from .views import (
    SignUpView,
    AlbumListView,
    AlbumDetailView,
    AlbumCreateView,
    AlbumUpdateView,
    AlbumDeleteView,
    PhotoUploadView,

    FavoritePhotosView,
    RecentPhotosView,
    ToggleFavoriteView,
)

from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [

    # =========================
    # HOME
    # =========================

    path(
        '',
        AlbumListView.as_view(),
        name='album_list'
    ),

    # =========================
    # ALBUMS
    # =========================

    path(
        'album/<int:pk>/',
        AlbumDetailView.as_view(),
        name='album_detail'
    ),

    path(
        'create/',
        AlbumCreateView.as_view(),
        name='album_create'
    ),

    path(
        'update/<int:pk>/',
        AlbumUpdateView.as_view(),
        name='album_update'
    ),

    path(
        'delete/<int:pk>/',
        AlbumDeleteView.as_view(),
        name='album_delete'
    ),

    # =========================
    # PHOTO UPLOAD
    # =========================

    path(
        'album/<int:album_pk>/upload/',
        PhotoUploadView.as_view(),
        name='photo_upload'
    ),

    # =========================
    # FAVORITES
    # =========================

    path(
        'favorites/',
        FavoritePhotosView.as_view(),
        name='favorites'
    ),

    path(
        'favorite/<int:pk>/',
        ToggleFavoriteView.as_view(),
        name='toggle_favorite'
    ),

    # =========================
    # RECENT PHOTOS
    # =========================

    path(
        'recent/',
        RecentPhotosView.as_view(),
        name='recent_photos'
    ),

    # =========================
    # AUTH
    # =========================

    path(
        'signup/',
        SignUpView.as_view(),
        name='signup'
    ),

    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='albums/login.html'
        ),
        name='login'
    ),

    path(
        'logout/',
        auth_views.LogoutView.as_view(
            next_page='album_list'
        ),
        name='logout'
    ),
]


# =========================
# MEDIA FILES
# =========================

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,
                          document_root=settings.MEDIA_ROOT)
