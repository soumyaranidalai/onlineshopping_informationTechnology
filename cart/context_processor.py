from .cart import Cart 

#create context processor to our cart can work all pages

def cart(request):
    #Return the default data from our cart
    return {'cart':Cart(request)}