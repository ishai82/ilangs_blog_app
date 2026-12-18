from django.urls import path
from . import views

urlpatterns = [
    path('', views.index_page, name="index"),
    path('les-articles/', views.blog_page, name="blog_list"),
    path('article/a/<slug:slug>/', views.blog_detail, name="blog_detail"),
    path('publier-un-article/', views.PublishCreateView.as_view(), name="blog_create")
]

