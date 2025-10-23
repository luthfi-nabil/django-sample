from django.urls import path
from . import views
#Name will be used in URL section in templates
urlpatterns = [
    path('with_folder', views.sample_with_folder, name="with_folder"),
    path('without_folder', views.sample_without_folder, name="without_folder"),
]