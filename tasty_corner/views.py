from django.shortcuts import render


# Create your views here.
def index(request):
    nav = 'Welcome to Tasty Corner'
    nav_p = "Discover a world of delicious flavors and culinary delights at Tasty Corner. Our menu features a wide variety of dishes, from classic favorites to innovative creations, all made with the freshest ingredients. Whether you're in the mood for a hearty meal or a light snack, we have something for everyone. Join us for an unforgettable dining experience and let your taste buds explore the magic of Tasty Corner!"
    
    content = {
        'nav': nav,
        'nav_p': nav_p
    }
    return render(request, 'tasty_corner/index.html', content)