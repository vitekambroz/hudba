from django.db import models


class Hudebnik(models.Model):
    jmeno = models.CharField(max_length=100, verbose_name="Jméno / Název kapely")
    zanr = models.CharField(max_length=50, verbose_name="Hlavní žánr")
    rok_zalozeni = models.IntegerField(verbose_name="Rok založení")
    popis = models.TextField(blank=True, verbose_name="Popis")

    class Meta:
        ordering = ['jmeno']
        verbose_name = "Hudebník"
        verbose_name_plural = "Hudebníci"

    def __str__(self):
        return self.jmeno


class Pisen(models.Model):
    nazev = models.CharField(max_length=150, verbose_name="Název písně")
    delka = models.PositiveIntegerField(verbose_name="Délka (v sekundách)")
    rok_vydani = models.IntegerField(verbose_name="Rok vydání")
    hudebnik = models.ForeignKey(
        Hudebnik,
        on_delete=models.CASCADE,
        related_name="pisne",
        verbose_name="Hudebník"
    )

    class Meta:
        ordering = ['nazev']
        verbose_name = "Píseň"
        verbose_name_plural = "Písně"

    def __str__(self):
        return self.nazev

    def delka_format(self):
        minuty = self.delka // 60
        sekundy = self.delka % 60
        return f"{minuty}:{sekundy:02d}"
