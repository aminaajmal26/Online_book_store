from django.shortcuts import render
from .forms import*
from .models import*
from django.shortcuts import render,redirect

#
#  Create your views here.
def add_book(request):
    form=BookForm
    if request.method=="POST":
        form=BookForm(request.POST)
        if form.is_valid():
            title=form.cleaned_data['title']
            author = form.cleaned_data['author'] 
            category = form.cleaned_data['category'] 
            price = form.cleaned_data['price'] 
            description = form.cleaned_data['description']
            Book.objects.create(
                title=title,
                author=author,
                category=category,
                price=price,
                description=description
            )
    return render(request,'add_book.html',{'form':form})


def add_category(request):
    if request.method=="POST":
        form=CategoryForm(request.POST)
        if form.is_valid():
            form.save()
        return render(request,'add_category.html',{'form':form})
    else:
        form=CategoryForm
    return render(request,'add_category.html',{'form':form})

# def admin_dashboard(request):
#     total_books= Book.objects.count()
#     total_categories = Category.objects.count()
#     return render(request,'admin_page.html' ,{
#         'total_books': total_books,
#         'total_categories': total_categories
#     })

def dashboard(request):
    total_books = Book.objects.count()
    total_categories = Category.objects.count()

    return render(request, "admin_page.html", {
        "total_books": total_books,
        "total_categories": total_categories,
    })




def category_list(request):
    cat=Category.objects.all()
    return render(request,'category_list.html',{'cat':cat})

def book_list(request): 
    books = Book.objects.all()
    return render(request,'book_list.html',{'books':books})


def edit_book(request, id): 
    book = Book.objects.get(id=id)
    if request.method == 'POST': 
        form = BookForm(request.POST) 
        if form.is_valid(): 
            book.title = form.cleaned_data['title']
            book.author = form.cleaned_data['author']
            book.category = form.cleaned_data['category']
            book.price = form.cleaned_data['price']
            book.description = form.cleaned_data['description']
            book.save()
            return redirect('book_list')
    else: 
        form = BookForm(initial={
            'title': book.title,
            'author': book.author,
            'category': book.category,
            'price': book.price,
            'description': book.description
        })

    return render(request, 'edit_book.html', {'form': form})

def edit_category(request, id):
    category = Category.objects.get(id=id)

    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            return redirect('category_list')
    else:
        # this runs for GET request — important!
        form = CategoryForm(instance=category)

    return render(request, 'edit_category.html', {'form': form})


def delete_book(request, id):
    book = Book.objects.get(id=id)
    book.delete()
    return redirect('book_list')

def delete_category(request, id):
    category = Category.objects.get(id=id)
    category.delete()
    return redirect('category_list')



def admin_login(request):
    return render(request, 'home.html')

def user_login(request):
    return render(request, 'home.html')