from rest_framework import serializers
from .models import CarBrand, Car, Comment,Publisher


class CarSerializerForBrand(serializers.ModelSerializer):
    class Meta:
        model = Car
        # fields = '__all__'
        exclude = ['brand']


class CarBrandSerializerForDetail(serializers.ModelSerializer):


    cars = CarSerializerForBrand(many=True, read_only=True, source='car_set')


    class Meta:
        model = CarBrand
        fields = '__all__'

class CarBrandSerializer(serializers.ModelSerializer):
    class Meta:
        model = CarBrand
        fields = '__all__'



class CarBrandSerializerForCar(serializers.ModelSerializer):
    class Meta:
        model = CarBrand
        fields = '__all__'


class CarSerializer(serializers.ModelSerializer):
    # publisher_name = serializers.CharField(source='publisher.name')
    class Meta:
        model = Car
        # fields = '__all__'
        exclude = ['model_name']
        extra_kwargs = {
            'brand':{
                'write_only':True
            }
        }

class PublisherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Publisher
        fields = '__all__'

class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ['text', 'id']

# class CarSerializer(serializers.ModelSerializer):
#
#     my_brand = serializers.ChoiceField(choices=CarBrand.objects.all(),write_only=True)
#
#
#     class Meta:
#         model = Car
#         fields = '__all__'
#         depth = 1
#
#     def create(self, validated_data):
#         brand = validated_data.pop('my_brand')
#         car = Car.objects.create(**validated_data,brand = brand)
#         return car
#
#
#     def update(self, instance, validated_data):
#         instance.brand = validated_data.pop('my_brand') if validated_data.get('my_brand') else instance.brand
#
#         for attr,value in validated_data.items():
#             setattr(instance,attr,value)
#         instance.save()
#         return instance
