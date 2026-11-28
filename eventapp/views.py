import random
import smtplib
from datetime import datetime

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.hashers import check_password
from django.contrib.auth.models import User
from django.core.exceptions import ObjectDoesNotExist
from django.core.files.storage import FileSystemStorage
from django.http import HttpResponse
from email.mime.text import MIMEText  # Corrected: MIMEText (uppercase 'MIME')

from django.shortcuts import render, redirect


# Create your views here.
from eventapp.models import Services, Vehicle, Taxi, Gallery, Review, Enquiries, Booking, Payment_table, Events, \
    book_event, Tourpackages, book_packages, add_aboutus_and_slide


# def user_dashboard(request):
#     data = Gallery.objects.filter(status="approved")
#     data_1 = Review.objects.all()
#     data_2 = Services.objects.all()
#     data_3 = Vehicle.objects.all()
#     if len(data_3)>3:
#         data_3=data_3[: 3]
#     data_4 = Taxi.objects.all()
#     if len(data_4)>3:
#         data_4=data_4[: 3]
#     data_5 = Events.objects.all()
#     if len(data_5)>3:
#         data_5=data_5[: 3]
#     data_6 = Tourpackages.objects.all()
#     if len(data_6)>3:
#         data_6=data_6[: 3]
#
#     data_7 = book_packages.objects.all()
#     data_8 = add_aboutus_and_slide.objects.all()
#
#
#
#
#     return render(request, 'User/user_dashboard.html',{"data":data,"data_1":data_1,"data_2":data_2,"data_3":data_3,"data_4":data_4,"data_5":data_5,"data_6":data_6,"data_7":data_7,"data_8":data_8})
#



def user_dashboard(request):
    # Approved gallery items
    data = Gallery.objects.filter(status="approved")

    # Reviews and services (all)
    data_1 = Review.objects.all()
    data_2 = Services.objects.all()

    # Only last 3 items from each model
    data_3 = Vehicle.objects.all().order_by('-id')[:3]
    data_4 = Taxi.objects.all().order_by('-id')[:3]
    data_5 = Events.objects.all().order_by('-id')[:3]
    data_6 = Tourpackages.objects.all().order_by('-id')[:3]

    # All bookings (or limit if you prefer)
    data_7 = book_packages.objects.all()

    # Only last 3 About/Slide entries
    data_8 = add_aboutus_and_slide.objects.all().order_by('-id')[:3]
    data_9 = add_aboutus_and_slide.objects.all().order_by('-id')[0]

    return render(
        request,
        'User/user_dashboard.html',
        {
            "data": data,
            "data_1": data_1,
            "data_2": data_2,
            "data_3": data_3,
            "data_4": data_4,
            "data_5": data_5,
            "data_6": data_6,
            "data_7": data_7,
            "data_8": data_8,
            "data_9": data_9,
        }
    )





def more_taxi_details(request,id):
    data = Taxi.objects.filter(id=id)
    return render(request,'User/user_dashboard.html',{"data_4":data})



def logout_get(request):
    logout(request)
    messages.success(request,"logout successfully")
    return redirect('/eventapp/user_dashboard/')



# --------------------------------------------------------------------------------------
def adminlogin_get(request):
    return render (request,'admin/adminlogin.html')

def login_post(request):
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']
        user=authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            if user.is_superuser:
                messages.success(request,'Login successful')
                return redirect('/eventapp/admin_dashboard/')
            else:
                messages.warning(request,'Login unsuccessful')
                return redirect('/admin/adminlogin_get')
        else:
            return redirect('/admin/adminlogin_get')
    else:
        return render(request,'admin/adminlogin.html')

def admin_dashboard(request):
    data_8 = add_aboutus_and_slide.objects.all().order_by('-id')[:3]
    return render(request,'admin/admin_dashboard.html',{"data_8": data_8})


def addgalary_get(request):
    return render(request,'admin/addgalary.html')

def addgalary_post(request):
    title=request.POST['title']
    image_1=request.FILES['image_1']


    fs = FileSystemStorage()
    date = datetime.now().strftime('%Y%m%d%H%M%S') + '-1.jpg'
    fs.save(date, image_1)
    path_1= fs.url(date)

    d=request.user
    obj=Gallery()
    obj.title=title
    obj.image_1=path_1
    obj.status="approved"
    obj.email="admin@gmail.com"

    obj.save()
    messages.success(request, 'addedsuccessfully')
    return redirect('/eventapp/viewgallary_get/')



