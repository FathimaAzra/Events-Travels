from django.db import models

# Create your models here.


class Services (models.Model):
    service_name=models.CharField(max_length=100)
    category=models.CharField(max_length=100)
    destination=models.CharField(max_length=100)
    price=models.CharField(max_length=100)
    image=models.CharField(max_length=600)
    contact=models.CharField(max_length=100)
    duration=models.CharField(max_length=100)
    availability=models.CharField(max_length=100,default='')

class Vehicle (models.Model):
     car_name=models.CharField(max_length=100)
     availability=models.CharField(max_length=100)
     vehicle_image=models.CharField(max_length=1000)



class Taxi (models.Model):
    taxi_name=models.CharField(max_length=100)
    availability= models.CharField(max_length=100)
    image=models.CharField(max_length=1000)
    contact=models.CharField(max_length=100)


class Review (models.Model):
    date=models.DateField()
    user_details=models.CharField(max_length=100)
    rating = models.IntegerField()
    review = models.TextField()

class Gallery (models.Model):
    title=models.CharField(max_length=100,default='')
    image_1=models.CharField(max_length=600)
    email=models.CharField(max_length=100)
    status=models.CharField(max_length=100)
    # image_2=models.CharField(max_length=600)
    # image_3=models.CharField(max_length=600)

class Enquiries (models.Model):
    user_name=models.CharField(max_length=100)
    contact=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    VEHICLE=models.ForeignKey(Vehicle,on_delete=models.CASCADE)
    date=models.DateField()

# class Booking (models.Model):
#     email=models.CharField(max_length=100)
#     phone_number=models.CharField(max_length=10)
#     current_date=models.DateField()
#     date=models.DateField()
#     TAXI=models.ForeignKey(Taxi,on_delete=models.CASCADE)
#     address=models.CharField(max_length=100)
#     place=models.CharField(max_length=100)
#     city=models.CharField(max_length=100)
#     district=models.CharField(max_length=100)
#     state=models.CharField(max_length=100)
#     pincode=models.CharField(max_length=10)
#     destination=models.CharField(max_length=100)
#     person_name=models.CharField(max_length=100)




class Booking(models.Model):
    email = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=10)
    current_date = models.DateField()
    date = models.DateField()
    TAXI = models.ForeignKey(Taxi, on_delete=models.CASCADE)
    address = models.CharField(max_length=100)
    place = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)
    destination = models.CharField(max_length=100)
    person_name = models.CharField(max_length=100)


    # payable_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)




class Payment_table(models.Model):
    payment_date=models.DateField()
    amount=models.CharField(max_length=100)
    BOOKING=models.ForeignKey(Booking,on_delete=models.CASCADE)
    status=models.CharField(max_length=100)


class Events(models.Model):
    event_name = models.CharField(max_length=100)
    description = models.CharField(max_length=200)
    image=models.CharField(max_length=600)
    more_description = models.CharField(max_length=1000)


class book_event(models.Model):
    name = models.CharField(max_length=100)
    where = models.CharField(max_length=100)
    address=models.CharField(max_length=100)
    contact = models.CharField(max_length=100)
    when=models.DateField()
    EVENTS=models.ForeignKey(Events,on_delete=models.CASCADE)

class Tourpackages(models.Model):
    package_name = models.CharField(max_length=100)
    description = models.CharField(max_length=600)
    image=models.CharField(max_length=600)
    duration=models.CharField(max_length=100)
    covering_destination=models.CharField(max_length=200)
    # more_description=models.CharField(max_length=1000)


class book_packages(models.Model):
    name = models.CharField(max_length=100)
    place = models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    contact = models.CharField(max_length=100)
    date=models.DateField()
    TOURPACKAGES=models.ForeignKey(Tourpackages,on_delete=models.CASCADE)
    
class add_aboutus_and_slide(models.Model):
    photo_1 = models.CharField(max_length=600)
    photo_2 = models.CharField(max_length=600)
    photo_3 = models.CharField(max_length=600)
    about_us = models.CharField(max_length=10000)
    description1 = models.CharField(max_length=600)
    description2 = models.CharField(max_length=600)
    description3 = models.CharField(max_length=600)
    heading1= models.CharField(max_length=100)
    heading2= models.CharField(max_length=100)
    heading3= models.CharField(max_length=100)
    mission= models.CharField(max_length=600)
    vission= models.CharField(max_length=600)




