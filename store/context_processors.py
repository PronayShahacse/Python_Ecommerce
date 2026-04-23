from .models import Cart, Category


def storefront(request):
    categories = Category.objects.filter(parent__isnull=True).prefetch_related('children')
    cart_count = 0

    if request.session.session_key:
        try:
            cart = Cart.objects.get(session_key=request.session.session_key)
            cart_count = cart.total_items
        except Cart.DoesNotExist:
            cart_count = 0

    return {
        'nav_categories': categories,
        'cart_count': cart_count,
    }