def addtaxi_get(request):
    return render(request,'admin/addtaxi.html')


def addtaxi_post(request):
    taxi_name=request.POST['taxi_name']
    image=request.FILES['image']
    contact=request.POST['contact']
    availability=request.POST['availability']

    fs = FileSystemStorage()
    date = datetime.now().strftime('%Y%m%d%H%M%S') + '.jpg'
    fs.save(date, image)
    path = fs.url(date)

    obj=Taxi()
    obj.taxi_name=taxi_name
    obj.image=path
    obj.contact=contact
    obj.availability=availability
    obj.save()
    messages.success(request, 'addedsuccessfully')
    return redirect('/eventapp/viewtaxi_get/')


def addvehicle_get(request):
    return render(request,'admin/addvehicle.html')


def addvehicle_post(request):
    type=request.POST['type']
    image_vehicle=request.FILES['image_vehicle']
    availability=request.POST['availability']

    fs = FileSystemStorage()
    date = datetime.now().strftime('%Y%m%d%H%M%S') + '.jpg'
    fs.save(date, image_vehicle)
    path = fs.url(date)

    obj=Vehicle()
    obj.car_name=type
    obj.vehicle_image=path
    obj.availability=availability
    obj.save()
    messages.success(request, 'addedsuccessfully')
    return redirect('/eventapp/viewvehicle_get/')


def viewvehicle_get(request):
    a=Vehicle.objects.all()
    return render(request,'admin/viewvehicle.html',{'data':a})

def delete_vehicles(request,id):
    Vehicle.objects.get(id=id).delete()
    return redirect('/eventapp/viewvehicle_get/')


def viewenquiries_get(request):
    data=Enquiries.objects.all()
    return render(request,'admin/viewenquiries.html',{"data":data})




def viewgallary_get(request):
    # d=request.user
    # c=User.objects.get(id=d).username
    # print(c,"=========================================")
    a=Gallery.objects.filter(email="admin@gmail.com")
    return render(request,'admin/viewgallary.html',{'data':a})


def delete_galary(request,id):
    Gallery.objects.get(id=id).delete()
    return redirect('/eventapp/viewgallary_get/#a')




def viewtaxi_get(request):
    a=Taxi.objects.all()
    return render(request,'admin/viewtaxi.html',{'data':a})

def delete_taxi(request,id):
    Taxi.objects.get(id=id).delete()
    return redirect('/eventapp/viewtaxi_get/')


def viewreview_get(request):
    a=Review.objects.all()
    return render(request,'admin/viewreview.html',{'data':a})

def viewedit_service(request,id):
    a=Services.objects.get(id=id)
    return render(request,'admin/editservice.html',{'data':a})


def edit_services(request):
    id = request.POST['id']
    servicename = request.POST['name']
    category = request.POST['category']
    price = request.POST['price']
    destination = request.POST['destination']
    availability = request.POST['availability']
    contact = request.POST['contact']
    duration = request.POST['duration']

    obj = Services.objects.get(id=id)
    if 'image' in request.FILES:
        image = request.FILES['image']
        fs = FileSystemStorage()
        date = datetime.now().strftime('%Y%m%d%H%M%S') + '.jpg'
        fs.save(date, image)
        path = fs.url(date)
        obj.image = path
        obj.save()


    obj.service_name = servicename
    obj.category = category
    obj.price = price
    obj.destination = destination
    obj.availability = availability
    obj.contact = contact
    obj.duration = duration

    obj.save()
    return redirect('/eventapp/viewservices/')

def viewedit_taxi(request,id):
    a=Taxi.objects.get(id=id)
    return render(request,'admin/edittaxi.html',{'data':a})

