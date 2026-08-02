from django.urls import path
from . import views

urlpatterns = [

    path("", views.home, name="home"),

    path("register/", views.register, name="register"),

    path("login/", views.login_view, name="login"),

    path("logout/", views.logout_view, name="logout"),

    path("dashboard/", views.dashboard, name="dashboard"),

    path("add-word/", views.add_word, name="add_word"),

    path("my-words/", views.my_words, name="my_words"),

    path("edit-word/<int:id>/", views.edit_word, name="edit_word"),

    path("delete-word/<int:id>/", views.delete_word, name="delete_word"),

    path("favorite/<int:id>/", views.toggle_favorite, name="toggle_favorite"),

    path("favorites/",views.favorites,name="favorites"),

    path("study/", views.study, name="study"),

    path("study-progress/<int:id>/",views.mark_studied,name="mark_studied",),

    path("profile/",views.profile,name="profile"),

    path(
    "study-favorite/<int:id>/",
    views.toggle_study_favorite,
    name="toggle_study_favorite"
),
]