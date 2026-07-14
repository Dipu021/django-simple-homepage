from django.db import models

# Create your models here.

class Author(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()

    def __str__(self):
        return self.name

class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    price = models.IntegerField()

    def __str__(self):
        return self.title
    

class Customer(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)

    def __str__(self):
        return self.name
    
class Buy(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)


    def __str__(self):
        return f"{self.customer.name} Buys {self.book.title}"
    
class Address(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    address = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.customer.name} Address"
    
class LivesIn(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    Address = models.ForeignKey(Address, on_delete=models.CASCADE,null=True, blank=True)

    def __str__(self):
        return f"{self.customer.name} Lives In {self.Address.address}"