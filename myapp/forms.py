from django import forms
from .models import Testimony

class TestimonyForm(forms.ModelForm):
    class Meta:
        model = Testimony
        fields = ['name', 'image', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Your Name', 'class': 'form-input'}),
            'message': forms.Textarea(attrs={'placeholder': 'Write your testimony...', 'class': 'form-textarea', 'rows': 4}),
        }



from django import forms
from .models import Prayer

class PrayerForm(forms.ModelForm):
    class Meta:
        model = Prayer
        fields = ['name', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your Name'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Your Prayer'}),
        }



from django import forms

class MultiImageForm(forms.Form):
    images = forms.FileField(
        widget=forms.FileInput(attrs={'Multiple': True}),  # for HTML multiple select
        required=True,
        label="Select up to 40 images"
    )

    def clean_images(self):
        files = self.files.getlist('images')  # get all uploaded files
        if len(files) > 40:
            raise forms.ValidationError("You can upload a maximum of 40 images.")
        return files
