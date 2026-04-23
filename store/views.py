from django.contrib import messages
from django.db.models import Prefetch, Q
from django.shortcuts import get_object_or_404, redirect, render

from .models import Cart, CartItem, Category, Product


def get_or_create_cart(request):
    if not request.session.session_key:
        request.session.create()
    cart, _ = Cart.objects.get_or_create(session_key=request.session.session_key)
    return cart


def home(request):
    featured_products = (
        Product.objects.filter(featured=True)
        .select_related('category', 'category__parent')
        .prefetch_related('images')[:8]
    )
    featured_categories = Category.objects.filter(featured=True, parent__isnull=True)[:4]
    latest_products = (
        Product.objects.select_related('category', 'category__parent')
        .prefetch_related('images')[:8]
    )
    return render(
        request,
        'store/home.html',
        {
            'featured_products': featured_products,
            'featured_categories': featured_categories,
            'latest_products': latest_products,
        },
    )


def product_list(request):
    category_slug = request.GET.get('category', '')
    subcategory_slug = request.GET.get('subcategory', '')
    query = request.GET.get('q', '').strip()

    products = Product.objects.select_related('category', 'category__parent').prefetch_related('images')
    selected_category = None
    selected_subcategory = None

    if category_slug:
        selected_category = get_object_or_404(Category, slug=category_slug, parent__isnull=True)
        products = products.filter(Q(category=selected_category) | Q(category__parent=selected_category))

    if subcategory_slug:
        selected_subcategory = get_object_or_404(Category, slug=subcategory_slug, parent__isnull=False)
        products = products.filter(category=selected_subcategory)

    if query:
        products = products.filter(
            Q(name__icontains=query)
            | Q(short_description__icontains=query)
            | Q(description__icontains=query)
        )

    parent_categories = Category.objects.filter(parent__isnull=True).prefetch_related(
        Prefetch('children', queryset=Category.objects.order_by('display_order', 'name'))
    )

    return render(
        request,
        'store/product_list.html',
        {
            'products': products,
            'parent_categories': parent_categories,
            'selected_category': selected_category,
            'selected_subcategory': selected_subcategory,
            'query': query,
        },
    )


def product_detail(request, slug):
    product = get_object_or_404(
        Product.objects.select_related('category', 'category__parent').prefetch_related('images'),
        slug=slug,
    )
    related_products = (
        Product.objects.filter(category=product.category)
        .exclude(pk=product.pk)
        .prefetch_related('images')[:4]
    )
    return render(
        request,
        'store/product_detail.html',
        {
            'product': product,
            'related_products': related_products,
        },
    )


def cart_detail(request):
    cart = get_or_create_cart(request)
    return render(request, 'store/cart.html', {'cart': cart})


def add_to_cart(request, product_id):
    product = get_object_or_404(Product, pk=product_id, in_stock=True)
    cart = get_or_create_cart(request)
    quantity = max(int(request.POST.get('quantity', 1)), 1)
    item, created = CartItem.objects.get_or_create(cart=cart, product=product, defaults={'quantity': quantity})
    if not created:
        item.quantity += quantity
        item.save()
    messages.success(request, f'{product.name} added to cart.')
    return redirect(request.POST.get('next') or 'store:cart')


def update_cart(request, item_id):
    cart = get_or_create_cart(request)
    item = get_object_or_404(CartItem, pk=item_id, cart=cart)
    quantity = max(int(request.POST.get('quantity', 1)), 0)
    if quantity == 0:
        item.delete()
        messages.info(request, 'Item removed from cart.')
    else:
        item.quantity = quantity
        item.save()
        messages.success(request, 'Cart updated.')
    return redirect('store:cart')


def remove_from_cart(request, item_id):
    cart = get_or_create_cart(request)
    item = get_object_or_404(CartItem, pk=item_id, cart=cart)
    item.delete()
    messages.info(request, 'Item removed from cart.')
    return redirect('store:cart')
