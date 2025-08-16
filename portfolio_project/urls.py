from django.contrib import admin
from django.urls import path, include
from main import views as main_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', main_views.home, name='home'),
    path('skills/', main_views.skills, name='skills'),
    path('projects/', main_views.projects, name='projects'),
    path('education/', main_views.education, name='education'),
    path('contact/', main_views.contact, name='contact'),
    path('ask-ai/', include('askai_pro.urls')),
]
