from django.urls import path
from . import views

urlpatterns = [
    path('lists/', views.lists_view),
    path('lists/<int:list_id>/', views.delete_list),
    path('lists/<int:list_id>/tasks/', views.tasks_view),
    path('lists/<int:list_id>/tasks/<int:task_id>/', views.task_detail),
]