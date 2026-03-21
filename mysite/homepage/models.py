from django.db import models

class Vent(models.Model):
    """
    Model to store user vents/stories
    """
    content = models.TextField(help_text="Share your worries, problems, or personal stories...")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Vent from {self.created_at.strftime('%Y-%m-%d %H:%M')}"
