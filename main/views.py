
from django.shortcuts import render
from django.conf import settings
import os

def home(request):
    submitted = False
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        unit_type = request.POST.get('unit_type')
        print(f"New Lead: {name} | {email} | {phone} | {unit_type}")
        submitted = True

    frames_dir = os.path.join(settings.BASE_DIR, 'static', 'frames')
    frame_count = 0
    if os.path.exists(frames_dir):
        frame_count = len([f for f in os.listdir(frames_dir) if f.endswith('.webp')])

    return render(request, 'index.html', {
        'submitted': submitted,
        'frame_count': frame_count,
    })
