from django.test import TestCase
from django.contrib.auth.models import User
from .models import Category, Product

class InventoryViewTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='password123')
        self.category = Category.objects.create(name='Elektronik', description='Elektronik ürünler')
        self.product = Product.objects.create(
            name='Test Bilgisayarı',
            sku='TEST-SKU-123',
            price=15000.00,
            stock=10,
            critical_level=3,
            category=self.category
        )

    def test_product_list_requires_login(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 302)  

    def test_product_list_view_success_after_login(self):
        self.client.login(username='testuser', password='password123')
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)  
        self.assertContains(response, 'Test Bilgisayarı')  

    def test_product_creation(self):
        product_count_before = Product.objects.count()
        Product.objects.create(
            name='Yeni Monitör',
            sku='MON-456',
            price=3500.00,
            stock=5,
            category=self.category
        )
        self.assertEqual(Product.objects.count(), product_count_before + 1)