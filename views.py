from decimal import Decimal
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import CheckoutForm, SignUpForm
from .models import Product, Order, OrderItem

def _cart_products(request):
    cart = request.session.get('cart', {})
    products, total = [], Decimal('0.00')
    for product_id, quantity in cart.items():
        product = Product.objects.filter(pk=product_id, stock__gt=0).first()
        if product:
            quantity = min(int(quantity), product.stock)
            subtotal = product.price * quantity
            products.append({'product': product, 'quantity': quantity, 'subtotal': subtotal})
            total += subtotal
    return products, total

def home(request):
    featured = Product.objects.filter(is_featured=True, stock__gt=0)[:4]
    if not featured.exists():
        featured = Product.objects.filter(stock__gt=0)[:4]
    return render(request, 'store/home.html', {'featured': featured})

def product_list(request):
    products = Product.objects.filter(stock__gt=0)
    query = request.GET.get('q', '').strip()
    category = request.GET.get('category', '')
    if query:
        products = products.filter(name__icontains=query) | products.filter(description__icontains=query)
    if category:
        products = products.filter(category=category)
    return render(request, 'store/product_list.html', {'products': products, 'query': query, 'category': category, 'categories': Product.CATEGORY_CHOICES})

def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    return render(request, 'store/product_detail.html', {'product': product})

@require_POST
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    if product.stock < 1:
        messages.error(request, 'This product is out of stock.')
        return redirect('product_detail', slug=product.slug)
    cart = request.session.get('cart', {})
    key = str(product_id)
    cart[key] = min(int(cart.get(key, 0)) + 1, product.stock)
    request.session['cart'] = cart
    messages.success(request, f'{product.name} added to your cart.')
    return redirect(request.POST.get('next') or 'cart')

def cart_detail(request):
    items, total = _cart_products(request)
    return render(request, 'store/cart.html', {'items': items, 'total': total})

@require_POST
def update_cart(request, product_id):
    cart = request.session.get('cart', {})
    key = str(product_id)
    product = get_object_or_404(Product, pk=product_id)
    try:
        quantity = int(request.POST.get('quantity', 1))
    except ValueError:
        quantity = 1
    if quantity <= 0:
        cart.pop(key, None)
    else:
        cart[key] = min(quantity, product.stock)
    request.session['cart'] = cart
    return redirect('cart')

@require_POST
def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    cart.pop(str(product_id), None)
    request.session['cart'] = cart
    return redirect('cart')

@login_required
def checkout(request):
    items, total = _cart_products(request)
    if not items:
        messages.info(request, 'Your cart is empty.')
        return redirect('product_list')
    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                # Recheck stock inside the transaction before creating the order.
                for item in items:
                    product = Product.objects.select_for_update().get(pk=item['product'].pk)
                    if product.stock < item['quantity']:
                        messages.error(request, f'Not enough stock for {product.name}. Please update your cart.')
                        return redirect('cart')
                data = form.cleaned_data
                order = Order.objects.create(user=request.user, total=total, **data)
                for item in items:
                    product = Product.objects.select_for_update().get(pk=item['product'].pk)
                    OrderItem.objects.create(order=order, product=product, product_name=product.name, price=product.price, quantity=item['quantity'])
                    product.stock -= item['quantity']
                    product.save(update_fields=['stock'])
            request.session['cart'] = {}
            messages.success(request, f'Order #{order.pk} placed successfully! This is a demo checkout; no payment was collected.')
            return redirect('orders')
    else:
        form = CheckoutForm(initial={'full_name': request.user.get_full_name(), 'email': request.user.email})
    return render(request, 'store/checkout.html', {'form': form, 'items': items, 'total': total})

@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user).prefetch_related('items')
    return render(request, 'store/orders.html', {'orders': orders})

def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Welcome to ShopSphere! Your account is ready.')
            return redirect('home')
    else:
        form = SignUpForm()
    return render(request, 'store/signup.html', {'form': form})
