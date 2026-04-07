from django.http import JsonResponse
from .models import Product
from django.shortcuts import get_object_or_404
from django.views.decorators.csrf import csrf_exempt
import json

@csrf_exempt
def product_list(request):
    if request.method == 'GET':
        products = Product.objects.all()
        data = []

        for product in products:
            data.append({
                "id": product.id,
                "name": product.name,
                "price": product.price,
                "description": product.description
            })

        return JsonResponse(data, safe=False)

    elif request.method == 'POST':
        body = json.loads(request.body)

        product = Product.objects.create(
            name=body['name'],
            price=body['price'],
            description=body['description']
        )

        return JsonResponse({
            "message": "Product created",
            "id": product.id
        })

@csrf_exempt
def product_detail(request, id):
    print("METHOD:", request.method)
    
    product = get_object_or_404(Product, id=id)

    if request.method == 'GET':
        data = {
            "id": product.id,
            "name": product.name,
            "price": product.price,
            "description": product.description
        }
        return JsonResponse(data)

    elif request.method == 'PUT':
        body = json.loads(request.body)

        product.name = body.get('name', product.name)
        product.price = body.get('price', product.price)
        product.description = body.get('description', product.description)

        product.save()

        return JsonResponse({"message": "Product updated"})

    elif request.method == 'DELETE':
        product.delete()
        return JsonResponse({"message": "Product deleted"})