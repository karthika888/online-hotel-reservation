from django.shortcuts import render,redirect
from django.http import HttpResponse

from django.contrib.auth.forms import UserCreationForm

from django.contrib.auth import authenticate,login,logout

from django.contrib import messages
from unicodedata import category

from .models import RoomCategory,Room,Reservation,SpecialRate

from datetime import datetime,date,timedelta

from django.contrib.auth.decorators import login_required

from .forms import AddRoomForm,AddSpecialRateForm

# Create your views here.

def homepage(request):
    return render(request,'homepage.html')


def user_register(request):
    if request.method=='POST':
        form=UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('user_login')
    else:
        form=UserCreationForm()
    return render(request,'user_register.html',{'form':form})

def user_login(request):
    if request.method=='POST':
        username=request.POST.get('username')
        # this username is the name=username givrn in login form in login.html
        password=request.POST.get('password')
        user=authenticate(username=username,password=password)

        if user is not None:
            login(request, user)
            # return render(request,'user_home.html',{'name':username})

            if user.is_superuser:
                return render(request,'admin_home.html',{'name':username})

            else:
                return redirect('user_home')
        else:
            messages.error(request,'Invalid Username or password')
    return render(request,'login.html')


def user_logout(request):
    logout(request)
    return redirect('user_login')

@login_required
def user_home(request):
    categories = RoomCategory.objects.all()
    username=request.user.username
    return render(request, 'user_home.html', {'categories': categories,'name':username})

def available_rooms(request):
    if request.method=='POST':
        start_date=request.POST.get('start_date')
        end_date=request.POST.get('end_date')

        start_date=datetime.strptime(start_date,"%Y-%m-%d").date()
        end_date=datetime.strptime(end_date,"%Y-%m-%d").date()


        if end_date <= start_date:
            messages.error(request,"end date must be greater than startdate")
            return redirect('user_home')

        today=date.today()
        if start_date < today or end_date < today:
            messages.error(request,"start date cannot be lesser than today ")
            return redirect('user_home')


        category_id=request.POST.get('category')

        category=RoomCategory.objects.get(id=category_id)
        rooms=Room.objects.filter(category=category)

        reserved_rooms=Reservation.objects.filter(
            room__in=rooms,
            start_date__lt=end_date,
            end_date__gt=start_date
        ).values_list('room_id',flat=True)

        available_rooms=rooms.exclude(id__in=reserved_rooms)

        return render(request,'available_rooms.html',{'rooms':available_rooms,'start_date':start_date,'end_date':end_date,'category':category})

def book_room(request,r_id):
    if request.method=='POST':
        start_date=request.POST.get('start_date')
        end_date=request.POST.get('end_date')

        room=Room.objects.get(id=r_id)
        category=room.category
        customer_name=request.user.username

        start_date=datetime.strptime(start_date, "%Y-%m-%d").date()
        end_date=datetime.strptime(end_date, "%Y-%m-%d").date()



        room=Room.objects.get(id=r_id)

        days=(end_date-start_date).days


        overlap=Reservation.objects.filter(
            room=room,
            start_date__lt=end_date,
            end_date__gt=start_date
        ).exists()

        if overlap:
            return HttpResponse('This room is already booked for those dates.')


        total_price=0
        current_date=start_date
        base_price=room.category.base_price

        while current_date < end_date:
            special_rate = SpecialRate.objects.filter(
                room_category=room.category,
                start_date__lte=current_date,
                end_date__gte=current_date
            ).first()

            if special_rate:
                rate_multiplier=special_rate.rate_multiplier

            else:
                rate_multiplier=1

            total_price+=base_price*rate_multiplier
            current_date+=timedelta(days=1)

        Reservation.objects.create(
            room=room,
            start_date=start_date,
            end_date=end_date,
            customer_name=request.user.username,
            total_price=total_price
        )

        return render(request,'booking_confirmation.html',{'name':customer_name,'category':category,'room_no':room,'total_price':total_price,'start_date':start_date,'end_date':end_date})

@login_required
def admin_home(request):
    return render(request,'admin_home.html')

def admin_add_room(request):
    if request.method=='POST':
        form=AddRoomForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse('room details saved successfully')
            # return redirect()
    else:
        form=AddRoomForm()

    return render(request,'admin_add_room.html',{'form':form})

def admin_view_rooms(request):
    data=Room.objects.all()
    return render(request,'admin_view_rooms.html',{'data':data})

def admin_view_reservations(request):
    data=Reservation.objects.all()
    return render(request,'admin_view_reservations.html',{'data':data})

def admin_view_category(request):
    data=RoomCategory.objects.all()
    return render(request,'admin_view_category.html',{'data':data})

def admin_add_special_rate(request):
    if request.method=='POST':
        form=AddSpecialRateForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse('seasonal rates saved successfully')
    else:
        form=AddSpecialRateForm()

    return render(request,'admin_add_special_rate.html',{'form':form})