def edit_taxi(request):
    id=request.POST['id']
    taxi_name = request.POST['taxi_name']
    contact=request.POST['contact']
    availability = request.POST['availability']

    obj = Taxi.objects.get(id=id)
    if 'image' in request.FILES:
        image = request.FILES['image']
        fs = FileSystemStorage()
        date = datetime.now().strftime('%Y%m%d%H%M%S') + '.jpg'
        fs.save(date, image)
        path = fs.url(date)
        obj.image = path
        obj.save()

    obj.taxi_name = taxi_name
    obj.contact=contact
    obj.availability = availability
    obj.save()
    return redirect('/eventapp/viewtaxi_get/')


def viewedit_vehicle(request,id):
    a=Vehicle.objects.get(id=id)
    return render(request,'admin/editvehicle.html',{'data':a})

def edit_vehicle(request):
    id=request.POST['id']
    type = request.POST['type']
    availability = request.POST['availability']

    obj = Vehicle.objects.get(id=id)

    if 'image_vehicle' in request.FILES:
        vehicle_image = request.FILES['image_vehicle']
        fs = FileSystemStorage()
        date = datetime.now().strftime('%Y%m%d%H%M%S') + '.jpg'
        fs.save(date, vehicle_image)
        path = fs.url(date)
        obj.vehicle_image = path
        obj.save()

    obj.car_name=type
    obj.availability = availability
    obj.save()
    messages.success(request, 'Edited Successfully')
    return redirect('/eventapp/viewvehicle_get/')



def viewedit_galary(request,id):
    a=Gallery.objects.get(id=id)
    return render(request,'admin/editgalary.html',{'data':a})


def edit_galary(request):
    id=request.POST['id']
    title=request.POST['title']
    image_1 = request.FILES['image_1']



    obj=Gallery.objects.get(id=id)

    if 'image_1' in request.FILES:
        fs = FileSystemStorage()
        date = datetime.now().strftime('%Y%m%d%H%M%S') + '-1.jpg'
        fs.save(date, image_1)
        path_1 = fs.url(date)
        obj.image_1 = path_1
        obj.save()



    obj.title=title
    obj.save()
    messages.success(request, 'addedsuccessfully')
    return redirect('/eventapp/viewgallary_get/')

def enguiry_get(request,id):
    data1=Vehicle.objects.filter(id=id)
    return render(request,'User/enguiry.html',{"data1":data1})

def enguiry(request):
    user_name=request.POST['user_name']
    contact=request.POST['phone']
    place=request.POST['place']
    car_name=request.POST['car']

    obj=Enquiries()
    obj.user_name = user_name
    obj.contact = contact
    obj.place = place
    obj.VEHICLE = Vehicle.objects.get(id=car_name)
    obj.date=datetime.now()
    obj.save()
    messages.success(request, 'Enquiry sent sucssesfull ,we will contact you shortly')
    return redirect('/eventapp/user_dashboard/')



def adminviewenquiry(request):
    a=Enquiries.objects.all()
    return render(request, 'admin/viewenquiries.html',{'data':a})



def booking_get(request,id):
    dd=Taxi.objects.get(id=id)
    return render(request,'user/booktaxi.html',{'id':id,'name':dd.taxi_name})


def booking_post(request):
    email=request.POST['email']
    person_name=request.POST['person_name']
    phone_number=request.POST['phone_number']
    date=request.POST['date']
    address = request.POST['address']
    place=request.POST['place']
    city=request.POST['city']
    district=request.POST['district']
    state=request.POST['state']
    pincode=request.POST['pincode']
    destination=request.POST['destination']
    id=request.POST['id']

    obj=Booking()
    obj.email = email
    obj.person_name=person_name
    obj.phone_number=phone_number
    obj.current_date=datetime.now().today()
    obj.date=date
    obj.address=address
    obj.place=place
    obj.city=city
    obj.district=district
    obj.state=state
    obj.pincode=pincode
    obj.destination=destination
    obj.TAXI=Taxi.objects.get(id=id)
    obj.save()
    return redirect('/eventapp/user_dashboard/')





def addreview_get(request):
    return render(request,'User/ratingandreview.html')
def addreview_post(request):
    name=request.POST['userName']
    rating=request.POST['rating']
    review=request.POST['reviewss']
    date=datetime.now().today()
    obj=Review()
    obj.date=date
    obj.user_details=name
    obj.rating=int(rating)
    obj.review=review
    obj.save()
    return redirect('/eventapp/user_dashboard/')

