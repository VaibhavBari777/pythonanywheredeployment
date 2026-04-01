
from django.contrib import admin
from django.urls import path,include
from django.conf import settings
from django.conf.urls.static import static
from . import views
urlpatterns = [  
    path('admin/', admin.site.urls),
    path('',views.home, name= "home"),
    path('about/',views.about,name = "about"),
    path('contact/',views.contact,name = "contact"),
    path('form/', views.form, name = "form"),
    path('chai/',include('myapp1.urls')),
    path('modeltesting/',include('modeltesting.urls')),
    # myproject/urls.py
    path('pagination/', include('pagination.urls')),
    path('modelform/', include('modelform.urls')),
    path('fbvcbv/',include('fbvcbv.urls')),
    path('authentication/', include('authentication.urls')),
    path('middleware/', include('mymiddleware.urls')),
    path('demoredis/', include('demoredis.urls')),  # ← correct

]+static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)
