from django.shortcuts import render
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from .models import Todo
from .serializers import TodoSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.reverse import reverse


# Create your views here.
class TodoListCreateAPIView(ListCreateAPIView):
    queryset = Todo.objects.all()
    serializer_class = TodoSerializer
    def get_queryset(self):
        return self.queryset.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class TodoRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Todo.objects.all()
    serializer_class = TodoSerializer
    def get_queryset(self):
        return self.queryset.filter(user=self.request.user)
    
class ROOTAPIVIEW(APIView):

    def get(self, request, format=None):
        return Response({
            'todo-list-create': reverse('todo-list-create', request=self.request),
            'todo-detail': reverse('todo-detail', request=self.request, kwargs={'pk': 1}),
        })
         
    