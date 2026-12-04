from datetime import date
from django import forms
from .models import Hudebnik, Pisen


class HudebnikForm(forms.ModelForm):
    class Meta:
        model = Hudebnik
        fields = ['jmeno', 'zanr', 'rok_zalozeni', 'popis']


class PisenForm(forms.ModelForm):
    class Meta:
        model = Pisen
        fields = ['nazev', 'delka', 'rok_vydani']

    def clean_delka(self):
        delka = self.cleaned_data.get('delka')
        if delka is not None and delka <= 0:
            raise forms.ValidationError("Délka písně musí být kladné číslo (větší než 0).")
        return delka

    def clean_rok_vydani(self):
        rok = self.cleaned_data.get('rok_vydani')
        aktualni_rok = date.today().year
        if rok is not None and rok > aktualni_rok:
            raise forms.ValidationError(f"Rok vydání nesmí být v budoucnosti (max. {aktualni_rok}).")
        return rok
