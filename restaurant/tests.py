from django.test import TestCase
from .models import Menu

class MenuTest(TestCase):
    def test_get_item(self):
        item = Menu.objects.create(name="LemonTart", price=12, description="Deliciously sweet and sour dessert")
        self.assertEqual(str(item), "LemonTart")