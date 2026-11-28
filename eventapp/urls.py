"""event URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path

from event import settings
from eventapp import views

urlpatterns = [

    path('user_dashboard/',views.user_dashboard),

   path('admin_dashboard/',views.admin_dashboard),

   path('addgalary_get/',views.addgalary_get),
   path('addgalary_post/',views.addgalary_post),


   path('addtaxi_get/',views.addtaxi_get),
   path('addtaxi_post/',views.addtaxi_post),

   path('addvehicle_get/',views.addvehicle_get),
   path('addvehicle_post/',views.addvehicle_post),

   path('adminlogin_get/',views.adminlogin_get),

   path('login_post/',views.login_post),

   path('viewenquiries_get/', views.viewenquiries_get),

   path('viewgallary_get/',views.viewgallary_get),
   path('delete_galary/<id>',views.delete_galary),

   path('viewreview_get/',views.viewreview_get),


   path('viewtaxi_get/',views.viewtaxi_get),
   path('logout_get/',views.logout_get),
   path('delete_taxi/<id>',views.delete_taxi),


   path('viewvehicle_get/',views.viewvehicle_get),
   path('delete_vehicles/<id>',views.delete_vehicles),
   path('viewedit_service/<id>',views.viewedit_service),
   path('edit_services/',views.edit_services),
   path('viewedit_taxi/<id>',views.viewedit_taxi),
   path('edit_taxi/',views.edit_taxi),
   path('viewedit_vehicle/<id>',views.viewedit_vehicle),
   path('edit_vehicle/', views.edit_vehicle),
   path('viewedit_galary/<id>',views.viewedit_galary),
   path('edit_galary/',views.edit_galary),
   path('enguiry_get/<id>',views.enguiry_get),
   path('enguiry/',views.enguiry),
   path('adminviewenquiry/',views.adminviewenquiry),
   # path('more_gallery/<id>',views.more_gallery),
   path('more_taxi_details/<id>',views.more_taxi_details),
   path('booking_get/<id>',views.booking_get),
   path('booking_post/',views.booking_post),
   path('addreview_get/',views.addreview_get),
   path('addreview_post/',views.addreview_post),
   path('userview_review/',views.userview_review),
   path('send_payment_get/<amount>/<id>',views.send_payment_get),
   path('add_event_get/',views.add_event_get),
   path('add_event_post/',views.add_event_post),
   path('viewevent_get/',views.viewevent_get),
   path('delete_events/<id>',views.delete_events),
   path('edit_event_get/<id>',views.edit_event_get),
   path('edit_event_post/',views.edit_event_post),
   path('book_event_get/',views.book_event_get),
   path('book_event_post/',views.book_event_post),
   path('view_events_bookings/',views.view_events_bookings),
   path('add_travel_get/',views.add_travel_get),
   path('add_travel_post/',views.add_travel_post),
   path('viewpackages/',views.viewpackages),
   path('delete_packages/<id>',views.delete_packages),
   path('edit_packages_get/<id>',views.edit_packages_get),
   path('edit_package_post/',views.edit_package_post),
   path('book_package_get/<id>',views.book_package_get),
   path('book_package_post/',views.book_package_post),
   path('view_package_bookings/',views.view_package_bookings),
   path('delete_review/<id>',views.delete_review),
   path('view_taxi_bookings/',views.view_taxi_bookings),
   path('change_password_get/',views.change_password_get),
   path('change_password_post/',views.change_password_post),
   path('forgottpassword/',views.forgottpassword),
   path('forgottpassword_post/',views.forgottpassword_post),
   path('quick_enquiry_post/',views.quick_enquiry_post),
   path('knowmore_get/',views.knowmore_get),
   path('packagedetails_get/',views.packagedetails_get),
   path('eventdetails_get/',views.eventdetails_get),
   path('cardetails_get/',views.cardetails_get),
   path('text_get/',views.text_get),
   path('add_about_and_slide_get/',views.add_about_and_slide_get),
   path('add_about_and_slide_post/',views.add_about_and_slide_post),
   path('viewaboutusandslide_get/',views.viewaboutusandslide_get),
   path('edit_add_aboutus_and_slide_get/<id>',views.edit_add_aboutus_and_slide_get),
   path('edit_about_and_slide_post/',views.edit_about_and_slide_post),
   path('user_gallery_get/',views.user_gallery_get),
   path('user_gallery_post/',views.user_gallery_post),
   path('approve_gallery/<id>',views.approve_gallery),
   path('reject_gallery/<id>',views.reject_gallery),
   path('viewusergallery_get/',views.viewusergallery_get),
   path('delete_taxibooking/<id>',views.delete_taxibooking),
   path('delete_carbooking/<id>',views.delete_carbooking),
   path('delete_packagebooking/<id>',views.delete_packagebooking),
   path('delete_eventbooking/<id>',views.delete_eventbooking),






]

