from django.contrib import admin
from .models import Book, Order, OrderItem

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'price', 'edition')
    search_fields = ('title', 'author')
    list_filter = ('author', 'price')
    fields = ('title', 'author', 'price', 'image', 'edition', 'ratings','description')


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ('book_title', 'price')  # خليهم للعرض فقط


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'total_price', 'created_at', 'books_list')
    inlines = [OrderItemInline]

    def books_list(self, obj):
        return ", ".join([item.book_title for item in obj.order_items.all()])
    books_list.short_description = "Books"


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'order', 'book_title', 'price')