def userview_review(request):
    a = Review.objects.all()
    return render(request, 'User/user_dashboard.html', {'review': a})

def send_payment_get(request,amount,id):
    import razorpay
    razorpay_api_key = "rzp_test_MJOAVy77oMVaYv"
    razorpay_secret_key = "MvUZ03MPzLq3lkvMneYECQsk"

    razorpay_client = razorpay.Client(auth=(razorpay_api_key, razorpay_secret_key))

    # amount = 200
    amoun= float(amount)*100
    amnt=amount

    # Create a Razorpay order (you need to implement this based on your logic)
    order_data = {
        'amount': amoun,
        'currency': 'INR',
        'receipt': 'order_rcptid_11',
        'payment_capture': '1',  # Auto-capture payment
    }

    # Create an order
    order = razorpay_client.order.create(data=order_data)

    context = {
        'razorpay_api_key': razorpay_api_key,
        'amount': order_data['amount'],
        'currency': order_data['currency'],
        'order_id': order['id'],
    }

    obj = Payment_table()
    # obj.booking_history_table = booking_history_table.objects.get(id=id)
    obj.payment_date = datetime.now().today()
    obj.amount = float(amnt)
    obj.status = 'paid'
    obj.save()
    # booking_history_table.objects.filter(id=id).update(payment_status='paid')

    # booking_history_table.objects.filter(id=id).update(payment_status='paid')


    return render(request, 'user/send_payment.html',{ 'razorpay_api_key': razorpay_api_key,
        'amount': order_data['amount'],
        'currency': order_data['currency'],
        'order_id': order['id'],"id":id})



def add_event_get(request):
    return render(request,'admin/addevent.html')
def add_event_post(request):
    event_name=request.POST['event_name']
    description=request.POST['description']
    image=request.FILES['image']
    more_description=request.POST['more_description']



    fs = FileSystemStorage()
    date = datetime.now().strftime('%Y%m%d%H%M%S') + '.jpg'
    fs.save(date, image)
    path = fs.url(date)

    obj = Events()
    obj.event_name=event_name
    obj.description=description
    obj.image=path
    obj.more_description=more_description


    obj.save()
    return redirect('/eventapp/viewevent_get/#a')


def viewevent_get(request):
    a = Events.objects.all()
    return render(request, 'admin/viewevents.html', {'data': a})


def delete_events(request, id):
    Events.objects.get(id=id).delete()
    return redirect('/eventapp/viewevent_get/#a')


def edit_event_get(request,id):
    data=Events.objects.get(id=id)
    return render(request,'admin/edit event.html',{"data":data})

def edit_event_post(request):
    event_name=request.POST['event_name']
    description=request.POST['description']
    more_description = request.POST['more_description']
    id=request.POST['id']

    obj=Events.objects.get(id=id)


    if 'image' in request.FILES:
        fs = FileSystemStorage()
        image = request.FILES['image']
        date = datetime.now().strftime('%Y%m%d%H%M%S') + '.jpg'
        fs.save(date, image)
        path = fs.url(date)
        obj.image = path
        obj.save()


    obj.event_name=event_name
    obj.description=description
    obj.more_description=more_description
    obj.save()
    return redirect('/eventapp/viewevent_get/#a')



def book_event_get(request,id):
    dd=Events.objects.get(id=id)
    return render(request,'user/bookevent.html',{'id':id,'name':dd.event_name})


def book_event_post(request):
    address=request.POST['address']
    name=request.POST['name']
    contact=request.POST['contact']
    when=request.POST['when']
    where=request.POST['where']
    id=request.POST['id']

    obj=book_event()
    obj.name=name
    obj.where = where
    obj.address = address
    obj.contact=contact
    obj.current_date=datetime.now().today()
    obj.when=when
    obj.EVENTS=Events.objects.get(id=id)
    obj.save()
    messages.success(request, "Your Event has been booked successfully! You will receive a confirmation shortly.")
    return redirect('/eventapp/user_dashboard/')


def view_events_bookings(request):
    data=book_event.objects.all()
    return render(request,'admin/vieweventsbooking.html',{'data':data})


def add_travel_get(request):
    return render(request,'admin/addtravels.html')
