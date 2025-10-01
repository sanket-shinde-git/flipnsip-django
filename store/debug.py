from store.models import Product, Variation
p = Product.objects.first()
Variation.objects.filter(product=p, variation_category='color', is_active=True)