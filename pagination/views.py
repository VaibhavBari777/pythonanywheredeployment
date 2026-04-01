# pagination/views.py

from django.shortcuts import render
from django.core.paginator import Paginator
from .models import Article

def article_list(request):
    all_articles = Article.objects.all()

    paginator = Paginator(all_articles, 4)          # 5 articles per page

    page_number = request.GET.get('page', 1)        # get ?page= from URL
    page_obj    = paginator.get_page(page_number)   # safe — handles invalid page

    return render(request, 'pagination/article_list.html', {
        'page_obj'  : page_obj,
        'paginator' : paginator,
    })