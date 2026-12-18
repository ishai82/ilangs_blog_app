from django import forms
from .models import Blog, Category

CL_TLWD = 'w-full rounded-none focus:outline px-3 py-4'

class BlogForm(forms.ModelForm):
    cat = forms.ModelChoiceField(
        queryset=Category.objects.all(),
        empty_label='Choisir une catégorie',
        widget=forms.Select(attrs={'class': CL_TLWD}),
    )

    class Meta:
        model = Blog
        fields = ('cat', 'full_name', 'title', 'content')
        widgets = {
            'full_name': forms.TextInput(attrs={'class': CL_TLWD, 'placeholder': 'Votre nom complet'}),
            'title': forms.TextInput(attrs={'class': CL_TLWD, 'placeholder': 'Donnez un titre'}),
            'content': forms.Textarea(attrs={'class': CL_TLWD, 'rows': 5, 'placeholder': 'Décrivez votre article....'}),
        }