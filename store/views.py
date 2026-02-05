from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Order, OrderItem
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.contrib import messages

def product_list(request):
    products = Product.objects.all()
    return render(request, 'store/product_list.html', {'products': products})

def product_detail(request, pk):
    p = get_object_or_404(Product, pk=pk)
    return render(request, 'store/product_detail.html', {'product': p})

def add_to_cart(request):
    if request.method != 'POST':
        return redirect('store:product_list')

    pid = request.POST.get('product_id')
    qty = int(request.POST.get('quantity', 1))
    product = get_object_or_404(Product, pk=pid)

    cart = request.session.get('cart', {})

    if pid in cart:
        cart[pid]['quantity'] += qty
    else:
        cart[pid] = {
            'quantity': qty,
            'price': float(product.price),
            'name': product.name,
            'size': product.size,
            'image': product.image.url if product.image else None
        }

    request.session['cart'] = cart
    request.session.modified = True   # IMPORTANT

    messages.success(request, f"Added {product.name} ({qty}) to cart.")
    return redirect('store:product_list')


def cart_view(request):
    cart = request.session.get('cart', {})

    items = []
    total = 0

    for pid, info in cart.items():
        subtotal = info['price'] * info['quantity']
        total += subtotal
        items.append({
            'product_id': pid,
            'name': info['name'],
            'quantity': info['quantity'],
            'price': info['price'],
            'image': info.get('image'),
            'subtotal': subtotal,
        })

    return render(request, 'store/cart.html', {
        'items': items,
        'total': total
    })

def update_cart(request):
    if request.method != 'POST':
        return redirect('store:cart')

    pid = request.POST.get('product_id')
    action = request.POST.get('action')
    qty = request.POST.get('quantity')

    cart = request.session.get('cart', {})

    if pid in cart:

        if action == 'delete':
            del cart[pid]

        elif action == 'update':
            qty = int(qty)
            if qty <= 0:
                del cart[pid]
            else:
                cart[pid]['quantity'] = qty

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('store:cart')


@login_required
@transaction.atomic
def checkout(request):
    cart = request.session.get('cart', {})
    if not cart:
        messages.error(request, "Cart is empty.")
        return redirect('store:product_list')

    order = Order.objects.create(user=request.user)
    for pid, info in cart.items():
        product = get_object_or_404(Product, pk=pid)
        qty = info['quantity']
        OrderItem.objects.create(order=order, product=product, quantity=qty, price=product.price)
    # clear cart
    request.session['cart'] = {}
    messages.success(request, "Order placed successfully!")
    return redirect('store:orders')

@login_required
def orders_view(request):
    # we will fetch orders and related items to avoid N+1
    orders = Order.objects.filter(user=request.user).prefetch_related('items__product').order_by('-created_at')
    return render(request, 'store/orders.html', {'orders': orders})

def recommendations_view(request):
    # Simple content-based recommendations: products sharing tags with those in cart (or user ratings)
    from django.db.models import Q
    cart = request.session.get('cart', {})
    recommended = Product.objects.none()
    tags = set()
    for pid, info in cart.items():
        p = Product.objects.filter(pk=pid).first()
        if p and p.tags:
            # assume comma-separated tags
            for t in p.tags.split(','):
                tags.add(t.strip().lower())
    if tags:
        q = Q()
        for t in tags:
            q |= Q(tags__icontains=t)
        recommended = Product.objects.filter(q).exclude(pk__in=list(cart.keys()))[:12]
    else:
        recommended = Product.objects.all()[:12]
    return render(request, 'store/recommendations.html', {'products': recommended})
