from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Q
from django.http import JsonResponse
from django.views.decorators.http import require_POST

from .forms import RegistrationForm, LoginForm, ProfileEditForm, SearchForm
from .models import Profile, Follow
from posts.models import Post


def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Welcome! Your account has been created.')
            return redirect('home')
    else:
        form = RegistrationForm()

    return render(request, 'register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            next_url = request.GET.get('next', 'home')
            return redirect(next_url)
        messages.error(request, 'Invalid username or password.')
    else:
        form = LoginForm()

    return render(request, 'login.html', {'form': form})


@login_required
def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('login')


@login_required
def profile_view(request, username):
    profile_user = get_object_or_404(User, username=username)
    profile = profile_user.profile
    user_posts = Post.objects.filter(author=profile_user)
    is_following = False

    if request.user != profile_user:
        is_following = Follow.objects.filter(
            follower=request.user, following=profile_user
        ).exists()

    context = {
        'profile_user': profile_user,
        'profile': profile,
        'user_posts': user_posts,
        'is_following': is_following,
        'is_own_profile': request.user == profile_user,
    }
    return render(request, 'profile.html', context)


@login_required
def edit_profile_view(request):
    profile = request.user.profile

    if request.method == 'POST':
        form = ProfileEditForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('profile', username=request.user.username)
    else:
        form = ProfileEditForm(instance=profile)

    return render(request, 'edit_profile.html', {'form': form})


@login_required
@require_POST
def follow_user(request, username):
    user_to_follow = get_object_or_404(User, username=username)

    if user_to_follow == request.user:
        messages.error(request, 'You cannot follow yourself.')
        return redirect('profile', username=username)

    follow, created = Follow.objects.get_or_create(
        follower=request.user,
        following=user_to_follow
    )

    if created:
        messages.success(request, f'You are now following {username}.')
    else:
        messages.info(request, f'You are already following {username}.')

    return redirect('profile', username=username)


@login_required
@require_POST
def unfollow_user(request, username):
    user_to_unfollow = get_object_or_404(User, username=username)
    Follow.objects.filter(
        follower=request.user,
        following=user_to_unfollow
    ).delete()
    messages.success(request, f'You unfollowed {username}.')
    return redirect('profile', username=username)


@login_required
def followers_list(request, username):
    profile_user = get_object_or_404(User, username=username)
    followers = User.objects.filter(following__following=profile_user)
    return render(request, 'followers_list.html', {
        'profile_user': profile_user,
        'users_list': followers,
        'list_type': 'followers',
    })


@login_required
def following_list(request, username):
    profile_user = get_object_or_404(User, username=username)
    following = User.objects.filter(followers__follower=profile_user)
    return render(request, 'followers_list.html', {
        'profile_user': profile_user,
        'users_list': following,
        'list_type': 'following',
    })


@login_required
def search_view(request):
    form = SearchForm(request.GET or None)
    users_results = []
    posts_results = []

    if form.is_valid():
        query = form.cleaned_data.get('query', '').strip()
        if query:
            users_results = User.objects.filter(
                Q(username__icontains=query) | Q(email__icontains=query)
            ).exclude(id=request.user.id)[:20]
            posts_results = Post.objects.filter(
                Q(content__icontains=query) | Q(author__username__icontains=query)
            )[:20]

    return render(request, 'search.html', {
        'form': form,
        'users_results': users_results,
        'posts_results': posts_results,
        'query': request.GET.get('query', ''),
    })
