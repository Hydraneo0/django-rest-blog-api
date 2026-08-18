import django_filters
from .models import Post


class PostFilter(django_filters.FilterSet):

    created_at = django_filters.DateFilter(
        field_name='created_at',
        lookup_expr='date'
    )

    class Meta:
        model = Post
        fields = ['created_at']