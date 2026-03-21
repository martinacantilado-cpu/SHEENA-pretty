from django.shortcuts import render, redirect
from .models import Vent
from .forms import VentForm
import random

# Collection of comforting messages
COMFORTING_MESSAGES = [
    "Your feelings are valid. It's okay to feel overwhelmed sometimes.",
    "You're not alone in this struggle. Many people have felt exactly like you do.",
    "Thank you for being brave enough to share what you're going through.",
    "It's okay to not be okay. Healing starts with acknowledging your pain.",
    "Your struggles don't define you. You are so much more than your problems.",
    "Vulnerability is a sign of strength, not weakness.",
    "You deserve compassion, especially from yourself. Be gentle with yourself.",
    "What you're feeling right now is temporary. This too shall pass.",
    "Your heart is hurting, but your spirit is strong. You will get through this.",
    "Every difficult moment you survive makes you stronger.",
]

# Collection of encouraging messages
ENCOURAGING_MESSAGES = [
    "You have overcome difficult times before. You can do it again.",
    "The fact that you're still here, still trying, shows incredible strength.",
    "Take it one step at a time. You don't have to solve everything today.",
    "This challenge is an opportunity to discover just how resilient you truly are.",
    "Better days are coming. Keep moving forward, even if it's slowly.",
    "You are capable of more than you know. Believe in yourself.",
    "Your past does not define your future. You have the power to create change.",
    "Reach out to those you trust. Connection and support make all the difference.",
    "Focus on progress, not perfection. Every small step counts.",
    "You deserve happiness and peace. Keep fighting for it.",
    "Remember: You are stronger than you think, braver than you believe, and capable of more than you imagine.",
    "The world needs what you have to offer. Don't give up on yourself.",
]

def index(request):
    """
    Display the venting form
    """
    form = VentForm()
    return render(request, 'homepage/index.html', {'form': form})

def vent_submit(request):
    """
    Handle vent submission and display comforting + encouraging messages
    """
    if request.method == 'POST':
        form = VentForm(request.POST)
        if form.is_valid():
            # Save the vent to database
            vent = form.save()
            
            # Select random messages
            comforting_msg = random.choice(COMFORTING_MESSAGES)
            encouraging_msg = random.choice(ENCOURAGING_MESSAGES)
            
            # Pass to response template
            context = {
                'comforting_message': comforting_msg,
                'encouraging_message': encouraging_msg,
                'vent_id': vent.id
            }
            return render(request, 'homepage/response.html', context)
    
    return redirect('index')
