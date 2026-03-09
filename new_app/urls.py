from django.urls import path

from new_app import views, user_views

urlpatterns = [
    path('',views.index, name = 'index'),
    path('login_view', views.login_view, name = 'login_view'),
    path('dashboard', views.dashboard, name='dashboard'),
    path('user_register', views.user_register, name = 'user_register'),
    path('user_base', user_views.user_base, name='user_base'),
    path('add_task', user_views.add_task, name='add_task'),
    path('view_tasks', user_views.view_tasks, name='view_tasks'),
    path('edit_task/<int:id>', user_views.edit_task, name='edit_task'),
    path('delete_task/<int:id>', user_views.delete_task, name='delete_task'),
    path('task_details/<int:id>', user_views.task_details, name='task_details'),
    path('user_logout', views.user_logout, name='user_logout'),

]