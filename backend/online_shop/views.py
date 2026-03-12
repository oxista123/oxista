from django.shortcuts import render
from .forms import PostsForm

def home(request):
    text = "This is test text"
    context = {"text": text}
    return render(request,"home.html", context)

def about(request):
    text = "This is test text for ABOUT PAGE"
    context = {"text": text}
    return render(request,"about.html", context)

def posts(request):
    context = {
        "form": PostsForm()
    }
    return render(request, "posts.html")

def create_post(request):
    context = {}
    
    return render(request, "create_post.html",context)
    




# def products(request):
#     # keep navbar (base.html) but blank content area
#     return render(request, "products.html")

# def contact(request):
#     # keep navbar (base.html) but blank content area
#     return render(request, "contact.html")
#     return render(request, "contact.html", {"text": "contact"})

# def services(request):
#     return render(request, "services.html", {"text": "services"})

# def products(request):
#     return render(request, "products.html", {"text": "products"})

# def blog(request):
#     return render(request, "blog.html", {"text": "blog"})

# def gallery(request):
#     return render(request, "gallery.html", {"text": "gallery"})

# def news(request):
#     return render(request, "news.html", {"text": "news"})

# def portfolio(request):
#     return render(request, "portfolio.html", {"text": "portfolio"})

# def team(request):
#     return render(request, "team.html", {"text": "team"})

# def faq(request):
#     return render(request, "faq.html", {"text": "faq"})

# def help_page(request):
#     return render(request, "help.html", {"text": "help_page"})

# def pricing(request):
#     return render(request, "pricing.html", {"text": "pricing"})

# def profile(request):
#     return render(request, "profile.html", {"text": "profile"})

# def settings(request):
#     return render(request, "settings.html", {"text": "settings"})
                  




