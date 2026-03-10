# from django.shortcuts import render, get_object_or_404
# from .cart import Cart
# from store.models import Product
# from django.http import JsonResponse

# # Create your views here.
# def cart_summary(request):
#     return render(request,'cart_summary.html',{})

# def cart_add(request):
#     #get the cart
#     cart = Cart(request)
#     #test for POST
#     if request.POST.get('action') == 'post':
#         #get stuff
#         product_id = int(request.POST.get('product_id'))
#         #lookup product in db
#         product = get_object_or_404(Product, id=product_id)

#         #save to session
#         cart.add( product=product)

#         #return response
#         response = JsonResponse({'Product Name:': product.name})
#         return response
    

# def cart_delete(request):
#     pass

# def cart_update(request):
#     pass 





from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from .cart import Cart
from store.models import Product

def cart_summary(request):

    cart = Cart(request)
    cart_products = cart.get_prods
    quantities = cart.get_quants
    return render(request, 'cart_summary.html', {"cart_products":cart_products,"quantities":quantities})

def cart_add(request):
    cart = Cart(request)
    if request.POST.get('action') == 'post':
        # ✅ Fixed typo
        product_id = int(request.POST.get('product_id'))
        product_qty = int(request.POST.get('product_qty'))

        # ✅ Get product
        product = get_object_or_404(Product, id=product_id)

        # ✅ Fixed argument name
        cart.add(product=product, quantity=product_qty )

        # get cart quantity
        cart_quantity = cart.__len__()

        # ✅ Return proper JSON response
        return JsonResponse({'qty': cart_quantity})

    # ✅ Always return a response even if not POST
    return JsonResponse({'error': 'Invalid request'}, status=400)

def cart_delete(request):
    pass

def cart_update(request):
    pass 
