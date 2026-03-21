from django import forms
from .models import Vent

class VentForm(forms.ModelForm):
    """
    Form for users to submit their vents/stories
    """
    class Meta:
        model = Vent
        fields = ['content']
        widgets = {
            'content': forms.Textarea(attrs={
                'class': 'vent-textarea',
                'placeholder': 'Share your worries, problems, or personal stories here... Don\'t hold back, let it all out.',
                'rows': 10,
                'cols': 50,
            })
        }
        labels = {
            'content': 'Your Story',
        }
