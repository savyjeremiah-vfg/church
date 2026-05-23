from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.utils import timezone
from django.db.models import Case, When, Value, BooleanField
from django.contrib.auth.decorators import login_required
from .models import Image, Testimony, Testimonys


# -----------------------------------------------
# STATIC PAGES
# -----------------------------------------------
def home(request):
    return render(request, "home.html")

def connectgroup(request):
    return render(request, "connectgroup.html")

def eventsingle(request):
    return render(request, "eventsingle.html")

def events(request):
    return render(request, "events.html")

def style(request):
    return render(request, "style.html")

def volunteer(request):
    return render(request, "volunteer.html")

# def contact(request):
#     return render(request, "contact.html")

def nav(request):
    return render(request, "nav.html")

def styles(request):
    return render(request, "styles.html")


# -----------------------------------------------
# DISPLAY ALL IMAGES
# -----------------------------------------------
def image(request):
    images = Image.objects.all()
    return render(request, "image.html", {"images": images})


# -----------------------------------------------
# OLD TESTIMONY FORM (Testimony model)
# -----------------------------------------------
def Media(request):
    if request.method == "POST":
        name = request.POST.get("name")
        message = request.POST.get("message")
        image = request.FILES.get("image")

        if not name or not message:
            messages.error(request, "Name and message are required.")
            return redirect('media_form')

        Testimony.objects.create(
            name=name,
            message=message,
            image=image
        )

        messages.success(request, "Your testimony has been submitted successfully!")
        return redirect('testimony_page')

    return render(request, "Media.html")


# -----------------------------------------------
# NEW TESTIMONY FORM (Testimonys model)
# -----------------------------------------------
def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        message = request.POST.get('message')
        image = request.FILES.get('image')

        Testimonys.objects.create(
            name=name,
            message=message,
            image=image
        )

        return redirect("testimony")

    return render(request, "contact.html")


# SUCCESS PAGE (Corrected Function Name)
def testimony(request):
    return render(request, "testimony_success.html")


# -----------------------------------------------
# PAGE TO READ ALL NEW TESTIMONIES
# -----------------------------------------------
def read(request):
    testimonies = Testimonys.objects.order_by('-created_at')
    return render(request, "read.html", {"testimonies": testimonies})




from django.shortcuts import render, redirect
from django.utils import timezone
from datetime import timedelta
from .models import Prayer
from .forms import PrayerForm

def submit_prayer(request):
    if request.method == 'POST':
        form = PrayerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('prayer_thanks')
    else:
        form = PrayerForm()

    # Clean up expired prayers (older than 24 hours)
    expired_time = timezone.now() - timedelta(hours=24)
    Prayer.objects.filter(submitted_at__lt=expired_time).delete()

    # Show all prayers that are not expired
    prayers = Prayer.objects.filter(submitted_at__gte=expired_time).order_by('-submitted_at')

    return render(request, 'prayer.html', {'form': form, 'prayers': prayers})

def prayer_thanks(request):
    return render(request, 'prayer_thanks.html')







from django.shortcuts import render, redirect
from .forms import MultiImageForm
from .models import Image

def Images(request):
    if request.method == 'POST':
        form = MultiImageForm(request.POST, request.FILES)
        if form.is_valid():
            files = request.FILES.getlist('images')  
            for f in files:
                Image.objects.create(title=f.name, image=f)
            return redirect('image')  
    else:
        form = MultiImageForm()
    return render(request, 'Images.html', {'form': form})
