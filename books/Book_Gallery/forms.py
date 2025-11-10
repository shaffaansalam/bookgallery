from django import forms
from .models import BookPost
from .models import Register
from .models import OrderList
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class BookPostForm(forms.ModelForm):
    class Meta:
        model=BookPost
        fields='__all__'
    widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter title'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Write your content'}),
            'price': forms.NumberInput(attrs={'class': 'form-control','placeholder': 'Enter price'}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control' }),
        }
    
class RegisterForm(UserCreationForm):
    address = forms.CharField(widget=forms.Textarea(attrs={'rows': 2}))
    phone_number = forms.CharField(max_length=15)
    about = forms.CharField(widget=forms.Textarea(attrs={'rows': 3}), required=False)
    notable_works = forms.CharField(widget=forms.Textarea(attrs={'rows': 3}), required=False)

    class Meta:
        model = User
        fields = ['username', 'email','password1']

class OrderListForm(forms.ModelForm):
    class Meta:
        model = OrderList
        fields = []
        # widgets = {
        #     'buyer_address': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Your address'}),
        #     'buyer_phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your phone number'}),
        # }