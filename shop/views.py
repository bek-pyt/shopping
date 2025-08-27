from django.core.paginator import Paginator
from django.shortcuts import render
from django.utils.http import escape_leading_slashes

from .models import Product


def product_list(request):
    search_query=request.GET.get('q')
    if search_query:
        product=Product.objects.filter(title__icontains=search_query)
    else:
        product=Product.objects.all()

    paginator=Paginator(product,2)
    page_number=request.GET.get('page')
    page_obj=paginator.get_page(page_number)

    return render(request,'shop/product_list.html',{
        'page_obj':page_obj,
        'search_query':search_query
    })

