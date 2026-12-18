from django.shortcuts import render, get_object_or_404, redirect
from .models import Blog, Category
from django.db.models import QuerySet, Q
from django.db import transaction
from django.views.generic import CreateView
from django.urls import reverse_lazy
from .forms import BlogForm

""" services"""
def _base_qs_blog() -> QuerySet[Blog]:
    return Blog.objects.filter(is_published=True).select_related('cat')


def get_blogs(
    cat_id: int | str | None = None,
    search: str | None = None,
    limit: int | None = None,
) -> QuerySet[Blog]:
    qs = _base_qs_blog()
    if cat_id:
        qs = qs.filter(cat_id=cat_id)
    if search:
        qs = qs.filter(
            Q(title__icontains=search)
            | Q(content__icontains=search)
            | Q(full_name__icontains=search)
        )
    if limit:
        qs = qs[:limit]
    return qs
    

def get_blog(slug: str) -> Blog:
    return get_object_or_404(_base_qs_blog(), slug=slug)


def get_cats() -> QuerySet[Category]:
    return Category.objects.all()


@transaction.atomic
def create_blog(
    *,
    full_name: str,
    cat: Category | int,
    title: str,
    content: str,
) -> Blog:

    blog = Blog(
        full_name=full_name,
        cat=cat if isinstance(cat, Category) else None,
        cat_id=cat if isinstance(cat, int) else None,
        title=title.strip(),
        content=content.strip(),
    )

    blog.full_clean()
    blog.save()

    return blog



"""view """
def index_page(request):
    recent_articles = Blog.objects.filter(is_published=True).select_related('cat').order_by('-create_date')[:3]
    context = {
        'recent_articles': recent_articles
    }
    return render(request, 'index.html', context=context)


def blog_page(request):
    search = request.GET.get("q", "").strip()
    cat_id = request.GET.get("cat")

    blogs = get_blogs(cat_id=cat_id, search=search)
    cats = get_cats()

    context = {
        "blogs": blogs,
        "cats": cats,
        "search": search,
        "selected_cat": cat_id,
    }
    return render(request, "blogs.html", context=context)


def blog_detail(request, slug):
    blog = get_blog(slug=slug)

    return render(request, 'blog_detail.html', context={
        'blog': blog,
        'slug': slug
    })


class PublishCreateView(CreateView):
    form_class = BlogForm
    template_name = "publish.html"
    success_url = reverse_lazy('blog_list')

    def form_valid(self, form):
        self.object = create_blog(**form.cleaned_data)
        return redirect(self.get_success_url())
