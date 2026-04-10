"""
URL configuration for garbage_management_system project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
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
from django.conf.urls.static import static
from django.conf import settings
from . import settings
from . import views
from django.contrib.auth import logout
from django.shortcuts import redirect

def custom_logout(request):
    logout(request)
    return redirect('/')

urlpatterns = [
    path('', views.landing_page,name='landing_page'),
    path('admin/logout/', custom_logout, name='custom_admin_logout'),
    path('admin/', admin.site.urls),
    path('login/', views.user_login, name="login"),
    path('register/', views.register, name="register"),
    path('user_side_nav/', views.user_side_nav, name="user_side_nav"),
    path('gc_side_nav/', views.gc_side_nav, name="gc_side_nav"),
    path('user_logout/', views.user_logout, name='user_logout'),
    path('index/', views.index, name='index'),
    path('Create_complaint/<str:email>', views.Create_complaint, name='Create_complaint'),
    path('feedbacks_master_byUsers/<str:email>', views.feedbacks_byUsers, name='feedbacks_master_byUsers'),
    path('feedbacks_master_byGC/<str:email>', views.feedbacks_byGC, name='feedbacks_master_byGC'),
    path('User_profile/<str:email>', views.User_profile, name='User_profile'),
    path('GC_profile/<str:email>', views.GC_profile, name='GC_profile'),
    path('User_view_complaints/<str:email>', views.User_view_complaints, name='User_view_complaints'),
    path('User_view_complaint/<str:email>/<int:id>', views.User_view_complaint, name='User_view_complaint'),
    path('GC_view_complaints/<str:email>', views.GC_view_complaints, name='GC_view_complaints'),
    path('GC_view_complaint/<str:email>/<int:id>', views.GC_view_complaint, name='GC_view_complaint'),


]+ static(settings.STATIC_URL, document_root=settings.BASE_DIR / 'static') + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

admin.site.site_header = 'Garbage Management System'
admin.site.site_title = 'GMS Admin Portal'
admin.site.index_title = 'Welcome to GMS Admin Dashboard'
