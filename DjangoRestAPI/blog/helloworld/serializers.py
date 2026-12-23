from rest_framework import serializers
from .models import Post
from django.contrib.auth.models import User


class PostSerializer(serializers.ModelSerializer):

    created_by = serializers.SlugRelatedField(
        queryset=User.objects.all(),
        slug_field='username'
    )

    class Meta:
        model = Post

        fields = [
            'id',
            'title',
            'content',
            'created_on',
            'updated_on',
            'created_by',
        ]

        read_only_fields = [
            'id',
            'created_on',
            'updated_on',
        ]