import math
from django.db import models
from django.utils.translation import gettext_lazy as t
from django.utils.text import slugify
from django.utils.html import strip_tags
from datetime import timedelta
from django.utils import timezone
from django.urls import reverse

class TimeMixin(models.Model):
    create_date = models.DateTimeField(t('Date de création'), auto_now_add=True)
    update_date = models.DateTimeField(t('Date de modification'), auto_now=True)

    class Meta:
        abstract = True


"""base model"""
class Category(TimeMixin):
    name = models.CharField(t('Nom'), max_length=200, db_index=True)

    def __str__(self):
        return self.name
    

class Blog(TimeMixin):
    full_name = models.CharField(t('Nom complet'))
    cat = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="blogs")
    title = models.CharField(t('Titre'), max_length=200, db_index=True)
    content = models.TextField(t('Description de l\article'), max_length=500)
    is_published = models.BooleanField(t('Publié'), default=True, db_index=True)
    slug = models.SlugField(max_length=50, unique=True, blank=True)

    class Meta:
        ordering = ['-create_date'] 

    def __str__(self) -> str:
        cat_n = self.cat.name if self.cat else "cat"
        return f'{self.title} - {cat_n}'

    def get_absolute_url(self):
        return reverse('blog_detail', kwargs={'slug': self.slug})

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)

        super().save(*args, **kwargs)

    @property
    def author(self) -> str:
        return self.full_name if self.full_name else "admin."

    @property
    def was_recent(self) -> bool:
        now = timezone.now()
        return now - timedelta(days=7) <= self.create_date <= now

    @property
    def cat_name(self) -> str:
        return self.cat.name if self.cat else "cat."

    @property
    def read_time(self) -> int:
        text = strip_tags(self.content)
        word_count = len(text.split())

        return max(1, math.ceil(word_count / 200))
