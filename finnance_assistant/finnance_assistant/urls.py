from django.contrib import admin
from django.urls import path
from InvestPro.views import base, Login, Signup, Logout, complete_profile, Dashboard, Chatbot
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", base, name="base"),
    path("login/", Login, name="Login"),  
    path("signup/", Signup, name="Signup"),  
    path('logout/', Logout, name='Logout'),
    path("dashboard/", Dashboard, name="Dashboard"),  
    path('complete_profile/', complete_profile, name='complete_profile'),
    path("chatbot/", Chatbot, name="Chatbot"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
