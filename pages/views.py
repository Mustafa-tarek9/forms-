
from django.shortcuts import render, redirect
from .models import Contact
from .forms import ContactForm, FeedbackForm

# Way 1: Manual HTML form
def contact_manual(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")
        Contact.objects.create(name=name, email=email, message=message)
        return redirect("contact_manual")
    return render(request, "pages/contact_manual.html")

# Way 2: Using forms.Form
def contact_form(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            Contact.objects.create(**form.cleaned_data)
            return redirect("contact_form")
    else:
        form = ContactForm()
    return render(request, "pages/contact_form.html", {"form": form})

# Way 3: Using ModelForm
def feedback_form(request):
    if request.method == "POST":
        form = FeedbackForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("feedback_form")
    else:
        form = FeedbackForm()
    return render(request, "pages/feedback_form.html", {"form": form})
