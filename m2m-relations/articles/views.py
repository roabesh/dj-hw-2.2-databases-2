from django.shortcuts import render

from articles.models import Article


def articles_list(request):
    template = 'articles/news.html'
    
    # используйте этот параметр для упорядочивания результатов
    # https://docs.djangoproject.com/en/3.1/ref/models/querysets/#django.db.models.query.QuerySet.order_by
    ordering = '-published_at'
    
    # Используем prefetch_related для оптимизации запросов к связанным scopes и tags
    articles = Article.objects.prefetch_related('scopes__tag').order_by(ordering)
    
    context = {
        'object_list': articles
    }

    return render(request, template, context)
