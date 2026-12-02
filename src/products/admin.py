from django.contrib import admin

from .models import Category, Comment, Product, Tag  # import the new Tag Model


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "created_at")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("id","name", "category", "price", "average_rating", "rating_count", "created_at")
    list_select_related = ("category",)
    filter_horizontal = ("tags",)  # helps to select and filter all tagged products in a asy way.


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("product", "user", "guest_name", "rating", "created_at")
    list_filter = ("rating", "created_at")
    search_fields = ("guest_name", "guest_email", "text", "user__username")


# Annotation for the Tagmodel in Admin page
@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "created_at", "updated_at")
    prepopulated_fields = {"slug": ("name",)}
