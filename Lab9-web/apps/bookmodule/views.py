from django.shortcuts import render
from django.http import HttpResponse
from .models import Book, Publisher, Author
from django.db.models import Q
from django.db.models import Count, Sum, Avg, Max, Min, F, FloatField, ExpressionWrapper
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


def lab8_task1(request):
    books = Book.objects.filter(Q(price__lte=80))
    return render(request, 'bookmodule/bookList.html', {'books': books})

def lab8_task2(request):
    books = Book.objects.filter(
        Q(edition__gt=3) &
        (Q(title__icontains='qu') | Q(author__icontains='qu'))
    )

    return render(request, 'bookmodule/bookList.html', {'books': books})

def lab8_task3(request):
    books = Book.objects.filter(
        ~Q(edition__gt=3) &
        (~Q(title__icontains='qu') | ~Q(author__icontains='qu'))
    )

    return render(request, 'bookmodule/bookList.html', {'books': books})

def lab8_task4(request):
    books = Book.objects.all().order_by('title')
    return render(request, 'bookmodule/bookList.html', {'books': books})

def lab8_task5(request):
    stats = Book.objects.aggregate(
        count=Count('id'),
        total=Sum('price'),
        average=Avg('price'),
        maximum=Max('price'),
        minimum=Min('price')
    )

    return render(request, 'bookmodule/task5.html', {'stats': stats})

def lab8_task7(request):
    cities = Address.objects.annotate(student_count=Count('student'))

    return render(
        request,
        'bookmodule/task7.html',
        {'cities': cities}
    )

def lab9_task1(request):
    total_quantity = Book.objects.aggregate(
        total=Sum('quantity')
    )['total'] or 0

    books = Book.objects.all()

    for book in books:
        if total_quantity > 0:
            book.percentage = (book.quantity / total_quantity) * 100
        else:
            book.percentage = 0

    return render(
        request,
        'bookmodule/lab9_task1.html',
        {
            'books': books,
            'total_quantity': total_quantity
        }
    )

def lab9_task2(request):
    publishers = Publisher.objects.annotate(
        total_stock=Sum('book__quantity')
    )

    return render(
        request,
        'bookmodule/lab9_task2.html',
        {'publishers': publishers}
    )

def lab9_task3(request):
    publishers = Publisher.objects.all()

    results = []

    for publisher in publishers:
        oldest_book = Book.objects.filter(
            publisher=publisher
        ).order_by('pubdate').first()

        results.append({
            'publisher': publisher,
            'oldest_book': oldest_book
        })

    return render(
        request,
        'bookmodule/lab9_task3.html',
        {'results': results}
    )

def lab9_task4(request):
    publishers = Publisher.objects.annotate(
        average_price=Avg('book__price'),
        minimum_price=Min('book__price'),
        maximum_price=Max('book__price')
    )

    return render(
        request,
        'bookmodule/lab9_task4.html',
        {'publishers': publishers}
    )

def lab9_task5(request):
    publishers = Publisher.objects.annotate(
        highly_rated_books=Count(
            'book',
            filter=Q(book__rating__gte=4)
        )
    )

    return render(
        request,
        'bookmodule/lab9_task5.html',
        {'publishers': publishers}
    )

def lab9_task6(request):
    publishers = Publisher.objects.annotate(
        matching_books=Count(
            'book',
            filter=Q(
                book__price__gt=50,
                book__quantity__lt=5,
                book__quantity__gte=1
            )
        )
    )

    return render(
        request,
        'bookmodule/lab9_task6.html',
        {'publishers': publishers}
    )