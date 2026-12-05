from django import tasks
from django.forms import forms

from task_app.models import User, task


from django import forms


class registration_form(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model = User
        fields = ['username', 'email', 'password']
    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
        return user



class login_form(forms.Form):
    class Meta:
        model = User
        fields = ('email','password')

class TaskForm(forms.ModelForm):
    class Meta:
        model= task
        fields= ('title','description','completed')

