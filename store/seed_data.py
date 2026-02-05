import os, django
os.environ.setdefault('DJANGO_SETTINGS_MODULE','ecommerce.settings')
django.setup()
from django.contrib.auth.models import User
from store.models import Product, Order, OrderItem
def run():
    if not User.objects.filter(username='alice').exists():
        u1 = User.objects.create_user('alice','alice@example.com','pass1234')
    else:
        u1 = User.objects.get(username='alice')
    if not User.objects.filter(username='bob').exists():
        u2 = User.objects.create_user('bob','bob@example.com','pass1234')
    else:
        u2 = User.objects.get(username='bob')
    products = [
        {'name':'Blue T-Shirt','desc':'Comfortable cotton tee','price':299,'tags':'clothing,shirt,blue'},
        {'name':'Running Shoes','desc':'Lightweight running shoes','price':1999,'tags':'shoes,sports'},
        {'name':'Wireless Mouse','desc':'Ergonomic mouse','price':799,'tags':'electronics,mouse'},
        {'name':'Noise-cancelling Headphones','desc':'Over-ear, long battery','price':3999,'tags':'audio,headphones'},
        {'name':'Jeans','desc':'Slim fit jeans','price':1299,'tags':'clothing,jeans'},
    ]
    for p in products:
        Product.objects.get_or_create(name=p['name'], defaults={'description':p['desc'],'price':p['price'],'tags':p['tags']})
    order1 = Order.objects.create(user=u1)
    OrderItem.objects.create(order=order1, product=Product.objects.get(name='Blue T-Shirt'), quantity=1, price=299)
    OrderItem.objects.create(order=order1, product=Product.objects.get(name='Wireless Mouse'), quantity=1, price=799)
    order2 = Order.objects.create(user=u2)
    OrderItem.objects.create(order=order2, product=Product.objects.get(name='Blue T-Shirt'), quantity=1, price=299)
    OrderItem.objects.create(order=order2, product=Product.objects.get(name='Running Shoes'), quantity=1, price=1999)
    OrderItem.objects.create(order=order2, product=Product.objects.get(name='Noise-cancelling Headphones'), quantity=1, price=3999)
    print('Seeded data')
if __name__ == '__main__':
    run()