def add_travel_post(request):
    package_name=request.POST['package_name']
    description=request.POST['description']
    image=request.FILES['image']
    duration=request.POST['duration']
    covering_destination=request.POST['covering_destination']
    # more_description=request.POST['more_description']


    fs = FileSystemStorage()
    date = datetime.now().strftime('%Y%m%d%H%M%S') + '.jpg'
    fs.save(date, image)
    path = fs.url(date)

    obj = Tourpackages()
    obj.package_name=package_name
    obj.description=description
    obj.image=path
    obj.duration=duration
    obj.covering_destination=covering_destination
    # obj.more_description=more_description
    obj.save()
    return redirect('/eventapp/viewpackages/')


def viewpackages(request):
    data=Tourpackages.objects.all()
    return render(request,'admin/viewpackages.html',{'data':data})

def delete_packages(request, id):
    Tourpackages.objects.get(id=id).delete()
    return redirect('/eventapp/viewpackages/')

def edit_packages_get(request,id):
    data=Tourpackages.objects.get(id=id)
    return render(request,'admin/editpackages.html',{"data":data})

def edit_package_post(request):
    package_name=request.POST['package_name']
    description=request.POST['description']
    duration=request.POST['duration']
    covering_destination=request.POST['covering_destinations']
    # more_description=request.POST['more_description']
    id=request.POST['id']

    obj = Tourpackages.objects.get(id=id)

    if "image" in request.FILES:
        image = request.FILES['image']
        fs = FileSystemStorage()
        date = datetime.now().strftime('%Y%m%d%H%M%S') + '.jpg'
        fs.save(date, image)
        path = fs.url(date)
        obj.image=path
        obj.save()



    obj.package_name=package_name
    obj.description=description
    obj.duration=duration
    obj.covering_destination=covering_destination
    # obj.more_description=more_description
    obj.save()
    return redirect('/eventapp/viewpackages/')


def book_package_get(request,id):
    dd=Tourpackages.objects.get(id=id)
    return render(request,'User/bookpackage.html',{'id':id,'name':dd.package_name})


def book_package_post(request):
    email=request.POST['email']
    name=request.POST['name']
    contact=request.POST['contact']
    date=request.POST['date']
    place=request.POST['place']
    id=request.POST['id']

    obj=book_packages()
    obj.name=name
    obj.place = place
    obj.email = email
    obj.contact=contact
    obj.current_date=datetime.now().today()
    obj.date=date
    obj.TOURPACKAGES=Tourpackages.objects.get(id=id)
    obj.save()
    messages.success(request,"Your Package has been booked successfully! You will receive a confirmation shortly.")
    return redirect('/eventapp/user_dashboard/')
    # return HttpResponse('''<script>alert("Your Package has been booked successfully! You will receive a confirmation shortly.");window.location='/eventapp/user_dashboard/'</script>''')

def view_package_bookings(request):
    data=book_packages.objects.all()
    return render(request,'admin/viewpackagebooking.html',{'data_7':data})

def delete_review(request, id):
    Review.objects.get(id=id).delete()
    return redirect('/eventapp/viewreview_get/')

def view_taxi_bookings(request):
    data=Booking.objects.all()
    return render(request,'admin/viewtaxibooking.html',{'data_4':data})

def change_password_get(request):
    return render(request,'admin/changepassword.html')



def change_password_post(request):
    old_password = request.POST['oldPassword']
    new_password = request.POST['newPassword']
    confirm_password = request.POST['confirmPassword']
    user = request.user

    if user.check_password(old_password):
        if new_password == confirm_password:
            user.set_password(new_password)
            user.save()
            logout(request)
            messages.success(request, "Password changed successfully. Please log in again.")
            return redirect('/eventapp/adminlogin_get/')
        else:
            messages.error(request, "Passwords do not match.")
    else:
        messages.error(request, "Incorrect old password.")

    return redirect('/eventapp/change_password_get/')



def forgottpassword(request):
    return render(request,'admin/forgotpassword.html')


