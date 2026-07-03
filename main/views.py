from rest_framework.viewsets import ModelViewSet
from rest_framework import permissions
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.pagination import CursorPagination, LimitOffsetPagination, PageNumberPagination
from .models import Car, CarBrand, Publisher
from .serializers import (CarSerializer, CarBrandSerializer, CarBrandSerializerForDetail, PublisherSerializer, )
from rest_framework.permissions import IsAuthenticated


class BrandPagination(CursorPagination):
    page_size = 2
    ordering = ['address']


class CarPagination(PageNumberPagination):
    page_size = 3


class PublisherPagination(CursorPagination):
    page_size = 2
    ordering = ['name']


class CarBrandViewSet(ModelViewSet):
    queryset = CarBrand.objects.all().prefetch_related('car_set')
    serializer_class = CarBrandSerializer
    filter_backends = [SearchFilter, OrderingFilter, DjangoFilterBackend]
    search_fields = ['name', 'country']
    ordering_fields = ['name', 'country']
    filterset_fields = ['name', 'country']
    pagination_class = BrandPagination

    # ordering = ['name']

    def get_serializer_class(self):
        if self.kwargs.get('pk'):
            return CarBrandSerializerForDetail
        return self.serializer_class


class CarViewSets(ModelViewSet):
    # queryset = Car.objects.all().select_related('publisher').only('id','price')
    queryset = Car.objects.all().select_related('publisher').defer('model_name')
    serializer_class = CarSerializer
    pagination_class = CarPagination
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['model_name', 'color']
    ordering_fields = ['model_name', 'color']
    permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        if self.request.user.is_staff:
            return CarSerializer
        return self.serializer_class


class PublisherApiViewSets(ModelViewSet):
    queryset = Publisher.objects.all()
    serializer_class = PublisherSerializer
    pagination_class = PublisherPagination
# class CarBrandApiview(ListCreateAPIView):
#     queryset =CarBrand.objects.all()
#     serializer_class = CarBrandSerializer
#     permission_classes = [MyIsAuthenticatedOrReadONly]
#
#
#
# class CarBrandDetailApiView(RetrieveUpdateDestroyAPIView):
#     queryset = CarBrand.objects.all()
#     serializer_class = CarBrandSerializer
#
#
# class CarApiview(ListCreateAPIView):
#     serializer_class = CarSerializer
#     # permission_classes = [DjangoModelPermissions]
#
#     def get_queryset(self):
#         brand_id =self.kwargs.get('brand_id')
#         if brand_id:
#             return Car.objects.filter(brand_id = brand_id)
#         return Car.objects.all()
#
#
# class CarDetailApiView(RetrieveUpdateDestroyAPIView):
#     queryset = Car.objects.all()
#     serializer_class = CarSerializer
#     lookup_url_kwarg = 'car_id'
#
#
# class CommentApiView(ListCreateAPIView):
#     queryset = Comment.objects.all()
#     serializer_class = CommentSerializer
#     permission_classes = [MyIsAuthenticatedOrReadONly]
#
#     def perform_create(self, serializer):
#         serializer.validated_data['user'] = self.request.user
#         serializer.validated_data['car_id'] = self.kwargs.get('car_id')
#         serializer.save()
#
# class CommentDetailApiView(RetrieveUpdateDestroyAPIView):
#     queryset = Comment.objects.all()
#     serializer_class = CommentSerializer
#     permission_classes = [MyIsAuthenticatedOrReadONly]
