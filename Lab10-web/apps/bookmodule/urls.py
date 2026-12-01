from django.urls import path 
from . import views
app_name = 'books'
urlpatterns = [ path('', views.index, name='index'), path('index2/int:val1/', views.index2), path('int:bookId/', views.viewbook),
path('books/', views.list_books, name='list_books'),
path('books/one/', views.view_one_book, name='view_one_book'),
path('aboutus/', views.aboutus, name='aboutus'),
path('html5/links', views.links, name='links'),
path('html5/text/formatting', views.formatting, name='formatting'),
path('html5/listing', views.listing, name='listing'),
path('html5/tables', views.tables, name='tables'),
path('search', views.search, name='search'),
path('simple/query', views.simple_query, name='simple_query'),
path('complex/query', views.complex_query, name='complex_query'),
path('lab9_part1/listbooks', views.lab9_part1_listbooks, name='lab9_part1_listbooks'),
path('lab9_part1/addbook', views.lab9_part1_addbook, name='lab9_part1_addbook'),
path('lab9_part1/editbook/<int:id>', views.lab9_part1_editbook, name='lab9_part1_editbook'),
path('lab9_part1/deletebook/<int:id>', views.lab9_part1_deletebook, name='lab9_part1_deletebook'),
path('lab9_part2/listbooks', views.lab9_part2_listbooks, name='lab9_part2_listbooks'),
path('lab9_part2/addbook', views.lab9_part2_addbook, name='lab9_part2_addbook'),
path('lab9_part2/editbook/<int:id>', views.lab9_part2_editbook, name='lab9_part2_editbook'),
path('lab9_part2/deletebook/<int:id>', views.lab9_part2_deletebook, name='lab9_part2_deletebook'),
]