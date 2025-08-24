from django.urls import path
from . import views

app_name = 'to_do_app'

urlpatterns = [
    path('', views.task_list, name='task_list'),
    path('delete/<int:pk>/', views.task_delete, name='task-delete'),
    path('complete/<int:pk>/', views.task_complete, name='task-complete'),
    path('edit/<int:pk>/', views.task_edit, name='task-edit'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

]

# path('update/<int:pk>/', views.task_update, name='task-update'),
