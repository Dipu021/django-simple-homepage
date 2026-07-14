from django.contrib import admin
from .models import *

admin.site.register(Author)
admin.site.register(Customer)
admin.site.register(Buy)
admin.site.register(Address)
admin.site.register(LivesIn)

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'price')
    list_filter = ('author', 'price')
    search_fields = ('title', 'author')