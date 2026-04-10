from django.db import models

class NoiseReport(models.Model):
    location = models.CharField(max_length=200)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    noise_level = models.IntegerField()
    category = models.CharField(
    max_length=100,
    choices=[
        ('traffic', 'Traffic'),
        ('construction', 'Construction'),
        ('industry', 'Industry'),
        ('other', 'Other')
    ],
    default='other'   # ✅ ADD THIS
)
    description = models.TextField()
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.location} - {self.noise_level} dB"