def forgottpassword_post(request):
    email = request.POST['email']
    print(request.POST)

    try:
        user = User.objects.get(username=email)
    except ObjectDoesNotExist:
        messages.warning(request, 'Email does not exist')
        return redirect('/eventapp/adminlogin_get/')

    # Generate a temporary password
    password = str(random.randint(10000, 99999))
    user.set_password(password)
    user.save()

    # Send email with new password
    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login("risstest32@gmail.com", "rgqbdjoetacjvlgp")  # Use environment variables in real apps

        subject = "Password Reset - Orphanaid"
        body = f"Your new temporary password is: {password}"
        message = f"Subject: {subject}\n\n{body}"

        server.sendmail("risstest32@gmail.com", email, message)
        server.quit()

        messages.success(request, 'New password sent to your email.')
    except Exception as e:
        messages.error(request, f"Failed to send email: {str(e)}")

    return redirect('/eventapp/adminlogin_get/')






def quick_enquiry_post(request):
    if request.method == 'POST':
        name = request.POST.get('name', '')
        email = request.POST.get('email', '')
        phone = request.POST.get('phone', '')
        message = request.POST.get('message', '')

        if not all([name, email, phone, message]):
            messages.warning(request, 'Please fill all fields.')
            return redirect('/')  # Redirect to home or wherever the form is

        # Prepare email body
        subject = f"New Enquiry from {name}"
        body = f"""
        New enquiry received:

        Name: {name}
        Email: {email}
        Phone: {phone}
        Message: {message}
        """

        # Admin's email to receive the enquiry
        admin_email = "ceo.meridiousevents@gmail.com"
        sender_email = "meridious2001@gmail.com"
        sender_password = "yvogasizpypqxhrp"  # Use environment variables in real apps

        try:
            # Create message
            msg = MIMEText(body)  # Corrected: MIMEText
            msg['Subject'] = subject
            msg['From'] = sender_email
            msg['To'] = admin_email

            # Send email
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login(sender_email, sender_password)
            server.send_message(msg)
            server.quit()

            messages.success(request, 'Thank you! Your enquiry has been sent successfully.')
        except Exception as e:
            messages.error(request, f"Failed to send enquiry: {str(e)}")

    return redirect('/eventapp/user_dashboard/')

def knowmore_get(request):
    data=add_aboutus_and_slide.objects.all()
    return render(request,'User/knowmore.html',{'data_8':data})

def packagedetails_get(request):
    data=Tourpackages.objects.all()
    return render(request,'User/packagedetail.html',{'data_6':data})

def eventdetails_get(request):
    data=Events.objects.all()
    return render(request,'User/eventdetail.html',{'data_5':data})

def cardetails_get(request):
    data = Vehicle.objects.all()
    return render(request,'User/cardetail.html',{'data_3':data})

def text_get(request):
    data = Taxi.objects.all()
    return render(request,'User/taxidetail.html',{'data_4':data})

def add_about_and_slide_get(request):
    return render(request,'admin/addaboutandslide.html')


def add_about_and_slide_post(request):
    image1 = request.FILES['image1']
    heading_1=request.POST['heading_1']
    description_1=request.POST['description_1']
    image2 = request.FILES['image2']
    heading_2=request.POST['heading_2']
    description_2=request.POST['description_2']
    image3 = request.FILES['image3']
    heading_3=request.POST['heading_3']
    description_3=request.POST['description_3']
    aboutus=request.POST['aboutus']
    mission=request.POST['mission']
    vission=request.POST['vission']

    if add_aboutus_and_slide.objects.count() >= 1:
        messages.error(request, "You cannot add more than 1 entries.")
        return redirect('/eventapp/user_dashboard/')

    fs = FileSystemStorage()
    date = datetime.now().strftime('%Y%m%d%H%M%S') + '.jpg'
    fs.save(date, image1)
    path1 = fs.url(date)

    # fs = FileSystemStorage()
    date1 = datetime.now().strftime('%Y%m%d%H%M%S') + '1.jpg'
    fs.save(date1, image2)
    path2 = fs.url(date1)

    # fs = FileSystemStorage()
    date2 = datetime.now().strftime('%Y%m%d%H%M%S') + '2.jpg'
    fs.save(date2, image3)
    path3 = fs.url(date2)

    obj=add_aboutus_and_slide()

    obj.photo_1=path1
    obj.heading1=heading_1
    obj.description1=description_1
    obj.photo_2=path2
    obj.heading2 = heading_2
    obj.description2 = description_2
    obj.photo_3 = path3
    obj.heading3 = heading_3
    obj.description3 = description_3
    obj.about_us = aboutus
    obj.mission = mission
    obj.vission = vission
    obj.save()
    return redirect('/eventapp/user_dashboard/')

