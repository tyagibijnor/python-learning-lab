
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import Post
from .serializers import PostSerializer
from .permissions import IsOwner
from .filters import PostFilter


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

        return Post.objects.filter(
            created_by=self.request.user
        )

    def perform_create(self, serializer):

        serializer.save(
            created_by=self.request.user
        )


class PostDetailView(generics.RetrieveUpdateDestroyAPIView):

    serializer_class = PostSerializer

    permission_classes = [
        IsAuthenticated,
        IsOwner
    ]

    def get_queryset(self):

        return Post.objects.filter(
            created_by=self.request.user
        )
