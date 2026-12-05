from django.urls import path

from task_app import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),
    path('task_create/',views.task_create, name='task_create'),
    path('task_list/',views.task_list, name='task_list'),
    path('task_detail/<int:pk>/',views.task_detail, name='task_detail'),
    path('task_update/<int:pk>/',views.task_update, name='task_update'),
    path('task_delete/<int:pk>/',views.task_delete, name='task_delete'),
]