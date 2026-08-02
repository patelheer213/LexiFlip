from django.http import JsonResponse
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

from .forms import RegisterForm, VocabularyForm
from .models import StudyFavorite, Vocabulary, StudyWord, UserFavorite, StudyProgress


def home(request):
    return render(request, "index.html")


# ---------------- Register ---------------- #

def register(request):

    form = RegisterForm()

    if request.method == "POST":

        form = RegisterForm(request.POST)

        if form.is_valid():

            User.objects.create_user(
                username=form.cleaned_data["username"],
                email=form.cleaned_data["email"],
                password=form.cleaned_data["password"]
            )

            messages.success(
                request,
                "Registration Successful! Please login."
            )

            return redirect("login")

    return render(
        request,
        "auth/register.html",
        {"form": form}
    )


# ---------------- Login ---------------- #

def login_view(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect("dashboard")

        else:

            messages.error(
                request,
                "Invalid Username or Password."
            )

    return render(request, "auth/login.html")


# ---------------- Logout ---------------- #

def logout_view(request):

    logout(request)

    return redirect("home")


# ---------------- Dashboard ---------------- #

def dashboard(request):

    if not request.user.is_authenticated:
        return redirect("login")

    total_words = (
        Vocabulary.objects.count() +
        StudyWord.objects.count()
    )

    vocabulary_favorites = UserFavorite.objects.filter(
        user=request.user
    ).count()

    study_favorites = StudyFavorite.objects.filter(
        user=request.user
    ).count()

    favorite_words = vocabulary_favorites + study_favorites

    studied_words = StudyProgress.objects.filter(
        user=request.user
    ).count()

    total_study_words = StudyWord.objects.count()

    if total_study_words > 0:
        progress = round(
            (studied_words / total_study_words) * 100
        )
    else:
        progress = 0

    recent_words = Vocabulary.objects.order_by("-created_at")[:3]
    return render(
        request,
        "dashboard/dashboard.html",
        {
            "total_words": total_words,
            "favorite_words": favorite_words,
            "studied_words": studied_words,
            "progress": progress,
            "recent_words": recent_words,
        }
    )

# ---------------- Add Vocabulary ---------------- #

def add_word(request):

    if not request.user.is_authenticated:
        return redirect("login")

    form = VocabularyForm()

    if request.method == "POST":

        form = VocabularyForm(request.POST)

        if form.is_valid():

            vocabulary = form.save(commit=False)

            vocabulary.user = request.user

            vocabulary.save()

            messages.success(
                request,
                "Word Added Successfully!"
            )

            return redirect("my_words")

    return render(
        request,
        "vocabulary/add_word.html",
        {
            "form": form
        }
    )

# ---------------- Vocabulary ---------------- #

def my_words(request):

    if not request.user.is_authenticated:
        return redirect("login")

    words = Vocabulary.objects.all().order_by("word")
    
    favorite_ids = UserFavorite.objects.filter(
        user=request.user
    ).values_list(
        "vocabulary_id",
        flat=True
    )

    return render(
        request,
        "vocabulary/my_words.html",
        {
            "words": words,
            "favorite_ids": favorite_ids,
        }
    )

# ---------------- Edit Vocabulary ---------------- #

def edit_word(request, id):

    if not request.user.is_authenticated:
        return redirect("login")

    word = Vocabulary.objects.get(
        id=id,
        user=request.user
    )

    form = VocabularyForm(instance=word)

    if request.method == "POST":

        form = VocabularyForm(
            request.POST,
            instance=word
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Word Updated Successfully!"
            )

            return redirect("my_words")

    return render(
        request,
        "vocabulary/edit_word.html",
        {
            "form": form
        }
    )

# ---------------- Delete Vocabulary ---------------- #

def delete_word(request, id):

    if not request.user.is_authenticated:
        return redirect("login")

    word = Vocabulary.objects.get(
        id=id,
        user=request.user
    )

    word.delete()

    messages.success(
        request,
        "Word Deleted Successfully!"
    )

    return redirect("my_words")

# ---------------- Favorite Word ---------------- #

from django.http import JsonResponse


def toggle_favorite(request, id):

    if not request.user.is_authenticated:
        return JsonResponse(
            {
                "success": False
            },
            status=403
        )

    word = Vocabulary.objects.get(id=id)

    favorite = UserFavorite.objects.filter(
        user=request.user,
        vocabulary=word
    )

    if favorite.exists():

        favorite.delete()

        return JsonResponse(
            {
                "favorite": False
            }
        )

    else:

        UserFavorite.objects.create(
            user=request.user,
            vocabulary=word
        )

        return JsonResponse(
            {
                "favorite": True
            }
        )

# ---------------- Favorites ---------------- #

def favorites(request):

    if not request.user.is_authenticated:
        return redirect("login")

    vocabulary_favorites = UserFavorite.objects.filter(
        user=request.user
    ).select_related("vocabulary")

    study_favorites = StudyFavorite.objects.filter(
        user=request.user
    ).select_related("study_word")

    return render(
        request,
        "vocabulary/favorites.html",
        {
            "vocabulary_favorites": vocabulary_favorites,
            "study_favorites": study_favorites,
        }
    )

# ---------------- Study ---------------- #

def study(request):

    if not request.user.is_authenticated:
        return redirect("login")

    words = StudyWord.objects.all().order_by("word")

    favorite_ids = list(
        StudyFavorite.objects.filter(
            user=request.user
        ).values_list("study_word_id", flat=True)
    )

    return render(
        request,
        "vocabulary/study.html",
        {
            "words": words,
            "favorite_ids": favorite_ids,
        }
    )

# ---------------- Profile ---------------- #

def profile(request):

    if not request.user.is_authenticated:
        return redirect("login")

    total_words = Vocabulary.objects.count()

    vocabulary_favorites = UserFavorite.objects.filter(
        user=request.user
    ).count()

    study_favorites = StudyFavorite.objects.filter(
        user=request.user
    ).count()

    favorite_words = vocabulary_favorites + study_favorites

    studied_words = StudyProgress.objects.filter(
        user=request.user
    ).count()

    progress = 0

    if total_words > 0:
        progress = int((studied_words / total_words) * 100)

    return render(
        request,
        "profile/profile.html",
        {
            "total_words": total_words,
            "favorite_words": favorite_words,
            "studied_words": studied_words,
            "progress": progress,
        }
    )

from django.http import JsonResponse

def mark_studied(request, id):

    if not request.user.is_authenticated:
        return JsonResponse({"success": False}, status=403)

    word = Vocabulary.objects.get(id=id)

    progress, created = StudyProgress.objects.get_or_create(
        user=request.user,
        vocabulary=word
    )

    # Increase review count only if this isn't the first time
    if not created:
        progress.reviewed += 1
        progress.save()

    return JsonResponse({
        "success": True,
        "created": created
    })

from django.http import JsonResponse

def toggle_study_favorite(request, id):

    if not request.user.is_authenticated:
        return redirect("login")

    word = StudyWord.objects.get(id=id)

    favorite = StudyFavorite.objects.filter(
        user=request.user,
        study_word=word
    )

    if favorite.exists():
        favorite.delete()
        status = False
    else:
        StudyFavorite.objects.create(
            user=request.user,
            study_word=word
        )
        status = True

    return JsonResponse({
        "success": True,
        "favorite": status
    })