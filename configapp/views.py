from drf_yasg.utils import swagger_auto_schema
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from configapp.models import Category, Products, Suppliers
from configapp.serializer import CategorySerializers, ProductsSerializers, SuppliersSerializers


#
# @swagger_auto_schema(
#     method = 'get',
#     responses= {200: ActorSerializers(many=True)}
# )
#
# @swagger_auto_schema(
#     method = 'post',
#     request_body= ActorSerializers,
#     responses= {201: ActorSerializers(many=True)}
# )
#
# @api_view(['GET', 'POST'])
# def actor_get_post(request):
#     if request.method == 'GET':
#         actors = Actor.objects.all()
#         serializer = ActorSerializers(actors, many = True)
#         return Response(data = serializer.data, status = status.HTTP_200_OK)
#     elif request.method == 'POST':
#         print(request.data)
#         serializer = ActorSerializers(data=request.data)
#         if serializer.is_valid(raise_exception = True):
#             serializer.save()
#             return Response(data = serializer.data, status = status.HTTP_201_CREATED)
#
# @swagger_auto_schema(
#     method = 'get',
#     responses= {200: MovieSerializers(many=True)}
# )
#
# @swagger_auto_schema(
#     method = 'post',
#     request_body= MovieSerializers,
#     responses= {201: MovieSerializers(many=True)}
# )
# @api_view(['GET', 'POST'])
# def movie_get_post(request):
#     if request.method == 'GET':
#         movies = Movie.objects.all()
#         serializer = MovieSerializers(movies, many = True)
#         return Response(data = serializer.data, status = status.HTTP_200_OK)
#     elif request.method == 'POST':
#         print(request.data)
#         serializer = MovieSerializers(data=request.data)
#         if serializer.is_valid(raise_exception = True):
#             serializer.save()
#             return Response(data = serializer.data, status = status.HTTP_201_CREATED)


@swagger_auto_schema(
    method = 'get',
    responses= {200: CategorySerializers(many=True)}
)

@swagger_auto_schema(
    method = 'post',
    request_body= CategorySerializers,
    responses= {201: CategorySerializers(many=True)}
)

@api_view(['GET', 'POST'])
def category_get_post(request):
    if request.method == 'GET':
        categories = Category.objects.all()
        serializer = CategorySerializers(categories, many = True)
        return Response(data = serializer.data, status = status.HTTP_200_OK)
    elif request.method == 'POST':
        print(request.data)
        serializer = CategorySerializers(data=request.data)
        if serializer.is_valid(raise_exception = True):
            serializer.save()
            return Response(data = serializer.data, status = status.HTTP_201_CREATED)

@swagger_auto_schema(
    method = 'get',
    responses= {200: ProductsSerializers(many=True)}
)

@swagger_auto_schema(
    method = 'post',
    request_body= ProductsSerializers,
    responses= {201: ProductsSerializers(many=True)}
)

@api_view(['GET', 'POST'])
def products_get_post(request):
    if request.method == 'GET':
        products = Products.objects.all()
        serializer = ProductsSerializers(products, many = True)
        return Response(data = serializer.data, status = status.HTTP_200_OK)
    elif request.method == 'POST':
        print(request.data)
        serializer = ProductsSerializers(data=request.data)
        if serializer.is_valid(raise_exception = True):
            serializer.save()
            return Response(data = serializer.data, status = status.HTTP_201_CREATED)

@swagger_auto_schema(
    method = 'get',
    responses= {200: SuppliersSerializers(many=True)}
)

@swagger_auto_schema(
    method = 'post',
    request_body= SuppliersSerializers,
    responses= {201: SuppliersSerializers(many=True)}
)

@api_view(['GET', 'POST'])
def suppliers_get_post(request):
    if request.method == 'GET':
        suppliers = Suppliers.objects.all()
        serializer = SuppliersSerializers(suppliers, many = True)
        return Response(data = serializer.data, status = status.HTTP_200_OK)
    elif request.method == 'POST':
        print(request.data)
        serializer = SuppliersSerializers(data=request.data)
        if serializer.is_valid(raise_exception = True):
            serializer.save()
            return Response(data = serializer.data, status = status.HTTP_201_CREATED)