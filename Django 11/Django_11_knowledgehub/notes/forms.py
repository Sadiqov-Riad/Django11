from django import forms
from django.core.exceptions import ValidationError


class ContactForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField()
    message = forms.CharField(widget=forms.Textarea)


class NoteForm(forms.Form):
    CATEGORY_CHOICES = [
        ("study", "study"),
        ("work", "work"),
        ("personal", "personal"),
    ]

    title = forms.CharField(max_length=100)
    content = forms.CharField(widget=forms.Textarea)
    category = forms.ChoiceField(choices=CATEGORY_CHOICES)
    tags = forms.CharField(required=False)

    def clean_title(self):
        title = self.cleaned_data["title"].strip()
        if title.lower().startswith("test"):
            raise ValidationError("Title must not start with 'test'.")
        return title
