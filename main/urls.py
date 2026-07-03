from django.urls import path,include
from .views import (CarBrandViewSet,CarViewSets,PublisherApiViewSets)
from rest_framework.routers import SimpleRouter



router = SimpleRouter()
router.register('brands',CarBrandViewSet)
router.register('cars',CarViewSets)
router.register('publishers',PublisherApiViewSets)


urlpatterns = [

    path('',include(router.urls))

    # path('brands/', CarBrandViewSet.as_view({
    #     'get': 'list',
    #     'post': 'create'}
    # )),
    #
    #
    # path('brands/<int:pk>/', CarBrandViewSet.as_view(
    #     {
    #         'get': 'retrieve',
    #         'put': 'update',
    #         'patch': 'partial_update',
    #         'delete': 'destroy'
    #     }
    # )),
    #
    # path('cars/',CarApiview.as_view()),
    # path('cars/<int:car_id>/',CarDetailApiView.as_view()),
    # path('cars/brands/<int:brand_id>/',CarApiview.as_view()),
    # path('cars/<int:car_id>/comments',CommentApiView.as_view()),
    # path('cars/<int:car_id>/comments/<int:pk>/',CommentDetailApiView.as_view()),

]
