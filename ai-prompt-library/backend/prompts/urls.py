from django.urls import path
from . import views

urlpatterns = [
    path("prompts/", views.get_prompts),
    path("prompts/create/", views.create_prompt),
    path("prompts/<int:id>/", views.get_prompt),
]