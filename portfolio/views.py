from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from .forms import WorkForm, ProjectForm
from .models import Work, Project


def home(request):
    context = {
        'latest_works': Work.objects.all()[:3],
        'latest_projects': Project.objects.all()[:3],
    }
    return render(request, 'portfolio/home.html', context)


def portfolio(request):
    context = {
        'works': Work.objects.all(),
        'projects': Project.objects.all(),
        'work_form': WorkForm(),
        'project_form': ProjectForm(),
    }
    return render(request, 'portfolio/portfolio.html', context)


def add_work(request):
    if request.method == 'POST':
        form = WorkForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Работа добавлена!')
        else:
            messages.error(request, 'Не удалось добавить работу. Проверьте поля.')
    return redirect('portfolio')


def delete_work(request, pk: int):
    if request.method == 'POST':
        work = get_object_or_404(Work, pk=pk)
        work.delete()
        messages.success(request, 'Работа удалена.')
    return redirect('portfolio')


def add_project(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Проект добавлен!')
        else:
            messages.error(request, 'Не удалось добавить проект. Проверьте поля.')
    return redirect('portfolio')


def delete_project(request, pk: int):
    if request.method == 'POST':
        project = get_object_or_404(Project, pk=pk)
        project.delete()
        messages.success(request, 'Проект удален.')
    return redirect('portfolio')
