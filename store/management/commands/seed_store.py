from django.core.management.base import BaseCommand

from store.models import Category, Product, ProductImage


class Command(BaseCommand):
    help = 'Seed demo categories and products for the storefront.'

    def handle(self, *args, **options):
        self.stdout.write('Creating demo categories and products...')

        categories = [
            {
                'name': 'Mobile Accessories',
                'description': 'Chargers, cables, earbuds, and everyday carry upgrades for phones and tablets.',
                'image_url': 'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?auto=format&fit=crop&w=1200&q=80',
                'featured': True,
                'display_order': 1,
                'children': [
                    'Chargers',
                    'Cables',
                    'Earbuds',
                ],
            },
            {
                'name': 'Laptop Accessories',
                'description': 'Keyboards, mice, stands, and hubs for a sharper work setup.',
                'image_url': 'https://images.unsplash.com/photo-1498050108023-c5249f4df085?auto=format&fit=crop&w=1200&q=80',
                'featured': True,
                'display_order': 2,
                'children': [
                    'Mouse',
                    'Keyboard',
                    'Stands',
                ],
            },
            {
                'name': 'Electronic Essentials',
                'description': 'Portable power, speakers, and desk-ready electronics to complete the setup.',
                'image_url': 'https://images.unsplash.com/photo-1468495244123-6c6c332eeece?auto=format&fit=crop&w=1200&q=80',
                'featured': True,
                'display_order': 3,
                'children': [
                    'Power Banks',
                    'Hubs',
                    'Speakers',
                ],
            },
        ]

        category_map = {}
        for entry in categories:
            parent, _ = Category.objects.update_or_create(
                slug=entry['name'].lower().replace(' ', '-'),
                defaults={
                    'name': entry['name'],
                    'description': entry['description'],
                    'image_url': entry['image_url'],
                    'featured': entry['featured'],
                    'display_order': entry['display_order'],
                    'parent': None,
                },
            )
            category_map[parent.name] = parent
            for index, child_name in enumerate(entry['children'], start=1):
                child, _ = Category.objects.update_or_create(
                    slug=child_name.lower().replace(' ', '-'),
                    defaults={
                        'name': child_name,
                        'parent': parent,
                        'description': f'{child_name} under {parent.name}',
                        'display_order': index,
                    },
                )
                category_map[child.name] = child

        products = [
            {
                'name': 'VoltPro GaN 65W Charger',
                'category': 'Chargers',
                'short_description': 'Compact fast charger for phones, tablets, and lightweight laptops.',
                'description': 'A travel-friendly GaN charger with dual ports, fast charging support, and a clean matte finish for modern work kits.',
                'price': '39.00',
                'featured': True,
                'images': [
                    'https://images.unsplash.com/photo-1583863788434-e58a36330cf0?auto=format&fit=crop&w=1200&q=80',
                    'https://images.unsplash.com/photo-1615526675159-e248c3021d3f?auto=format&fit=crop&w=1200&q=80',
                ],
            },
            {
                'name': 'Orbit USB-C Braided Cable',
                'category': 'Cables',
                'short_description': 'Durable braided cable with fast data and charging support.',
                'description': 'Designed for daily use with reinforced strain relief, tidy cable management, and a premium woven exterior.',
                'price': '16.00',
                'featured': True,
                'images': [
                    'https://images.unsplash.com/photo-1583394838336-acd977736f90?auto=format&fit=crop&w=1200&q=80',
                    'https://images.unsplash.com/photo-1546868871-7041f2a55e12?auto=format&fit=crop&w=1200&q=80',
                ],
            },
            {
                'name': 'Pulse Air Wireless Earbuds',
                'category': 'Earbuds',
                'short_description': 'Pocket-sized earbuds with clear audio and all-day comfort.',
                'description': 'Balanced sound, noise isolation, and a compact case make these ideal for commuting, calls, and focused work sessions.',
                'price': '59.00',
                'featured': True,
                'images': [
                    'https://images.unsplash.com/photo-1606220588913-b3aacb4d2f46?auto=format&fit=crop&w=1200&q=80',
                    'https://images.unsplash.com/photo-1588423771073-b8903fbb85b5?auto=format&fit=crop&w=1200&q=80',
                ],
            },
            {
                'name': 'Glide Precision Mouse',
                'category': 'Mouse',
                'short_description': 'Ergonomic wireless mouse for everyday productivity.',
                'description': 'A refined shape, silent clicks, and responsive tracking make this mouse an easy upgrade for laptop users and desk setups.',
                'price': '28.00',
                'featured': True,
                'images': [
                    'https://images.unsplash.com/photo-1527814050087-3793815479db?auto=format&fit=crop&w=1200&q=80',
                    'https://images.unsplash.com/photo-1613141411244-0e4ac259d217?auto=format&fit=crop&w=1200&q=80',
                ],
            },
            {
                'name': 'TypeWave Mechanical Keyboard',
                'category': 'Keyboard',
                'short_description': 'Compact keyboard with tactile switches and a minimal layout.',
                'description': 'Clean keycaps, satisfying feedback, and a desk-friendly profile built for long work sessions and sleek setups.',
                'price': '89.00',
                'featured': False,
                'images': [
                    'https://images.unsplash.com/photo-1511467687858-23d96c32e4ae?auto=format&fit=crop&w=1200&q=80',
                    'https://images.unsplash.com/photo-1541140532154-b024d705b90a?auto=format&fit=crop&w=1200&q=80',
                ],
            },
            {
                'name': 'Rise Aluminum Laptop Stand',
                'category': 'Stands',
                'short_description': 'Minimal stand that elevates posture and improves airflow.',
                'description': 'Anodized aluminum construction pairs with anti-slip pads to create a modern workstation upgrade for home or office.',
                'price': '42.00',
                'featured': False,
                'images': [
                    'https://images.unsplash.com/photo-1516321497487-e288fb19713f?auto=format&fit=crop&w=1200&q=80',
                    'https://images.unsplash.com/photo-1496181133206-80ce9b88a853?auto=format&fit=crop&w=1200&q=80',
                ],
            },
            {
                'name': 'AmpCore 20K Power Bank',
                'category': 'Power Banks',
                'short_description': 'High-capacity battery pack for travel and backup charging.',
                'description': 'Keeps phones, earbuds, and tablets powered with dual outputs and a compact shape that slips easily into a bag.',
                'price': '49.00',
                'featured': False,
                'images': [
                    'https://images.unsplash.com/photo-1585338107529-13afc5f02586?auto=format&fit=crop&w=1200&q=80',
                    'https://images.unsplash.com/photo-1587033411391-5d9e51cce126?auto=format&fit=crop&w=1200&q=80',
                ],
            },
            {
                'name': 'DockMini USB-C Hub',
                'category': 'Hubs',
                'short_description': 'Slim multi-port hub for external displays, storage, and accessories.',
                'description': 'Expands laptop connectivity with HDMI, USB-A, SD card support, and passthrough charging in a portable format.',
                'price': '46.00',
                'featured': True,
                'images': [
                    'https://images.unsplash.com/photo-1625948515291-69613efd103f?auto=format&fit=crop&w=1200&q=80',
                    'https://images.unsplash.com/photo-1587202372775-e229f172b9d7?auto=format&fit=crop&w=1200&q=80',
                ],
            },
            {
                'name': 'EchoBeam Desk Speaker',
                'category': 'Speakers',
                'short_description': 'Compact Bluetooth speaker with room-filling sound.',
                'description': 'A simple cylindrical design with rich playback, wireless streaming, and enough style to live on a desk or bedside table.',
                'price': '72.00',
                'featured': False,
                'images': [
                    'https://images.unsplash.com/photo-1545454675-3531b543be5d?auto=format&fit=crop&w=1200&q=80',
                    'https://images.unsplash.com/photo-1507874457470-272b3c8d8ee2?auto=format&fit=crop&w=1200&q=80',
                ],
            },
        ]

        for entry in products:
            category = category_map[entry['category']]
            product, _ = Product.objects.update_or_create(
                slug=entry['name'].lower().replace(' ', '-'),
                defaults={
                    'name': entry['name'],
                    'category': category,
                    'short_description': entry['short_description'],
                    'description': entry['description'],
                    'price': entry['price'],
                    'featured': entry['featured'],
                    'in_stock': True,
                },
            )
            product.images.all().delete()
            for index, image_url in enumerate(entry['images'], start=1):
                ProductImage.objects.create(
                    product=product,
                    external_url=image_url,
                    alt_text=product.name,
                    sort_order=index,
                )

        self.stdout.write(self.style.SUCCESS('Demo storefront data created successfully.'))
