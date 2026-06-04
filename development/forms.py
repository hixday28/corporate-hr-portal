from django import forms

from .models import DevelopmentTask


class DevelopmentTaskForm(forms.ModelForm):
    class Meta:
        model = DevelopmentTask
        fields = ["title", "description", "status"]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 3}),
        }
