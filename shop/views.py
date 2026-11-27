from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from django.db.models import Prefetch

from .models import Category, Product
from cart.forms import  CartAddProductForm
from cart.cart  import Cart
from orders.models import Order, OrderItem



def home(request):
    '''
    It will pull some 5 products as feature product.
    '''

    products = Product.objects.filter(available=True)
    sliders = products[:3]
    context = {'products': products, 'sliders': sliders}
    return render(request, 'templates/home.html', context)




def product_list(request, category_slug=None):
    ''' Retrieve all the category, and product. if category_slug is given,
       then retrieve all the product according to that category. '''

    category = None
    categories = Category.objects.all()
    products = Product.objects.filter(available=True)

    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)

    context = {
        'category': category, 
        'categories': categories, 
        'products': products,
        }

    # template = 'shop/product/list.html'
    template = 'templates/products.html'

    return render(request, template, context)



def product_detail(request, id, slug):
    '''Show the detail info of a product.'''

    product = get_object_or_404(Product, id=id, slug=slug, available=True)

    cart = Cart(request)
    product_quantity = cart.get_product_quantity(id)

    cart_product_form = CartAddProductForm()

    context = {'product': product, 
               'cart_product_form': cart_product_form,
               'product_quantity': product_quantity}
    template = 'templates/product-detail.html'

    return render(request, template, context)



def dashboard(request):
    '''
    It pull user previous orders histroy and address info.
    '''
    orders = Order.objects.filter(user=request.user).prefetch_related(
        Prefetch('items', queryset= OrderItem.objects.select_related("product"))
    )
    total_spent = 0
    
    for order in orders:
        total_spent += order.get_total_cost()

    base_url = request.build_absolute_uri("/")

    # render orders snipets
    if request.headers.get('HX-Request') and request.GET.get('order_tab'):
        html = 'templates/dashboard/orders.html'
        return render(request, html, {"orders": orders, "base_url": base_url})

    # render address snipets
    if request.headers.get('HX-Request') and request.GET.get('address_tab'):
        address = request.user.address
        html = 'templates/dashboard/address.html'
        return render(request, html, {'address': address})
    
    return render(request, 'templates/dashboard/overview.html', {'orders': orders, "total_spent": total_spent, 'base_url': base_url} )



def search(request):
    '''
    It will search the product by name and description.
    '''
    query = request.GET.get('q')
    products = Product.objects.filter(available=True)

    if query:
        products = products.filter(name__icontains=query) | products.filter(description__icontains=query)

    context = {'products': products, 'query': query}
    return render(request, 'templates/search-results.html', context)