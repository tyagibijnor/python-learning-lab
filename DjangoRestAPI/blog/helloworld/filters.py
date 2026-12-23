
import django_filters
from django.contrib.auth.models import User
from django_filters.widgets import DateRangeWidget

from .models import Post


class PostFilter(django_filters.FilterSet):

    created_on = django_filters.DateFromToRangeFilter(
        field_name='created_on',
        widget=DateRangeWidget(
            attrs={'type': 'date'}
        )
    )

    created_by = django_filters.ModelChoiceFilter(
        queryset=User.objects.all()
    )

    class Meta:
        model = Post

        fields = [
            'created_on',
            'created_by',
        ]
