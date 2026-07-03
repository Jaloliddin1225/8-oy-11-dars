from debug_toolbar.store import serialize
from rest_framework.test import APITestCase
from main.models import Car
from django.urls import reverse
from main.serializers import CarSerializer
from django.contrib.auth.models import User

class CarTestCase(APITestCase):
    def setUp(self):


        self.user = User.objects.create(username='Toxir')

        self.car1 = Car.objects.create(model_name='BMW', price=30, color='blue', )
        self.car2 = Car.objects.create(model_name='BMW M4', price=40, color='RGB')
        self.car3 = Car.objects.create(model_name='BMW M4 Competition', price=43, color='pink')

    def test_get(self):
        url = reverse('car-list')


        self.client.force_authenticate(self.user)

        response = self.client.get(url)

        serializer = CarSerializer([self.car1,self.car2, self.car3],many=True)


        self.assertEqual(response.data['results'],serializer.data)


    # def test_search(self):
    #     url = reverse('car-list')
    #     self.client.force_authenticate(self.user)
    #     response = self.client.get(url,data={'search':'BMW'})
    #     serializer = CarSerializer([self.car1,self.car2],many=True)
    #     self.assertEqual(response.status_code,200)
    #     self.assertEqual(response.data['results'],serializer.data)

    def test_order(self):
        url  = reverse('car-list')
        self.client.force_authenticate(self.user)
        response = self.client.get(url,data={'ordering':'price'})
        serializer = CarSerializer([self.car1,self.car3,self.car2],many=True)


        self.assertEqual(response.status_code,200)
        self.assertEqual(response.data['results'],serializer.data)

    def test_filter(self):
        url = reverse('car-list')
        self.client.force_authenticate(self.user)
        response = self.client.get(url, data={'model_name': 'BMW'})