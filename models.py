"""
Core — Modelos

Contiene el modelo Review para las reseñas de satisfacción de usuarios.
"""

from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Review(models.Model):
    """Reseña de satisfacción dejada por un usuario."""

    STARS_CHOICES = [(i, str(i)) for i in range(1, 6)]

    name = models.CharField('Nombre', max_length=100)
    email = models.EmailField('Correo', blank=True)
    stars = models.PositiveSmallIntegerField(
        'Estrellas',
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        choices=STARS_CHOICES,
        default=5,
    )
    message = models.TextField('Mensaje', max_length=500)
    service = models.CharField('Servicio usado', max_length=100, blank=True)
    is_approved = models.BooleanField('Aprobado', default=False)
    created_at = models.DateTimeField('Fecha', auto_now_add=True)

    class Meta:
        verbose_name = 'Reseña'
        verbose_name_plural = 'Reseñas'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} — {self.stars}★"

    @property
    def stars_range(self):
        """Retorna un rango para iterar las estrellas en templates."""
        return range(self.stars)

    @property
    def empty_stars_range(self):
        """Retorna el rango de estrellas vacías."""
        return range(5 - self.stars)
