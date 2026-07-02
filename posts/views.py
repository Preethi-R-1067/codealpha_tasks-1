from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST

from .models import Post, Comment, Like
from .forms import PostForm, CommentForm
from users.models import Follow


@login_required
def home_view(request):
    following_ids = Follow.objects.filter(
        follower=request.user
    ).values_list('following_id', flat=True)
    following_ids = list(following_ids) + [request.user.id]

    posts = Post.objects.filter(author_id__in=following_ids).select_related(
        'author', 'author__profile'
    ).prefetch_related('likes', 'comments')

    liked_post_ids = set(
        Like.objects.filter(user=request.user).values_list('post_id', flat=True)
    )

    comment_forms = {post.id: CommentForm() for post in posts}

    return render(request, 'home.html', {
        'posts': posts,
        'liked_post_ids': liked_post_ids,
        'comment_forms': comment_forms,
        'post_form': PostForm(),
    })


@login_required
def create_post_view(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, 'Post created successfully!')
            return redirect('home')
        messages.error(request, 'Please fix the errors below.')
    else:
        form = PostForm()

    return render(request, 'create_post.html', {'form': form})


@login_required
def edit_post_view(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if post.author != request.user:
        messages.error(request, 'You can only edit your own posts.')
        return redirect('home')

    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, 'Post updated successfully!')
            return redirect('home')
    else:
        form = PostForm(instance=post)

    return render(request, 'edit_post.html', {'form': form, 'post': post})


@login_required
@require_POST
def delete_post_view(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if post.author != request.user:
        messages.error(request, 'You can only delete your own posts.')
        return redirect('home')

    post.delete()
    messages.success(request, 'Post deleted successfully!')
    return redirect('home')


@login_required
@require_POST
def like_post_view(request, pk):
    post = get_object_or_404(Post, pk=pk)
    like, created = Like.objects.get_or_create(post=post, user=request.user)

    if not created:
        like.delete()
        liked = False
    else:
        liked = True

    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'liked': liked,
            'likes_count': post.likes.count(),
        })

    return redirect('home')


@login_required
@require_POST
def add_comment_view(request, pk):
    post = get_object_or_404(Post, pk=pk)
    form = CommentForm(request.POST)

    if form.is_valid():
        comment = form.save(commit=False)
        comment.post = post
        comment.author = request.user
        comment.save()
        messages.success(request, 'Comment added!')
    else:
        messages.error(request, 'Comment cannot be empty.')

    return redirect('home')


@login_required
@require_POST
def delete_comment_view(request, pk):
    comment = get_object_or_404(Comment, pk=pk)

    if comment.author != request.user:
        messages.error(request, 'You can only delete your own comments.')
        return redirect('home')

    comment.delete()
    messages.success(request, 'Comment deleted.')
    return redirect('home')
