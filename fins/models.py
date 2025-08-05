from django.db import models

class FinancialOrganization(models.Model):
    FIN_TYPE_CHOICES = [
        ('bank', 'Банк'),
        ('insurance', 'Страховая компания'),
        ('mfo', 'Микрофинансовая организация'),
    ]

    title = models.CharField(max_length=255)
    bin = models.CharField(max_length=12, unique=True)
    org_type = models.CharField(max_length=20, choices=FIN_TYPE_CHOICES)
    email = models.EmailField(null=True, blank=True)
    address = models.CharField(max_length=255, blank=True)
    phone_number = models.CharField(max_length=255, blank=True, null=True)
    website = models.URLField(blank=True)
    logo = models.ImageField(upload_to='logos/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title


# class IssuedLicense(models.Model):
#     organization = models.ForeignKey(FinancialOrganization, related_name='licenses', on_delete=models.CASCADE)
#     license_number = models.CharField(max_length=50)
#     license_type = models.CharField(max_length=100)
#     operation_type = models.CharField(max_length=100)  # например, "обязательное страхование"
#     issued_date = models.DateField()
#     valid_until = models.DateField(null=True, blank=True)
#     is_active = models.BooleanField(default=True)


# class Sanction(models.Model):
#     organization = models.ForeignKey(FinancialOrganization, related_name='sanctions', on_delete=models.CASCADE)
#     description = models.TextField()
#     date = models.DateField()
#     law_reference = models.CharField(max_length=255, blank=True)  # Ссылка на КоАП, НПА и т.п.


# class Rating(models.Model):
#     AGENCY_CHOICES = [
#         ('moody', "Moody's"),
#         ('sp', "S&P"),
#         ('fitch', "Fitch"),
#     ]

#     organization = models.ForeignKey(FinancialOrganization, related_name='ratings', on_delete=models.CASCADE)
#     agency = models.CharField(max_length=20, choices=AGENCY_CHOICES)
#     rating = models.CharField(max_length=50)
#     rating_date = models.DateField()


# class Inspection(models.Model):
#     organization = models.ForeignKey(FinancialOrganization, related_name='inspections', on_delete=models.CASCADE)
#     authority = models.CharField(max_length=100)  # Кто проводил
#     result = models.TextField()
#     date = models.DateField()


class Director(models.Model):
    organization = models.ForeignKey(FinancialOrganization, related_name='directors', on_delete=models.CASCADE)
    full_name = models.CharField(max_length=255)
    position = models.CharField(max_length=100)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
