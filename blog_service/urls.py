from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView  # ← добавить

urlpatterns = [
    path('admin/', admin.site.urls),
    path('articles/', include('articles.urls')),
    path('', RedirectView.as_view(url='/articles/', permanent=True)),  # ← добавить
]