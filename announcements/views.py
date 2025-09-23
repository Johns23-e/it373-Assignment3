from django.shortcuts import render, get_object_or_404
from django.http import HttpRequest, HttpResponse
from .models import Announcement


def home(request: HttpRequest) -> HttpResponse:
    return render(request, 'home.html')


def announcement_list(request: HttpRequest) -> HttpResponse:
    announcements = Announcement.objects.order_by('-created_at')
    return render(request, 'announcements/list.html', { 'announcements': announcements })


def announcement_detail(request: HttpRequest, pk: int) -> HttpResponse:
    announcement = get_object_or_404(Announcement, pk=pk)
    return render(request, 'announcements/detail.html', { 'announcement': announcement })

# Create your views here.