def viewaboutusandslide_get(request):
    data=add_aboutus_and_slide.objects.all()
    return render(request,'admin/viewaboutandslide.html',{'data':data})

def edit_add_aboutus_and_slide_get(request,id):
    data=add_aboutus_and_slide.objects.get(id=id)
    return render(request,'admin/editaboutandslide.html',{"data":data})





def edit_about_and_slide_post(request):
    heading_1=request.POST['heading_1']
    description_1=request.POST['description_1']
    heading_2=request.POST['heading_2']
    description_2=request.POST['description_2']
    heading_3=request.POST['heading_3']
    description_3=request.POST['description_3']
    aboutus=request.POST['aboutus']
    mission=request.POST['mission']
    vission=request.POST['vission']
    id=request.POST['id']

    obj=add_aboutus_and_slide.objects.get(id=id)



    if "image1" in request.FILES:
        image1 = request.FILES['image1']
        fs = FileSystemStorage()
        date = datetime.now().strftime('%Y%m%d%H%M%S') + '.jpg'
        fs.save(date, image1)
        path1 = fs.url(date)
        obj.photo_1 = path1
        obj.save()

    # fs = FileSystemStorage()
    if "image2" in request.FILES:
        image2 = request.FILES['image2']
        fs = FileSystemStorage()
        date1 = datetime.now().strftime('%Y%m%d%H%M%S') + '1.jpg'
        fs.save(date1, image2)
        path2 = fs.url(date1)
        obj.photo_2=path2
        obj.save()


    # fs = FileSystemStorage()
    if "image3" in request.FILES:
        image3 = request.FILES['image3']
        fs = FileSystemStorage()
        date2 = datetime.now().strftime('%Y%m%d%H%M%S') + '2.jpg'
        fs.save(date2, image3)
        path3 = fs.url(date2)
        obj.photo_3 = path3
        obj.save()


    obj.heading1=heading_1
    obj.description1=description_1
    obj.heading2 = heading_2
    obj.description2 = description_2
    obj.heading3 = heading_3
    obj.description3 = description_3
    obj.about_us = aboutus
    obj.mission = mission
    obj.vission = vission
    obj.save()
    return redirect('/eventapp/viewaboutusandslide_get/#a')


def user_gallery_get(request):
    data=Gallery()
    return render(request,'User/usergallery.html',{"data":data})

def user_gallery_post(request):
    title = request.POST['title']
    image_1= request.FILES['image_1']
    email=request.POST['email']


    fs = FileSystemStorage()
    date = datetime.now().strftime('%Y%m%d%H%M%S') + '-1.jpg'
    fs.save(date, image_1)
    path_1 = fs.url(date)

    obj = Gallery()
    obj.title = title
    obj.image_1 = path_1
    obj.email=email
    obj.status='pending'


    obj.save()
    messages.success(request, 'addedsuccessfully')
    return redirect('/eventapp/user_dashboard/')


def approve_gallery(request,id):
    Gallery.objects.filter(id=id).update(status='approved')
    return redirect('/eventapp/viewusergallery_get/#a')

def reject_gallery(request,id):
    Gallery.objects.filter(id=id).update(status='rejected')
    return redirect('/eventapp/viewusergallery_get/#a')

def viewusergallery_get(request):
    a=Gallery.objects.all().exclude(email="admin@gmail.com")
    return render(request,'admin/viewusergallery.html',{'data':a})


def delete_taxibooking(request,id):
    Booking.objects.get(id=id).delete()
    return redirect('/eventapp/view_taxi_bookings/')


def delete_carbooking(request,id):
    Enquiries.objects.get(id=id).delete()
    return redirect('/eventapp/viewenquiries_get/')

def delete_packagebooking(request,id):
    book_packages.objects.get(id=id).delete()
    return redirect('/eventapp/view_package_bookings/')


def delete_eventbooking(request,id):
    book_event.objects.get(id=id).delete()
    return redirect('/eventapp/view_events_bookings/')



