from django.shortcuts import render
from django.http import HttpResponse
from .models import Book
from .forms import BookForm

# Create your views here.

def index(request):
    name = request.GET.get("name")or"world"
    return render(request, "bookmodule/index.html",{"name":name})

def index2(request, val1=0):
    return HttpResponse("value1 = " + str(val1))

def viewbook(request, bookId): 
    book1 = {'id': 123, 'title': 'Continuous Delivery', 'author': 'J. Humble and D. Farley'} 
    book2 = {'id': 456, 'title': 'Secrets of Reverse Engineering', 'author': 'E. Eilam'}

    targetBook = None

    if book1['id'] == bookId:
        targetBook = book1

    if book2['id'] == bookId:
        targetBook = book2

    context = {'book': targetBook}

    return render(request, 'bookmodule/show.html', context)

def list_books(request):
    return render(request, 'bookmodule/list_books.html')


def view_one_book(request):
    return render(request, 'bookmodule/one_book.html')


def aboutus(request):
    return render(request, 'bookmodule/aboutus.html')

def links(request):
    return render(request, 'bookmodule/links.html')

def formatting(request):
    return render(request, 'bookmodule/formatting.html')

def listing(request):
    return render(request, 'bookmodule/listing.html')

def tables(request):
    return render(request, 'bookmodule/tables.html')

def search(request):

    if request.method == "POST":
        string = request.POST.get('keyword').lower()
        isTitle = request.POST.get('option1')
        isAuthor = request.POST.get('option2')

        books = __getBooksList()
        newBooks = []

        for item in books:
            contained = False

            if isTitle and string in item['title'].lower():
                contained = True

            if not contained and isAuthor and string in item['author'].lower():
                contained = True

            if contained:
                newBooks.append(item)

        return render(
            request,
            'bookmodule/bookList.html',
            {'books': newBooks}
        )

    return render(request, 'bookmodule/search.html')

def __getBooksList():
    book1 = {
        'id': 12344321,
        'title': 'Continuous Delivery',
        'author': 'J.Humble and D. Farley'
    }

    book2 = {
        'id': 56788765,
        'title': 'Reversing: Secrets of Reverse Engineering',
        'author': 'E. Eilam'
    }

    book3 = {
        'id': 43211234,
        'title': 'The Hundred-Page Machine Learning Book',
        'author': 'Andriy Burkov'
    }

    return [book1, book2, book3]

def simple_query(request):
    mybooks = Book.objects.filter(title__icontains='Machine')
    return render(request, 'bookmodule/bookList.html', {'books': mybooks})

def complex_query(request):
    mybooks = Book.objects.filter(
        author__isnull=False,
        title__icontains='Continuous',
        edition__gte=2
    ).exclude(price__lte=100)[:10]

    if len(mybooks) >= 1:
        return render(request, 'bookmodule/bookList.html', {'books': mybooks})
    else:
        return render(request, 'bookmodule/index.html')


def lab9_part1_listbooks(request):
    books = Book.objects.all()

    return render(
        request,
        'bookmodule/lab9_part1_listbooks.html',
        {'books': books}
    )

def lab9_part1_addbook(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        author = request.POST.get('author')
        price = request.POST.get('price')
        edition = request.POST.get('edition')

        Book.objects.create(
            title=title,
            author=author,
            price=price,
            edition=edition
        )

        books = Book.objects.all()

        return render(
            request,
            'bookmodule/lab9_part1_listbooks.html',
            {'books': books}
        )

    return render(
        request,
        'bookmodule/lab9_part1_addbook.html'
    )

def lab9_part1_editbook(request, id):
    book = Book.objects.get(id=id)

    if request.method == 'POST':
        book.title = request.POST.get('title')
        book.author = request.POST.get('author')
        book.price = request.POST.get('price')
        book.edition = request.POST.get('edition')

        book.save()

        books = Book.objects.all()

        return render(
            request,
            'bookmodule/lab9_part1_listbooks.html',
            {'books': books}
        )

    return render(
        request,
        'bookmodule/lab9_part1_editbook.html',
        {'book': book}
    )

def lab9_part1_deletebook(request, id):
    book = Book.objects.get(id=id)
    book.delete()

    books = Book.objects.all()

    return render(
        request,
        'bookmodule/lab9_part1_listbooks.html',
        {'books': books}
    )

def lab9_part2_listbooks(request):
    books = Book.objects.all()
    return render(
        request,
        'bookmodule/lab9_part2_listbooks.html',
        {'books': books}
    )


def lab9_part2_addbook(request):
    if request.method == 'POST':
        form = BookForm(request.POST)

        if form.is_valid():
            form.save()
            books = Book.objects.all()
            return render(
                request,
                'bookmodule/lab9_part2_listbooks.html',
                {'books': books}
            )
    else:
        form = BookForm()

    return render(
        request,
        'bookmodule/lab9_part2_addbook.html',
        {'form': form}
    )


def lab9_part2_editbook(request, id):
    book = Book.objects.get(id=id)

    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)

        if form.is_valid():
            form.save()
            books = Book.objects.all()
            return render(
                request,
                'bookmodule/lab9_part2_listbooks.html',
                {'books': books}
            )
    else:
        form = BookForm(instance=book)

    return render(
        request,
        'bookmodule/lab9_part2_editbook.html',
        {'form': form}
    )


def lab9_part2_deletebook(request, id):
    book = Book.objects.get(id=id)
    book.delete()

    books = Book.objects.all()
    return render(
        request,
        'bookmodule/lab9_part2_listbooks.html',
        {'books': books}
    )