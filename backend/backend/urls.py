"""
URL configuration for backend project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app imp
    # # path('about/', views.about, name='about'),ort views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from online_shop import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('home/', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('post/', views.posts, name='posts'), 
    path('create_post/', views.create_post, name='create_post'),
    # path('products/', views.products, name='products'),
    # path('contact/', views.contact, name='contact'),
    # path('services/', views.services, name='services'),
    # path('products/', views.products, name='products'),
    # path('blog/', views.blog, name='blog'),
    # path('gallery/', views.gallery, name='gallery'),
    # path('news/', views.news, name='news'),
    # path('portfolio/', views.portfolio, name='portfolio'),
    # path('team/', views.team, name='team'),
    # path('faq/', views.faq, name='faq'),
    # path('help/', views.help_page, name='help'),
    # path('pricing/', views.pricing, name='pricing'),
    # path('profile/', views.profile, name='profile'),
    # path('settings/', views.settings, name='settings'),
    
]

