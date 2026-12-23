from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Post
from .serializers import PostSerializer
from .permissions import IsOwner
from .filters import PostFilter


@api_view(['GET'])
def hello_world(request):

    return Response({
        "message": "Hello world!"
    })


class PostListCreateView(generics.ListCreateAPIView):

    serializer_class = PostSerializer
    permission_classes = [IsAuthenticated]

    filterset_class = PostFilter

    search_fields = ['title', 'content']

    ordering_fields = ['id']
    ordering = ['id']

    def get_view_name(self):
        return "Post List"

    def get_queryset(self):
        if self.request.user.is_staff:
            return Post.objects.all()
        return Post.objects.filter(
            created_by=self.request.user
    ) 


class PostDetailView(generics.RetrieveUpdateDestroyAPIView):

    serializer_class = PostSerializer

    permission_classes = [
        IsAuthenticated,
        IsOwner
    ]

    def get_queryset(self):
        if self.request.user.is_staff:
            return Post.objects.all()
        return Post.objects.filter(
            created_by=self.request.user
    )


@api_view(['GET'])
def hello_world(request):

    return Response({
        "message": "Hello world!"
    })