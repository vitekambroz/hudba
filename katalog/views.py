from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Count, Sum
from django.contrib import messages
from .models import Hudebnik, Pisen
from .forms import HudebnikForm, PisenForm


# --- CRUD HUDEBNÍKŮ ---

def hudebnik_seznam(request):
    hudebnici = Hudebnik.objects.annotate(pocet_pisni=Count('pisne'))

    q = request.GET.get('q', '').strip()
    zanr = request.GET.get('zanr', '').strip()

    if q:
        hudebnici = hudebnici.filter(jmeno__icontains=q)
    if zanr:
        hudebnici = hudebnici.filter(zanr=zanr)

    zanry = Hudebnik.objects.values_list('zanr', flat=True).distinct().order_by('zanr')

    return render(request, 'katalog/hudebnik_seznam.html', {
        'hudebnici': hudebnici,
        'zanry': zanry,
        'q': q,
        'vybrany_zanr': zanr,
    })


def hudebnik_detail(request, id):
    hudebnik = get_object_or_404(Hudebnik, pk=id)

    vysledek = hudebnik.pisne.aggregate(celkem=Sum('delka'))
    celkova_delka_sec = vysledek['celkem'] or 0
    celkova_delka_fmt = f"{celkova_delka_sec // 60}:{celkova_delka_sec % 60:02d}"

    return render(request, 'katalog/hudebnik_detail.html', {
        'hudebnik': hudebnik,
        'celkova_delka': celkova_delka_fmt,
    })


def hudebnik_novy(request):
    if request.method == 'POST':
        form = HudebnikForm(request.POST)
        if form.is_valid():
            hudebnik = form.save()
            messages.success(request, f"Hudebník „{hudebnik.jmeno}“ byl úspěšně přidán.")
            return redirect('hudebnik_detail', id=hudebnik.pk)
    else:
        form = HudebnikForm()
    return render(request, 'katalog/hudebnik_form.html', {
        'form': form,
        'nadpis': 'Přidat hudebníka'
    })


def hudebnik_upravit(request, id):
    hudebnik = get_object_or_404(Hudebnik, pk=id)
    if request.method == 'POST':
        form = HudebnikForm(request.POST, instance=hudebnik)
        if form.is_valid():
            form.save()
            messages.success(request, f"Údaje hudebníka „{hudebnik.jmeno}“ byly uloženy.")
            return redirect('hudebnik_detail', id=hudebnik.pk)
    else:
        form = HudebnikForm(instance=hudebnik)
    return render(request, 'katalog/hudebnik_form.html', {
        'form': form,
        'hudebnik': hudebnik,
        'nadpis': f'Upravit hudebníka – {hudebnik.jmeno}'
    })


def hudebnik_smazat(request, id):
    hudebnik = get_object_or_404(Hudebnik, pk=id)
    if request.method == 'POST':
        jmeno = hudebnik.jmeno
        hudebnik.delete()
        messages.success(request, f"Hudebník „{jmeno}“ a jeho písně byli smazáni.")
        return redirect('hudebnik_seznam')
    return render(request, 'katalog/hudebnik_smazat.html', {'hudebnik': hudebnik})


# --- CRUD PÍSNÍ U HUDEBNÍKA ---

def pisen_nova(request, id):
    hudebnik = get_object_or_404(Hudebnik, pk=id)
    if request.method == 'POST':
        form = PisenForm(request.POST)
        if form.is_valid():
            pisen = form.save(commit=False)
            pisen.hudebnik = hudebnik
            pisen.save()
            messages.success(request, f"Píseň „{pisen.nazev}“ byla přidána.")
            return redirect('hudebnik_detail', id=hudebnik.pk)
    else:
        form = PisenForm()
    return render(request, 'katalog/pisen_form.html', {
        'form': form,
        'hudebnik': hudebnik,
        'nadpis': f'Nová píseň – {hudebnik.jmeno}'
    })


def pisen_upravit(request, hudebnik_id, id):
    hudebnik = get_object_or_404(Hudebnik, pk=hudebnik_id)
    pisen = get_object_or_404(Pisen, pk=id, hudebnik_id=hudebnik_id)
    if request.method == 'POST':
        form = PisenForm(request.POST, instance=pisen)
        if form.is_valid():
            form.save()
            messages.success(request, f"Píseň „{pisen.nazev}“ byla upravena.")
            return redirect('hudebnik_detail', id=hudebnik.pk)
    else:
        form = PisenForm(instance=pisen)
    return render(request, 'katalog/pisen_form.html', {
        'form': form,
        'hudebnik': hudebnik,
        'pisen': pisen,
        'nadpis': f'Upravit píseň – {pisen.nazev}'
    })


def pisen_smazat(request, hudebnik_id, id):
    hudebnik = get_object_or_404(Hudebnik, pk=hudebnik_id)
    pisen = get_object_or_404(Pisen, pk=id, hudebnik_id=hudebnik_id)
    if request.method == 'POST':
        nazev = pisen.nazev
        pisen.delete()
        messages.success(request, f"Píseň „{nazev}“ byla smazána.")
        return redirect('hudebnik_detail', id=hudebnik.pk)
    return render(request, 'katalog/pisen_smazat.html', {
        'hudebnik': hudebnik,
        'pisen': pisen
    })
