
import django_filters

from django_filters.widgets import DateRangeWidget

from .models import Post


class PostFilter(django_filters.FilterSet):

    created_on = django_filters.DateFromToRangeFilter(
        field_name='created_on',
        widget=DateRangeWidget(
            attrs={'type': 'date'}
        )
    )

    class Meta:
        model = Post

        fields = ['created_on']
