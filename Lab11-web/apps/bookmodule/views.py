from django.shortcuts import render
from django.http import HttpResponse
from .models import Book, Address, Student, Address2, Student2, Profile
from django.db.models import Q
from django.db.models import Count, Sum, Avg, Max, Min
from .forms import StudentForm, Student2Form, ProfileForm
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

def student_list(request):
    students = Student.objects.all()

    return render(
        request,
        'bookmodule/student_list.html',
        {'students': students}
    )


def student_add(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            students = Student.objects.all()

            return render(
                request,
                'bookmodule/student_list.html',
                {'students': students}
            )
    else:
        form = StudentForm()

    return render(
        request,
        'bookmodule/student_add.html',
        {'form': form}
    )


def student_edit(request, id):
    student = Student.objects.get(id=id)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            students = Student.objects.all()

            return render(
                request,
                'bookmodule/student_list.html',
                {'students': students}
            )
    else:
        form = StudentForm(instance=student)

    return render(
        request,
        'bookmodule/student_edit.html',
        {'form': form}
    )


def student_delete(request, id):
    student = Student.objects.get(id=id)
    student.delete()

    students = Student.objects.all()

    return render(
        request,
        'bookmodule/student_list.html',
        {'students': students}
    )


def student2_list(request):
    students = Student2.objects.all()

    return render(
        request,
        'bookmodule/student2_list.html',
        {'students': students}
    )


def student2_add(request):
    if request.method == 'POST':
        form = Student2Form(request.POST)

        if form.is_valid():
            form.save()
            students = Student2.objects.all()

            return render(
                request,
                'bookmodule/student2_list.html',
                {'students': students}
            )
    else:
        form = Student2Form()

    return render(
        request,
        'bookmodule/student2_add.html',
        {'form': form}
    )


def student2_edit(request, id):
    student = Student2.objects.get(id=id)

    if request.method == 'POST':
        form = Student2Form(request.POST, instance=student)

        if form.is_valid():
            form.save()
            students = Student2.objects.all()

            return render(
                request,
                'bookmodule/student2_list.html',
                {'students': students}
            )
    else:
        form = Student2Form(instance=student)

    return render(
        request,
        'bookmodule/student2_edit.html',
        {'form': form}
    )


def student2_delete(request, id):
    student = Student2.objects.get(id=id)
    student.delete()

    students = Student2.objects.all()

    return render(
        request,
        'bookmodule/student2_list.html',
        {'students': students}
    )


def profile_list(request):
    profiles = Profile.objects.all()

    return render(
        request,
        'bookmodule/profile_list.html',
        {'profiles': profiles}
    )


def profile_add(request):
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()

            profiles = Profile.objects.all()

            return render(
                request,
                'bookmodule/profile_list.html',
                {'profiles': profiles}
            )
    else:
        form = ProfileForm()

    return render(
        request,
        'bookmodule/profile_add.html',
        {'form': form}
    )