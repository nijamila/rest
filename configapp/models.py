from django.db import models

# class Actor(models.Model):
#     name = models.CharField(max_length=150)
#     birthdate = models.DateField()
#
#     def __str__(self):
#         return self.name
#
# class Movie(models.Model):
#     name = models.CharField(max_length=150)
#     year = models.IntegerField()
#     photo = models.ImageField(upload_to='photos/%Y/%m/%d', blank=True, null=True)
#     genre = models.CharField(max_length=50)
#     actor = models.ManyToManyField(Actor)

class Category(models.Model):
    category_name = models.CharField(max_length=150)
    description = models.CharField(max_length=550)
    picture = models.ImageField(upload_to='photos/%Y/%m/%d', blank=True, null=True)

    def __str__(self):
        return self.category_name

class Suppliers(models.Model):
    company_name = models.CharField(max_length=150)
    contact_name = models.CharField(max_length=150)
    contact_title = models.CharField(max_length=150)
    address = models.CharField(max_length=150)
    country = models.CharField(max_length=150)
    phone = models.CharField(max_length=150)
    fax = models.CharField(max_length=150)

    def __str__(self):
        return self.company_name

class Products(models.Model):
    product_name = models.CharField(max_length=150)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="category")
    supplier = models.ForeignKey(Suppliers, on_delete=models.CASCADE, related_name="supplier")
    quantity_per_unit = models.CharField(max_length=100)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    reorder_level =  models.IntegerField()
    discontinued = models.BooleanField(default=False)

    def __str__(self):
        return self.product_name




