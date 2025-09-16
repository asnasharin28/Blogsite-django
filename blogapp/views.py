from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Post
from .forms import PostForm, EditForm
from django.urls import reverse_lazy

class HomeView(ListView):
    model = Post
    template_name = 'blogapp/home.html'
    ordering = ['-post_date']
    #ordering = ['-id']
    context_object_name = 'posts'


class ArticleDetailView(DetailView):
    model = Post
    template_name = 'blogapp/article_detail.html'

class AddPostView(CreateView):
    model = Post
    form_class = PostForm
    template_name = 'blogapp/add_post.html'
    #fields = '__all__'

class UpdatePostView(UpdateView):
    model = Post
    form_class = EditForm
    template_name = 'blogapp/update_post.html'
    #fields = ['title', 'title_tag', 'body']

class DeletePostView(DeleteView):
    model = Post
    template_name = 'blogapp/delete_post.html'
    success_url = reverse_lazy('home')