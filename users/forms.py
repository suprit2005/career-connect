from django import forms

class EmailForm(forms.Form):
    sender = forms.EmailField(label="Your Email")
    receiver = forms.EmailField(label="Receiver Email")
    subject = forms.CharField(max_length=150)
    message = forms.CharField(widget=forms.Textarea)