from django.contrib import admin
from .models import Blog, Category


class BlogInline(admin.TabularInline):
    model = Blog
    extra = 0
    fields = ("title", "full_name", "is_published", "create_date")
    readonly_fields = ("create_date",)
    show_change_link = True


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "blog_count")
    search_fields = ("name",)
    inlines = [BlogInline]

    @admin.display(description="Articles")
    def blog_count(self, obj):
        return obj.blogs.count()


@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ("title", "cat", "author", "is_published", "read_time", "create_date")
    list_filter = ("is_published", "cat", "create_date")
    search_fields = ("title", "content", "full_name")
    list_editable = ("is_published",)
    exclude = ("slug",)
    readonly_fields = ("create_date",)
    date_hierarchy = "create_date"
    actions = ("publish_selected", "unpublish_selected")

    @admin.action(description="Publier les articles sélectionnés")
    def publish_selected(self, request, queryset):
        queryset.update(is_published=True)

    @admin.action(description="Mettre en brouillon les articles sélectionnés")
    def unpublish_selected(self, request, queryset):
        queryset.update(is_published=False)