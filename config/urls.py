"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path

from tienda_app.api.views import CompraAPIView, LibroListAPIView

urlpatterns = [
    path("api/v1/comprar/", CompraAPIView.as_view(), name="comprar"),
    path("api/v1/libros/", LibroListAPIView.as_view(), name="libros"),
    path("api/v1/productos/", LibroListAPIView.as_view(), name="productos"),
    path('admin/', admin.site.urls),
    path('tienda/', include('tienda_app.urls')),
]
