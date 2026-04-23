from django.test import Client, TestCase
from django.urls import reverse

from .models import Category, Product, ProductImage


class StorefrontTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name='Mobile Accessories')
        self.subcategory = Category.objects.create(name='Chargers', parent=self.category)
        self.product = Product.objects.create(
            name='Fast Wall Charger',
            category=self.subcategory,
            short_description='Quick and compact charger',
            description='Reliable charger for phones and tablets.',
            price='19.99',
            featured=True,
        )
        ProductImage.objects.create(
            product=self.product,
            external_url='https://images.unsplash.com/photo-1583863788434-e58a36330cf0?auto=format&fit=crop&w=900&q=80',
            alt_text='Fast wall charger',
        )
        self.client = Client()

    def test_home_page_loads(self):
        response = self.client.get(reverse('store:home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.product.name)

    def test_add_to_cart(self):
        response = self.client.post(reverse('store:add_to_cart', args=[self.product.pk]), {'quantity': 2})
        self.assertEqual(response.status_code, 302)
        cart_response = self.client.get(reverse('store:cart'))
        self.assertContains(cart_response, self.product.name)
        self.assertContains(cart_response, '39.98')
