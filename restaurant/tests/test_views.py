from django.contrib.auth.models import User
from django.test import TestCase
from rest_framework.authtoken.models import Token
from rest_framework.test import APIClient

from restaurant.models import Menu
from restaurant.serializers import MenuSerializer


class MenuViewTest(TestCase):

    def setUp(self):
        self.client = APIClient()

        self.user = User.objects.create_user(
            username="testuser",
            password="testpassword123",
        )

        token = Token.objects.create(user=self.user)

        self.client.credentials(
            HTTP_AUTHORIZATION=f"Token {token.key}"
        )

        Menu.objects.create(
            Title="Greek Salad",
            Price="12.50",
            Inventory=10,
        )

        Menu.objects.create(
            Title="IceCream",
            Price="80.00",
            Inventory=100,
        )

    def test_getall(self):
        response = self.client.get("/restaurant/menu/items/")

        menus = Menu.objects.all()
        serializer = MenuSerializer(menus, many=True)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data, serializer.data)


class BookingPageTest(TestCase):
    def test_valid_booking_renders_confirmation_page(self):
        response = self.client.post(
            "/restaurant/book/",
            {
                "name": "Alex",
                "number_of_guests": 2,
                "booking_date": "2027-01-15T19:30",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "book_success.html")
        self.assertContains(response, "Thank you, Alex!")
