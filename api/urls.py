from django.urls import path
from .import views


urlpatterns = [
    path('', views.ROOTAPIVIEW.as_view(), name='api-root'),
    path('todo/', views.TodoListCreateAPIView.as_view(), name='todo-list-create'),
    path('todo/<int:pk>/', views.TodoRetrieveUpdateDestroyAPIView.as_view(), name='todo-detail'),
]
