from django import forms
from .models import DiaryEntry, Reminder
from django.contrib.auth.models import User

class UserRegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password != confirm_password:
            raise forms.ValidationError(
                "password and confirm_password does not match"
            )

class DiaryEntryForm(forms.ModelForm):
    class Meta:
        model = DiaryEntry
        fields = ['title', 'content', 'category', 'mood']
        widgets = {
            'content': forms.Textarea(attrs={'rows': 5}),
        }

from django.utils import timezone

class ReminderForm(forms.ModelForm):
    class Meta:
        model = Reminder
        fields = ['reminder_text', 'reminder_date']
        widgets = {
            'reminder_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }

    def clean_reminder_date(self):
        reminder_date = self.cleaned_data.get('reminder_date')
        if reminder_date and reminder_date < timezone.now():
            raise forms.ValidationError("Reminder date cannot be in the past.")
        return reminder_date
