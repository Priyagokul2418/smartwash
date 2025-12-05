from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from django.utils import timezone
import bcrypt
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from django.utils import timezone
import bcrypt
from django.contrib.auth.hashers import make_password


from laundryapp.models import User
from .serializers import StaffSerializer,CustomerRegistrationSerializer
from .permissions import IsAdminUserOnly
from laundryapp.models import User
from .serializers import StaffSerializer
from .permissions import IsAdminUserOnly


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from django.db.models import Q
from django.contrib.auth.hashers import make_password

from .models import User

from django.shortcuts import get_object_or_404

from .models import Address, User
from .serializers import AddressSerializer, UserSerializer
from django.contrib.auth.hashers import make_password

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import User
# from .serializers import LoginSerializer, VerifyOTPSerializer
from .utils import generate_token
import random
from rest_framework.permissions import AllowAny

from rest_framework_simplejwt.tokens import RefreshToken


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from datetime import datetime
from typing import List
from .models import Customer,Staff
from .serializers import CustomerSerializer,StaffSerializer
from .models import PickupDelivery
from .serializers import (
    PickupDeliverySerializer,
)
 # Assuming you have enums or choices



# views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Order, User
from .serializers import OrderSerializer,OrderItemSerializer
from .permissions import IsStaffOrAdmin# Custom permission class if needed



from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Service, ServiceCategory, ServiceProduct
from .serializers import ServiceSerializer, ServiceCategorySerializer, ServiceProductSerializer


# views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import OrderItem
from .serializers import  OrderItemSerializer
from django.shortcuts import get_object_or_404



from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import User
import random


class UserView(APIView):
    permission_classes = [AllowAny] 
    # -------------------------
    # GET (all users OR single)
    # -------------------------
    def get(self, request, user_id=None):
        if user_id:
            user = get_object_or_404(User, pk=user_id)
            serializer = UserSerializer(user)
            return Response(serializer.data, status=status.HTTP_200_OK)

        users = User.objects.all()
        serializer = UserSerializer(users, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    # -------------------------
    # POST (create user)
    # -------------------------
    def post(self, request):
        data = request.data.copy()  
        
        if User.objects.filter(mobile_no=data.get("mobile_no")).exists():
            return Response(
                {"error": "Mobile number already registered"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        if data.get("email") and User.objects.filter(email=data["email"]).exists():
            return Response(
                {"error": "Email already exists"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        data["password"] = make_password(data.get("password"))

        serializer = UserSerializer(data=data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # -------------------------
    # PUT (update user)
    # -------------------------
    def put(self, request, user_id):
        user = get_object_or_404(User, pk=user_id)

        data = request.data.copy()

        # Hash new password if provided
        if "password" in data and data["password"]:
            data["password"] = make_password(data["password"])
        else:
            data["password"] = user.password  # keep old password

        serializer = UserSerializer(user, data=data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # -------------------------
    # DELETE (remove user)
    # -------------------------
    def delete(self, request, user_id):
        user = get_object_or_404(User, pk=user_id)
        user.delete()
        return Response({"message": "User deleted successfully"}, status=status.HTTP_204_NO_CONTENT)


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from django.shortcuts import get_object_or_404

from .models import User

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken

from .models import User
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
# Create a new file: views/auth_views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from django.http import JsonResponse
import json
from .models import User

class AdminLoginNoCSRF(APIView):
    """
    Admin login without any CSRF protection
    """
    authentication_classes = []
    permission_classes = []
from django.http import JsonResponse
from rest_framework.views import APIView
from django.contrib.auth.hashers import check_password
from rest_framework_simplejwt.tokens import RefreshToken
import json
# from users.models import User   # your user model
class AdminLoginNoCSRF(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        try:
            # Parse JSON safely
            if request.content_type == "application/json":
                try:
                    data = json.loads(request.body.decode())
                    if not isinstance(data, dict):
                        return JsonResponse({"error": "Invalid JSON body"}, status=400)
                except:
                    return JsonResponse({"error": "Invalid JSON format"}, status=400)
            else:
                data = request.data

            mobile_no = data.get("mobile_no")
            password = data.get("password")

            print(f"🔐 Login attempt with mobile: {mobile_no}")

            if not mobile_no or not password:
                return JsonResponse(
                    {"error": "Mobile number and password are required"},
                    status=400
                )

            user = User.objects.filter(mobile_no=mobile_no, role="admin").first()

            if not user:
                print(f"❌ Admin not found: {mobile_no}")
                return JsonResponse({"error": "Admin not found"}, status=404)

            if not check_password(password, user.password):
                print("❌ Invalid password")
                return JsonResponse({"error": "Invalid password"}, status=401)

            refresh = RefreshToken.for_user(user)
            
            response_data = {
                "message": "Admin login successful",
                "admin": {
                    "id": user.user_id,
                    "name": user.name,
                    "mobile_no": user.mobile_no,
                    "email": user.email,
                    "role": user.role,
                },
                "tokens": {
                    "refresh": str(refresh),
                    "access": str(refresh.access_token),
                },
            }

            print(f"✅ Login successful for: {user.name}")

            print("📩 RAW BODY:", request.body)
            print("📩 CONTENT TYPE:", request.content_type)

            response = JsonResponse(response_data, status=200)
            response["Access-Control-Allow-Origin"] = "*"
            response["Access-Control-Allow-Methods"] = "POST, OPTIONS"
            response["Access-Control-Allow-Headers"] = "Content-Type, Authorization"

            return response

        except Exception as e:
            print(f"❌ Server error: {str(e)}")
            return JsonResponse({"error": "Internal server error"}, status=500)


import random
from django.http import JsonResponse
from rest_framework.views import APIView
from django.core.cache import cache
   # adjust import

class AdminForgotPassword(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        mobile = request.data.get("mobile_no")

        if not mobile:
            return JsonResponse({"error": "Mobile number is required"}, status=400)

        user = User.objects.filter(mobile_no=mobile, role="admin").first()

        if not user:
            return JsonResponse({"error": "Admin not found"}, status=404)

        # Generate OTP
        otp = random.randint(100000, 999999)

        # Store OTP in cache for 5 minutes
        cache.set(f"otp_{mobile}", otp, timeout=300)

        print(f"📲 OTP for {mobile} is {otp}")

        return JsonResponse({"message": "OTP sent to your mobile number"}, status=200)
    

class AdminVerifyOTP(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        mobile = request.data.get("mobile_no")
        otp = request.data.get("otp")

        if not mobile or not otp:
            return JsonResponse({"error": "Mobile and OTP required"}, status=400)

        saved_otp = cache.get(f"otp_{mobile}")

        if not saved_otp:
            return JsonResponse({"error": "OTP expired or invalid"}, status=400)

        if str(saved_otp) != str(otp):
            return JsonResponse({"error": "Invalid OTP"}, status=400)

        # OTP verified. Create temporary token
        temp_token = f"reset_{mobile}_{random.randint(10000,99999)}"

        cache.set(temp_token, mobile, timeout=600)  # valid for 10 minutes

        return JsonResponse({
            "message": "OTP verified",
            "reset_token": temp_token
        })
    
class AdminResendOTP(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        mobile = request.data.get("mobile_no")

        if not mobile:
            return JsonResponse({"error": "Mobile number is required"}, status=400)

        user = User.objects.filter(mobile_no=mobile, role="admin").first()

        if not user:
            return JsonResponse({"error": "Admin not found"}, status=404)

        # Generate new OTP
        otp = random.randint(100000, 999999)

        # Store OTP again for 5 minutes (overwrite previous)
        cache.set(f"otp_{mobile}", otp, timeout=300)

        print(f"🔁 RESEND OTP for {mobile} is {otp}")

        return JsonResponse({"message": "OTP resent successfully"}, status=200)

    
from django.contrib.auth.hashers import make_password

class AdminResetPassword(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        reset_token = request.data.get("reset_token")
        new_password = request.data.get("new_password")
        confirm_password = request.data.get("confirm_password")

        if not reset_token or not new_password or not confirm_password:
            return JsonResponse({"error": "All fields are required"}, status=400)

        if new_password != confirm_password:
            return JsonResponse({"error": "Passwords do not match"}, status=400)

        mobile = cache.get(reset_token)
        if not mobile:
            return JsonResponse({"error": "Invalid or expired token"}, status=400)

        user = User.objects.filter(mobile_no=mobile, role="admin").first()

        if not user:
            return JsonResponse({"error": "Admin not found"}, status=404)

        # Update password
        user.password = make_password(new_password)
        user.save()

        # Clear token
        cache.delete(reset_token)

        return JsonResponse({"message": "Password reset successful"})



class LoginView(APIView):
    permission_classes = []  # public access

    def post(self, request):
        mobile = request.data.get("mobile_no")
        name = request.data.get("name")
        role = request.data.get("role", User.UserRole.CUSTOMER)  # <-- default customer

        if not mobile:
            return Response(
                {"success": False, "message": "mobile_no is required"},
                status=400
            )

        # --------------------------
        # EXISTING USER → AUTO LOGIN
        # --------------------------
        user = User.objects.filter(mobile_no=mobile).first()

        if user:
            tokens = generate_token(user)
            return Response({
                "success": True,
                "access_token": tokens["access"],
                "refresh_token": tokens["refresh"],
                "token_type": "bearer",
                "message": "Login successful",
                "user_id": user.user_id,
                "name": user.name,
                "mobile_no": user.mobile_no,
                "role": user.role,
                "auto_login": True
            }, status=200)

        # --------------------------
        # NEW USER → OTP GENERATION
        # --------------------------
        otp = str(random.randint(1000, 9999))

        new_user = User.objects.create(
            mobile_no=mobile,
            otp_code=otp,
            status="pending",
            name=name ,   # fallback name
            role=role ,
            password=make_password(request.data.get('password') ,               
        ))

        print("OTP =", otp)  # remove later

        return Response({
            "success": True,
            "message": "OTP sent to mobile number",
            "mobile_no": mobile,
            "next_step": "verify_otp",
            "user_id": new_user.user_id,
            "role": new_user.role,
            "auto_login": False
        }, status=200)

# class LoginView(APIView):
#     permission_classes = []  # public access

#     def post(self, request):
#         mobile = request.data.get("mobile_no")
#         if not mobile:
#             return Response({"success": False, "message": "mobile_no is required"}, status=400)

#         user = User.objects.filter(mobile_no=mobile).first()

#         if user:
#             # Auto-login → generate JWT using SimpleJWT
#           tokens = generate_token(user)
#           return Response({
#                 "success": True,
#                 "access_token": tokens["access"],  
#                 "refresh_token": tokens["refresh"], 
#                 "token_type": "bearer",
#                 "message": "Login successful",
#                 "user_id": user.user_id,
#                 "name": user.name,
#                 "mobile_no": user.mobile_no,
#                 "role": user.role,
#                 "auto_login": True
#             }, status=200)

#         # New user → send OTP
#         otp = str(random.randint(1000, 9999))
#         new_user = User.objects.create(
#             mobile_no=mobile,
#             otp_code=otp,
#             status="pending",
#             role="admin",
#             name=request.data.get('name')
#         )

#         print("OTP =", otp)

#         return Response({
#             "success": True,
#             "message": "OTP sent to mobile number",
#             "mobile_no": mobile,
#             "next_step": "verify_otp",
#             "user_id": new_user.user_id,
#             "auto_login": False
#         }, status=200)

from rest_framework_simplejwt.tokens import RefreshToken
from .models import User, Customer, Staff

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken

class VerifyOTPView(APIView):
    permission_classes = []

    def post(self, request):
        user_id = request.data.get("user_id")
        otp = request.data.get("otp")
        name = request.data.get("name", None)

        # Validate input
        if not user_id or not otp:
            return Response(
                {"success": False, "message": "user_id and otp are required"},
                status=400
            )

        # Find user
        user = User.objects.filter(user_id=user_id).first()
        if not user:
            return Response({"success": False, "message": "User not found"}, status=404)

        # Validate OTP
        if user.otp_code != otp:
            return Response({"success": False, "message": "Invalid OTP"}, status=400)

        # Update only OTP and status
        user.otp_code = None
        user.status = "active"

        # Update name only if provided
        if name:
            user.name = name

        user.save()

        # Create sub-record depending on existing user.role (DO NOT OVERRIDE)
        if user.role == "customer":
            Customer.objects.get_or_create(
                mobile_no=user.mobile_no,
                defaults={
                    "name": user.name,
                    "email": user.email,
                    "role": "customer"
                }
            )

        elif user.role == "staff":
            Staff.objects.get_or_create(
                mobile_no=user.mobile_no,
                defaults={
                    "name": user.name,
                    "email": user.email,
                    "role": "staff"
                }
            )

        # Create JWT tokens
        refresh = RefreshToken.for_user(user)
        access_token = str(refresh.access_token)

        return Response({
            "success": True,
            "access_token": access_token,
            "refresh_token": str(refresh),
            "token_type": "bearer",
            "message": "Login successful",
            "user_id": user.user_id,
            "name": user.name,
            "mobile_no": user.mobile_no,
            "role": user.role,  # <-- now correct, no overwrite
            "auto_login": False
        }, status=200)



# ------------------------------
# RESEND OTP VIEW
# ------------------------------
class ResendOTPView(APIView):
    permission_classes = []

    def post(self, request):
        mobile = request.data.get("mobile_no")
        if not mobile:
            return Response({"success": False, "message": "mobile_no is required"}, status=400)

        user = User.objects.filter(mobile_no=mobile, status="pending").first()
        if not user:
            return Response({"success": False, "message": "No pending verification found"}, status=404)

        otp = str(random.randint(1000, 9999))
        user.otp_code = otp
        user.save()

        # NOTE: remove otp in production
        print("RESEND OTP =", otp)

        return Response({
            "success": True,
            "message": "A new OTP has been sent successfully.",
            "mobile_no": user.mobile_no,
            "next_step": "verify_otp",
            "cooldown_period": 60,
            "otp": otp
        }, status=200)




from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

class UserMeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user

        # Fetch addresses linked to the User
        addresses = Address.objects.filter(user=user).values(
            "address_id",
            "address_line1",
            "address_line2",
            "landmark",
            "address_type",
            "city",
            "pincode"
        )

        # Load Customer/Staff profile
        customer = None
        staff = None

        if user.role == "customer":
            customer = Customer.objects.filter(mobile_no=user.mobile_no).first()

        elif user.role == "staff":
            staff = Staff.objects.filter(mobile_no=user.mobile_no).first()

        return Response({
            "success": True,
            "user": {
                "user_id": user.user_id,
                "name": user.name,
                "email": user.email,
                "mobile_no": user.mobile_no,
                "role": user.role,
                "status": user.status,
                "image": user.image.url if user.image else None,
                "addresses": list(addresses),
                "customer_profile": {
                    "id": customer.user_id,
                    "name": customer.name,
                    "email": customer.email,
                    "mobile_no": customer.mobile_no,
                    "image_url": customer.image_url,
                    "status": customer.status
                } if customer else None,
                "staff_profile": {
                    "id": staff.user_id,
                    "name": staff.name,
                    "email": staff.email,
                    "mobile_no": staff.mobile_no,
                    "image_url": staff.image_url,
                    "status": staff.status
                } if staff else None
            }
        }, status=200)


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import User, Address
from .serializers import AddressSerializer

class AddressView(APIView):

    # -----------------------------------------
    # GET (single, all, or by user)
    # -----------------------------------------
    def get(self, request, address_id=None, user_id=None):
        # Get address by ID
        if address_id:
            address = get_object_or_404(Address, pk=address_id)
            serializer = AddressSerializer(address)
            return Response(serializer.data, status=status.HTTP_200_OK)

        # Get all addresses of a user
        if user_id:
            addresses = Address.objects.filter(user_id=user_id)
            serializer = AddressSerializer(addresses, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)

        # Get all addresses
        addresses = Address.objects.all()
        serializer = AddressSerializer(addresses, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    # -----------------------------------------
    # POST (create a new address for existing user)
    # -----------------------------------------
    def post(self, request):
        data = request.data.copy()
        mobile_no = data.pop("mobile_no", None)

        if not mobile_no:
            return Response({"error": "mobile_no is required"}, status=400)

        # Find existing user
        try:
            user = User.objects.get(mobile_no=mobile_no)
        except User.DoesNotExist:
            return Response({"error": "User not found"}, status=404)

        # If new address is default, remove default from old ones
        if data.get("is_default"):
            Address.objects.filter(user=user).update(is_default=False)

        serializer = AddressSerializer(data=data)
        if serializer.is_valid():
            serializer.save(user=user)  # attach to existing user
            return Response(serializer.data, status=201)

        return Response(serializer.errors, status=400)

    # -----------------------------------------
    # PUT (update address)
    # -----------------------------------------
    def put(self, request, address_id):
        address = get_object_or_404(Address, pk=address_id)
        data = request.data.copy()

        # If updating default address, remove default from others
        if data.get("is_default"):
            Address.objects.filter(user_id=address.user_id).update(is_default=False)

        serializer = AddressSerializer(address, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # -----------------------------------------
    # DELETE (soft delete address)
    # -----------------------------------------
    def delete(self, request, address_id):
        address = get_object_or_404(Address, pk=address_id)
        address.status = "inactive"  # soft delete
        address.save()
        return Response({"message": "Address deleted successfully"}, status=status.HTTP_204_NO_CONTENT)




class CustomerAPIView(APIView):

    # ============================
    # GET  → list customers
    # ============================
    def get(self, request, customer_id=None):
        search = request.query_params.get("search")

        if customer_id:  
            customer = get_object_or_404(User, user_id=customer_id, role="customer")

            return Response(CustomerSerializer(customer).data)

        customers = User.objects.filter(role="customer")

        if search:
            customers = customers.filter(
                Q(name__icontains=search) |
                Q(mobile_no__icontains=search) |
                Q(email__icontains=search)
            )

        return Response(CustomerSerializer(customers, many=True).data)

    # ============================
    # POST → create customer
    # ============================
    def post(self, request, customer_id=None):
        if customer_id:
            # This is for adding addresses to existing customer
            return self.add_address(request, customer_id)
        else:
            # This is for new customer registration
            return self.register_customer(request)
    
    def register_customer(self, request):
        serializer = CustomerRegistrationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data

        # Check mobile already exists
        if User.objects.filter(mobile_no=data["mobile_no"]).exists():
            return Response({"detail": "Mobile number already registered"},
                            status=status.HTTP_400_BAD_REQUEST)

        # Check email exists (optional)
        if data.get("email") and User.objects.filter(email=data["email"]).exists():
            return Response({"detail": "Email already registered"},
                            status=status.HTTP_400_BAD_REQUEST)

        customer = serializer.save()
        return Response(CustomerRegistrationSerializer(customer).data, status=status.HTTP_201_CREATED)
    
    def add_address(self, request, customer_id):
        try:
            customer = User.objects.get(user_id=customer_id, role='customer')
        except User.DoesNotExist:
            return Response({"detail": "Customer not found"}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = AddressSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        address = Address.objects.create(user=customer, **serializer.validated_data)
        return Response(AddressSerializer(address).data, status=status.HTTP_201_CREATED)
    
    def put(self, request, customer_id):
        try:
            customer = User.objects.get(user_id=customer_id, role="customer")
        except User.DoesNotExist:
            return Response({"detail": "Customer not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = CustomerRegistrationSerializer(customer, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data, status=status.HTTP_200_OK)

    # ============================
    # DELETE → delete customer
    # ============================
    def delete(self, request, customer_id):
        try:
            customer = User.objects.get(user_id=customer_id, role="customer")
        except User.DoesNotExist:
            return Response({"detail": "Customer not found"}, status=status.HTTP_404_NOT_FOUND)

        # SOFT DELETE
        
        customer.status = "inactive"
        customer.save()

        return Response({"detail": "Customer marked as inactive"}, status=status.HTTP_200_OK)



class CustomerOrderAPIView(APIView):

    # ============================
    # GET → fetch orders by customer_id
    # ============================
    def get(self, request, customer_id):
        customer = get_object_or_404(User, id=customer_id, role="customer")

        orders = Order.objects.filter(customer=customer).order_by("-created_at")

        # Optional Filters
        status_filter = request.query_params.get("status")
        date_from = request.query_params.get("from")
        date_to = request.query_params.get("to")

        if status_filter:
            orders = orders.filter(status=status_filter)

        if date_from:
            orders = orders.filter(created_at__date__gte=date_from)

        if date_to:
            orders = orders.filter(created_at__date__lte=date_to)

        return Response(OrderSerializer(orders, many=True).data)

    # ============================
    # POST → create order for customer
    # ============================
    def post(self, request, customer_id):
        customer = get_object_or_404(User, id=customer_id, role="customer")

        data = request.data.copy()
        data["customer"] = customer.id

        serializer = OrderSerializer(data=data)
        serializer.is_valid(raise_exception=True)

        order = serializer.save()

        return Response(OrderSerializer(order).data, status=201)

    # ============================
    # PUT → update order
    # ============================
    def put(self, request, customer_id):
        order_id = request.data.get("order_id")

        if not order_id:
            return Response({"detail": "order_id is required"}, status=400)

        order = get_object_or_404(Order, id=order_id, customer_id=customer_id)

        serializer = OrderSerializer(order, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)

        updated_order = serializer.save()

        return Response(OrderSerializer(updated_order).data)

    # ============================
    # DELETE → cancel order
    # ============================
    def delete(self, request, customer_id):
        order_id = request.data.get("order_id")

        if not order_id:
            return Response({"detail": "order_id is required"}, status=400)

        order = get_object_or_404(Order, id=order_id, customer_id=customer_id)

        # Soft delete = cancel order
        order.status = "cancelled"
        order.save()

        return Response({"message": "Order cancelled successfully"})


    # ============================
    # PUT → update customer
    # ============================
    def put(self, request, customer_id):
        customer = get_object_or_404(User, id=customer_id, role="customer")

        serializer = CustomerSerializer(customer, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        
        updated_customer = serializer.save()

        return Response(CustomerSerializer(updated_customer).data)

    # ============================
    # DELETE → soft delete
    # ============================
    def delete(self, request, customer_id):
        customer = get_object_or_404(User, id=customer_id, role="customer")
        customer.status = "inactive"
        customer.save()

        return Response({"message": "Customer deleted successfully"})





class StaffView(APIView):
    permission_classes = [IsAdminUserOnly]

    # -----------------------------------------
    # GET (all staff OR single staff)
    # -----------------------------------------
    def get(self, request, staff_id=None):

        # GET single staff by ID
        if staff_id:
            staff = get_object_or_404(User, pk=staff_id, role=User.UserRole.STAFF.value)
            serializer = StaffSerializer(staff)
            return Response(serializer.data, status=status.HTTP_200_OK)

        # GET all staff with optional filters
        role = request.query_params.get("role")
        status_filter = request.query_params.get("status")

        staff_qs = User.objects.filter(role=User.UserRole.STAFF.value)

        if role:
            staff_qs = staff_qs.filter(role=role)

        if status_filter:
            staff_qs = staff_qs.filter(status=status_filter)

        serializer = StaffSerializer(staff_qs, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    # -----------------------------------------
    # POST (create staff)
    # -----------------------------------------
    def post(self, request):
    # ----------------------------
    # Only admin can create staff
    # ----------------------------
        if request.user.role != User.UserRole.ADMIN.value:
            return Response(
                {"detail": "Only admin can create staff members"},
                status=status.HTTP_403_FORBIDDEN
            )

        serializer = StaffSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        # Check if email exists
        if User.objects.filter(email=serializer.validated_data["email"]).exists():
            return Response({"detail": "Email already registered"}, status=400)

        # Create staff
        new_staff = User(
            name=serializer.validated_data["name"],
            email=serializer.validated_data["email"],
            mobile_no=serializer.validated_data["mobile_no"],
            password=make_password(serializer.validated_data["password"]),
            role=User.UserRole.STAFF.value,  # force role as STAFF
            status=serializer.validated_data["status"],
            created_at=timezone.now(),
            updated_at=timezone.now(),
        )
        new_staff.save()

        return Response(
            StaffSerializer(new_staff).data,
            status=status.HTTP_201_CREATED
        )


    # -----------------------------------------
    # PUT (update staff)
    # -----------------------------------------
    def put(self, request, staff_id):

        staff = get_object_or_404(User, pk=staff_id, role=User.UserRole.STAFF.value)

        serializer = StaffSerializer(staff, data=request.data, partial=True)

        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        update_data = serializer.validated_data

        # Email change validation
        if "email" in update_data and update_data["email"] != staff.email:
            if User.objects.filter(email=update_data["email"]).exists():
                return Response({"detail": "Email already registered"}, status=400)

        # Handle password hashing
        if "password" in update_data:
            staff.password = make_password(update_data["password"])
            update_data.pop("password")

        # Update all other fields
        for field, value in update_data.items():
            setattr(staff, field, value)

        staff.updated_at = timezone.now()
        staff.save()

        return Response(
            StaffSerializer(staff).data,
            status=status.HTTP_200_OK
        )

    # -----------------------------------------
    # DELETE (soft delete staff)
    # -----------------------------------------
    def delete(self, request, staff_id):

        staff = get_object_or_404(User, pk=staff_id, role=User.UserRole.STAFF.value)

        if request.user.id == staff.id:
            return Response(
                {"detail": "Cannot delete your own account"},
                status=status.HTTP_400_BAD_REQUEST
            )

        staff.status = "inactive"
        staff.updated_at = timezone.now()
        staff.save()

        return Response(
            {"message": "Staff member deleted successfully"},
            status=status.HTTP_204_NO_CONTENT
        )
    


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from django.db.models import Q
from django.utils import timezone

from .models import Order, OrderItem, Address, User
from .serializers import OrderSerializer, OrderItemSerializer
from .utils import (
    convert_order_status,
    convert_service_type,
    convert_category_name,
    convert_product_name,
    generate_token,
    get_created_by_identifier,
)


class StaffOrderView(APIView):
    

    # -----------------------------------------
    # GET Orders
    # -----------------------------------------
    def get(self, request, order_id=None, user_id=None):
        if order_id:
            order = get_object_or_404(Order, pk=order_id)
            serializer = OrderSerializer(order)
            return Response(serializer.data, status=status.HTTP_200_OK)

        if user_id:
            orders = Order.objects.filter(user_id=user_id).order_by("-created_at")
        else:
            # Apply filters for status/search query params
            orders = Order.objects.all().order_by("-created_at")
            status_param = request.query_params.get("status")
            search = request.query_params.get("search")

            if status_param:
                orders = orders.filter(status=convert_order_status(status_param))
            if search:
                orders = orders.filter(Token_no__icontains=search)

        serializer = OrderSerializer(orders, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    # -----------------------------------------
    # POST: Create a new order
    # -----------------------------------------
    def post(self, request):
        data = request.data
        staff_user = request.user

        try:
            # Handle customer assignment
            customer_id = data.get("customer_id")
            if customer_id:
                customer = get_object_or_404(User, pk=customer_id)
            else:
                customer = staff_user

            # Handle address creation
            address_data = data.get("address", {})
            address = Address.objects.create(
                user=customer,
                name=customer.name,
                mobile_no=customer.mobile_no,
                address_line1=address_data.get("address_line1"),
                address_line2=address_data.get("address_line2"),
                city=address_data.get("city"),
                pincode=address_data.get("pincode"),
                landmark=address_data.get("landmark", ""),
            )

            # Create Order
            token_no = generate_token()
            created_by = get_created_by_identifier(staff_user, data)
            service_type = convert_service_type(data.get("service"))

            order = Order.objects.create(
                user=customer,
                address=address,
                Token_no=token_no,
                service=service_type,
                status=Order.Status.PENDING,
                created_by=created_by,
                updated_by=created_by,
            )

            # Create Order Items
            items_data = data.get("items", [])
            for item in items_data:
                OrderItem.objects.create(
                    order=order,
                    category_name=item.get("category_name"),
                    product_name=item.get("product_name"),
                    quantity=item.get("quantity"),
                    service=service_type,
                    status="pending",
                    created_by=created_by,
                    updated_by=created_by,
                )

            serializer = OrderSerializer(order)
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        except Exception as e:
            return Response(
                {"detail": f"Staff order creation failed: {str(e)}"},
                status=status.HTTP_400_BAD_REQUEST,
            )

    # -----------------------------------------
    # PUT: Update order
    # -----------------------------------------
    def put(self, request, order_id):
        order = get_object_or_404(Order, pk=order_id)
        data = request.data
        staff_user = request.user
        identifier = staff_user.mobile_no or staff_user.email or staff_user.name
        now = timezone.now()

        # Update status
        if "status" in data:
            new_status = convert_order_status(data["status"])
            order.status = new_status

            # Automatically update timestamps and who did the action
            if new_status == Order.Status.PICKED_UP:
                order.picked_at = now
                order.picked_by = identifier
            elif new_status == Order.Status.COMPLETED:
                order.delivered_at = now
                order.delivered_by = identifier
            elif new_status == Order.Status.CANCELLED:
                order.cancelled_at = now
                order.cancelled_by = identifier

        # Update service type
        if "service" in data:
            order.service = convert_service_type(data["service"])

        # Update address if provided
        address_fields = ["address_line1", "address_line2", "city", "state", "pincode", "landmark"]
        if any(field in data for field in address_fields):
            address = order.address
            for field in address_fields:
                if field in data:
                    setattr(address, field, data[field])
            address.save()

        # Always update `updated_at` and `updated_by`
        order.updated_at = now
        order.updated_by = identifier
        order.save()

        serializer = OrderSerializer(order)
        return Response(serializer.data, status=status.HTTP_200_OK)


    # -----------------------------------------
    # DELETE: Delete order
    # -----------------------------------------
    def delete(self, request, order_id):
        order = get_object_or_404(Order, pk=order_id)
        order.delete()
        return Response({"message": "Order deleted successfully"}, status=status.HTTP_204_NO_CONTENT)

class OrderActionView(APIView):
    

    def post(self, request, order_id, action):
        order = get_object_or_404(Order, pk=order_id)
        staff_user = request.user
        staff_identifier = staff_user.user_id   
        now = timezone.now()

        # ------------------------------
        # Confirm Order
        # ------------------------------
        if action == "confirm":
            order.status = Order.OrderStatus.CONFIRMED
            order.confirmed_at = now
            order.updated_by = staff_identifier

        # ------------------------------
        # Pick Order
        # ------------------------------
        elif action == "pick":
            order.status = Order.OrderStatus.PICKED

            if not order.Token_no:
                order.Token_no = Order.generate_token()

            order.picked_at = now
            order.picked_by = staff_identifier
            order.updated_by = staff_identifier

        # ------------------------------
        # Deliver Order
        # ------------------------------
        elif action == "deliver":
            order.status = Order.OrderStatus.DELIVERED
            order.delivered_at = now
            order.delivered_by = staff_identifier
            order.updated_by = staff_identifier

        else:
            return Response({"detail": "Invalid action"}, status=status.HTTP_400_BAD_REQUEST)

        order.save()

        serializer = OrderSerializer(order)
        return Response(serializer.data, status=status.HTTP_200_OK)


class ServiceView(APIView):

    authentication_classes = []    # <— ANYONE CAN ACCESS
    permission_classes = []     
    def get(self, request, service_id=None):
        if service_id:
            service = get_object_or_404(Service, id=service_id)
            serializer = ServiceSerializer(service)
            return Response(serializer.data)
        else:
            services = Service.objects.all()
            serializer = ServiceSerializer(services, many=True)
            return Response(serializer.data)

    def post(self, request):
        serializer = ServiceSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        service = serializer.save()
        return Response(ServiceSerializer(service).data, status=status.HTTP_201_CREATED)

    def put(self, request, service_id):
        service = get_object_or_404(Service, id=service_id)
        serializer = ServiceSerializer(service, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        service = serializer.save()
        return Response(ServiceSerializer(service).data)

    def delete(self, request, service_id):
        service = get_object_or_404(Service, id=service_id)
        service.delete()
        return Response({"detail": "Service deleted"},status=status.HTTP_204_NO_CONTENT)
    


# ---------------------------------------------------------
# CATEGORY VIEW (FULL NESTED SUPPORT)
# ---------------------------------------------------------
class CategoryView(APIView):
    authentication_classes = []    # <— ANYONE CAN ACCESS
    permission_classes = []     
    def get(self, request, service_id=None, category_id=None):
        # -----------------------------------------
        # /services/<service_id>/categories/
        # -----------------------------------------
        if service_id and category_id is None:
            categories = ServiceCategory.objects.filter(service_id=service_id)
            serializer = ServiceCategorySerializer(categories, many=True)
            return Response(serializer.data)

        # -----------------------------------------
        # /services/<service_id>/categories/<category_id>
        # -----------------------------------------
        if service_id and category_id:
            category = get_object_or_404(
                ServiceCategory, id=category_id, service_id=service_id
            )
            serializer = ServiceCategorySerializer(category)
            return Response(serializer.data)

        # -----------------------------------------
        # /categories/
        # -----------------------------------------
        if category_id is None:
            categories = ServiceCategory.objects.all()
            serializer = ServiceCategorySerializer(categories, many=True)
            return Response(serializer.data)

        # -----------------------------------------
        # /categories/<category_id>
        # -----------------------------------------
        category = get_object_or_404(ServiceCategory, id=category_id)
        serializer = ServiceCategorySerializer(category)
        return Response(serializer.data)
    
    def post(self, request, service_id=None):
        data = request.data.copy()

        # -----------------------------------------
        # 1️⃣ If service_id is provided (nested)
        # -----------------------------------------
        if service_id is not None:
            service = get_object_or_404(Service, id=service_id)
            data['service'] = service.id

        # -----------------------------------------
        # 2️⃣ If service_id is NOT provided,
        #    use 'service' field from request body (if exists)
        # -----------------------------------------
        else:
            if 'service' not in data:
                return Response(
                    {"error": "service is required (either via URL or body)."},
                    status=status.HTTP_400_BAD_REQUEST
                )

        serializer = ServiceCategorySerializer(data=data)
        serializer.is_valid(raise_exception=True)
        category = serializer.save()

        return Response(
            ServiceCategorySerializer(category).data,
            status=status.HTTP_201_CREATED
        )


    def put(self, request, category_id):
        category = get_object_or_404(ServiceCategory, id=category_id)
        serializer = ServiceCategorySerializer(category, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        category = serializer.save()
        return Response(ServiceCategorySerializer(category).data)

    def delete(self, request, category_id):
        category = get_object_or_404(ServiceCategory, id=category_id)
        category.delete()
        return Response({"detail": "Category deleted"}, status=status.HTTP_204_NO_CONTENT)


 
# --------------------------
# Product Views
# --------------------------

# ---------------------------------------------------------
# PRODUCT VIEW (FULL NESTED SUPPORT)
# ---------------------------------------------------------
class ProductView(APIView):
    authentication_classes = []    
    permission_classes = []     
    def get(self, request, service_id=None, category_id=None, product_id=None):

        # ---------------------------------------------------
        # /services/<service_id>/categories/<category_id>/products
        # ---------------------------------------------------
        if service_id and category_id and not product_id:
            products = ServiceProduct.objects.filter(category_id=category_id)
            serializer = ServiceProductSerializer(products, many=True)
            return Response(serializer.data)

        # ---------------------------------------------------
        # /categories/<category_id>/products
        # ---------------------------------------------------
        if category_id and not product_id and not service_id:
            products = ServiceProduct.objects.filter(category_id=category_id)
            serializer = ServiceProductSerializer(products, many=True)
            return Response(serializer.data)

        # ---------------------------------------------------
        # /services/<service_id>/categories/<category_id>/products/<product_id>
        # ---------------------------------------------------
        if service_id and category_id and product_id:
            product = get_object_or_404(ServiceProduct, id=product_id, category_id=category_id)
            serializer = ServiceProductSerializer(product)
            return Response(serializer.data)

        # ---------------------------------------------------
        # /categories/<category_id>/products/<product_id>
        # ---------------------------------------------------
        if category_id and product_id:
            product = get_object_or_404(ServiceProduct, id=product_id, category_id=category_id)
            serializer = ServiceProductSerializer(product)
            return Response(serializer.data)

        # ---------------------------------------------------
        # /products/
        # ---------------------------------------------------
        if product_id is None:
            products = ServiceProduct.objects.all()
            serializer = ServiceProductSerializer(products, many=True)
            return Response(serializer.data)

        # ---------------------------------------------------
        # /products/<product_id>
        # ---------------------------------------------------
        product = get_object_or_404(ServiceProduct, id=product_id)
        serializer = ServiceProductSerializer(product)
        return Response(serializer.data)

    def post(self, request, category_id=None, service_id=None):
        data = request.data.copy()

        # ----------------------------------------------------
        # 1️⃣ If category_id is provided via URL
        # ----------------------------------------------------
        if category_id is not None:
            category = get_object_or_404(ServiceCategory, id=category_id)

            # If service_id is also given, validate relationship
            if service_id is not None and category.service_id != service_id:
                return Response(
                    {"error": "Category does not belong to the given service."},
                    status=400
                )

            data['category'] = category.id

        else:
            # ----------------------------------------------------
            # 2️⃣ No category_id in URL — require "category" in body
            # ----------------------------------------------------
            if 'category' not in data:
                return Response(
                    {"error": "category is required (either via URL or body)."},
                    status=400
                )

            # Validate the category exists
            category = get_object_or_404(ServiceCategory, id=data['category'])

        # ----------------------------------------------------
        # 3️⃣ Create the product
        # ----------------------------------------------------
        serializer = ServiceProductSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        product = serializer.save()

        return Response(
            ServiceProductSerializer(product).data,
            status=status.HTTP_201_CREATED
        )

    def put(self, request, product_id):
        product = get_object_or_404(ServiceProduct, id=product_id)
        serializer = ServiceProductSerializer(product, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        product = serializer.save()
        return Response(ServiceProductSerializer(product).data)

    def delete(self, request, product_id):
        product = get_object_or_404(ServiceProduct, id=product_id)
        product.delete()
        return Response({"detail": "Product deleted"}, status=status.HTTP_204_NO_CONTENT)


class ServiceFullDetailsView(APIView):
    """
    FULL CRUD NESTED:
    GET    → Return all services with categories + products
    POST   → Create service with nested categories + products
    PUT    → Update service with nested categories + products
    DELETE → Delete full service tree
    """

    # ----------------------------------------
    # GET → ALL SERVICES WITH FULL NESTED DATA
    # ----------------------------------------
    def get(self, request, service_id=None):
        if service_id is None:
            services = Service.objects.all()
            data = self.serialize_service_list(services)
            return Response(data, status=200)
        
        service = get_object_or_404(Service, id=service_id)
        data = self.serialize_service(service)
        return Response(data, status=200)

    # -------------------------------------
    # POST → CREATE SERVICE + CATEGORIES + PRODUCTS
    # Body Example:
    # {
    #   "name": "Laundry",
    #   "categories": [
    #       {
    #         "name": "Men",
    #         "products": [
    #             {"name": "Shirt", "price": 25},
    #             {"name": "Pant", "price": 30}
    #         ]
    #       }
    #   ]
    # }
    # -------------------------------------
    def post(self, request):
        data = request.data

        # Create Service
        service = Service.objects.create(name=data["name"])

        # Create nested categories + products
        for cat in data.get("categories", []):
            category = ServiceCategory.objects.create(
                name=cat["name"],
                service=service
            )

            for prod in cat.get("products", []):
                ServiceProduct.objects.create(
                    name=prod["name"],
                    price=prod["price"],
                    category=category
                )

        return Response(self.serialize_service(service), status=201)

    # -------------------------------------
    # PUT → UPDATE SERVICE + CATEGORIES + PRODUCTS
    # -------------------------------------
    def put(self, request, service_id):
        service = get_object_or_404(Service, id=service_id)
        data = request.data

        # Update service
        service.name = data.get("name", service.name)
        service.save()

        # Delete old categories & products → easier handling
        ServiceCategory.objects.filter(service=service).delete()

        # Recreate tree
        for cat in data.get("categories", []):
            category = ServiceCategory.objects.create(
                name=cat["name"],
                service=service
            )

            for prod in cat.get("products", []):
                ServiceProduct.objects.create(
                    name=prod["name"],
                    price=prod["price"],
                    category=category
                )

        return Response(self.serialize_service(service), status=200)

    # -------------------------------------
    # DELETE → DELETE SERVICE + NESTED DATA
    # -------------------------------------
    def delete(self, request, service_id):
        service = get_object_or_404(Service, id=service_id)
        service.delete()
        return Response({"message": "Service & all nested data deleted"}, status=204)

    # -------------------------------------
    # HELPER: SERIALIZE SINGLE SERVICE
    # -------------------------------------
    def serialize_service(self, service):
        categories = ServiceCategory.objects.filter(service=service)

        return {
            "id": service.id,
            "name": service.name,
            "categories": [
                {
                    "id": cat.id,
                    "name": cat.name,
                    "products": [
                        {
                            "id": prod.id,
                            "name": prod.name,
                            "price": prod.price
                        }
                        for prod in ServiceProduct.objects.filter(category=cat)
                    ]
                }
                for cat in categories
            ]
        }

    # -------------------------------------
    # HELPER: SERIALIZE LIST OF SERVICES
    # -------------------------------------
    def serialize_service_list(self, services):
        return [self.serialize_service(s) for s in services]




class OrderItemView(APIView):
  
    def get(self, request, order_id, item_id=None):
        if item_id:
            item = get_object_or_404(OrderItem, id=item_id, order_id=order_id)
            serializer = OrderItemSerializer(item)
        else:
          
            items = OrderItem.objects.filter(order_id=order_id)
            serializer = OrderItemSerializer(items, many=True)
        return Response(serializer.data)

    def post(self, request, order_id):
        data = request.data

        if isinstance(data, list):
            serializer = OrderItemSerializer(data=data, many=True)
        else:
            serializer = OrderItemSerializer(data=data)

        if serializer.is_valid():
            if isinstance(data, list):
                items = [OrderItem(order_id=order_id, **item) for item in serializer.validated_data]
                OrderItem.objects.bulk_create(items)
                response_serializer = OrderItemSerializer(items, many=True)
                return Response(response_serializer.data, status=status.HTTP_201_CREATED)
            else:
                item = OrderItem.objects.create(order_id=order_id, **serializer.validated_data)
                response_serializer = OrderItemSerializer(item)
                return Response(response_serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, order_id, item_id):
        item = get_object_or_404(OrderItem, id=item_id, order_id=order_id)
        serializer = OrderItemSerializer(item, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(OrderItemSerializer(item).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, order_id, item_id):
        item = get_object_or_404(OrderItem, id=item_id, order_id=order_id)
        item.delete()
        return Response({"success": True, "message": "Order item deleted"}, status=status.HTTP_204_NO_CONTENT)



import traceback


class OrderView(APIView):
    

    def get(self, request, order_id=None, user_id=None):
        if order_id:
            order = get_object_or_404(Order, id=order_id)
            serializer = OrderSerializer(order)
        else:
            if user_id:
                orders = Order.objects.filter(user_id=user_id)
            else:
                orders = Order.objects.all()
            serializer = OrderSerializer(orders, many=True)
        return Response(serializer.data)

    
    

    def post(self, request, user_id=None):
        try:
            print("📦 Received order data:", request.data)

            # Extract user_id from payload
            payload_user_id = request.data.get('user_id')
            if not payload_user_id:
                return Response(
                    {"detail": "user_id is required in the request body"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            # Permission check
            current_user = request.user
            if current_user.role == "customer" and current_user.user_id != payload_user_id:
                return Response(
                    {"detail": "Customers can only create orders for themselves"},
                    status=status.HTTP_403_FORBIDDEN
                )

            # Ensure target user exists
            try:
                target_user = User.objects.get(user_id=payload_user_id)
            except User.DoesNotExist:
                return Response(
                    {"detail": f"User with user_id {payload_user_id} does not exist"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            # Validate main order data
            serializer = OrderSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)

            # Role-based initial status
            initial_status = "pending"
            if current_user.role in ["admin"]:
                initial_status = "confirmed"

            # FIX: Remove incoming status to prevent duplicate keyword argument
            validated = serializer.validated_data.copy()
            validated.pop("status", None)

            # ---- CREATE ORDER ----
            order = Order.objects.create(
                user_id=payload_user_id,
                status=initial_status,
                **validated
            )

            print("✅ Order created successfully:", order.order_id)

            # ---- CREATE ORDER ITEMS ----
            items_data = request.data.get('items', [])
            print(f"📋 Processing {len(items_data)} items...")

            order_items = []

            for item_data in items_data:
                try:
                    print(f"🔍 Item: {item_data}")

                    # Service lookup
                    service_id = item_data.get("service_id") or item_data.get("service")
                    if not service_id:
                        raise ValueError("service_id is required in each item")

                    service = Service.objects.get(id=service_id)

                    # Category & Product
                    category_name = item_data.get('category_name')
                    product_name = item_data.get('product_name')

                    if not category_name or not product_name:
                        raise ValueError("category_name and product_name required")

                    # Category ensure exists
                    category, created = ServiceCategory.objects.get_or_create(
                        name=category_name,
                        defaults={"description": f"Auto-created category {category_name}"}
                    )
                    if created:
                        print(f"🆕 Created new category: {category.name}")

                    # Product ensure exists
                    product, created = ServiceProduct.objects.get_or_create(
                        name=product_name,
                        defaults={
                            "category": category,
                            "price": item_data.get("price", 0),
                            "description": f"Auto-created product {product_name}"
                        }
                    )
                    if created:
                        print(f"🆕 Created new product: {product.name}")

                    # Create OrderItem
                    oi = OrderItem.objects.create(
                        order=order,
                        service=service,
                        category=category,
                        product=product,
                        quantity=item_data.get("quantity", 1)
                    )

                    order_items.append(oi)
                    print(f"✅ Added item: {product.name} x{oi.quantity}")

                except Exception as item_error:
                    print(f"❌ Error creating item: {item_error}")
                    print(traceback.format_exc())

            # Debug count
            db_item_count = OrderItem.objects.filter(order=order).count()
            print(f"📌 DB item count: {db_item_count}")

            # Prepare final response
            order.refresh_from_db()
            response_serializer = OrderSerializer(order)

            return Response(response_serializer.data, status=status.HTTP_201_CREATED)

        except Exception as e:
            print("❌ Error creating order:", str(e))
            print(traceback.format_exc())
            return Response(
                {"detail": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


    def put(self, request, order_id):
        print(f"🔄 PUT request received for order {order_id}")
        print(f"📦 Request data: {request.data}")
        
        order = get_object_or_404(Order, order_id=order_id)
        
        # Update order fields
        serializer = OrderSerializer(order, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        
        # Handle order items update if provided
        if 'items' in request.data and isinstance(request.data['items'], list):
            items_data = request.data['items']
            print(f"📋 Processing {len(items_data)} order items for update...")
            
            for item_data in items_data:
                order_item_id = item_data.get('order_item_id')
                if order_item_id:
                    try:
                        # Update existing order item
                        order_item = OrderItem.objects.get(
                            order_item_id=order_item_id, 
                            order=order
                        )
                        
                        # Update quantity
                        if 'quantity' in item_data:
                            order_item.quantity = item_data['quantity']
                        
                        # Update service if provided
                        if 'service' in item_data:
                            try:
                                service = Service.objects.get(name=item_data['service'])
                                order_item.service = service
                            except Service.DoesNotExist:
                                print(f"⚠️ Service '{item_data['service']}' not found")
                        
                        # Update status if provided
                        if 'status' in item_data:
                            order_item.status = item_data['status']
                        
                        order_item.save()
                        print(f"✅ Updated order item {order_item_id}: quantity={order_item.quantity}")
                        
                    except OrderItem.DoesNotExist:
                        print(f"⚠️ Order item {order_item_id} not found for order {order_id}")
                        # Create new item if needed
                        if all(k in item_data for k in ['category_name', 'product_name']):
                            print(f"➕ Creating new order item...")
                            # Similar logic to post method
                            try:
                                service = Service.objects.get(name=item_data.get('service', order.service))
                                category = ServiceCategory.objects.get(name=item_data['category_name'])
                                product = ServiceProduct.objects.get(name=item_data['product_name'])
                                
                                OrderItem.objects.create(
                                    order=order,
                                    service=service,
                                    category=category,
                                    product=product,
                                    quantity=item_data.get('quantity', 1),
                                    status=item_data.get('status', 'pending')
                                )
                                print(f"✅ Created new order item")
                            except Exception as e:
                                print(f"❌ Error creating order item: {e}")
        
        # Refresh order to get updated items
        order.refresh_from_db()
        
        # Return updated order with items
        response_serializer = OrderSerializer(order)
        print(f"✅ Order {order_id} updated successfully")
        return Response(response_serializer.data)

    def delete(self, request, order_id):
        order = get_object_or_404(Order, order_id=order_id)
        order.delete()
        return Response({"success": True, "message": "Order deleted"}, status=status.HTTP_204_NO_CONTENT)





class PickupDeliveryView(APIView):
    
    def get(self, request, pd_id=None, order_id=None):
        if pd_id:
            pickup = get_object_or_404(PickupDelivery, id=pd_id)
            serializer = PickupDeliverySerializer(pickup)
            return Response(serializer.data)
        elif order_id:
            pickups = PickupDelivery.objects.filter(order_id=order_id)
            serializer = PickupDeliverySerializer(pickups, many=True)
            return Response(serializer.data)
        else:
            pickups = PickupDelivery.objects.all()
            serializer = PickupDeliverySerializer(pickups, many=True)
            return Response(serializer.data)


    def post(self, request):
        serializer = PickupDeliverySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        pickup = PickupDelivery.objects.create(**serializer.validated_data)
        return Response(PickupDeliverySerializer(pickup).data, status=status.HTTP_201_CREATED)

    def put(self, request, pd_id):
        pickup = get_object_or_404(PickupDelivery, id=pd_id)
        serializer = PickupDeliverySerializer(pickup, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        update_data = serializer.validated_data

        now = timezone.now()

        # Handle automatic timestamps based on status changes
        if 'status' in update_data:
            new_status = update_data['status']

            if new_status == PickupDelivery.ServiceType.PICKUP and not pickup.picked_at:
                update_data['picked_at'] = now

            elif new_status == PickupDelivery.ServiceType.DELIVERY and not pickup.delivered_at:
                update_data['delivered_at'] = now

            # Set actual_date if status updated
            update_data['actual_date'] = now

        # Apply updates to the instance
        for field, value in update_data.items():
            setattr(pickup, field, value)

        pickup.updated_at = now
        pickup.save()

        return Response(PickupDeliverySerializer(pickup).data)

    def delete(self, request, pd_id):
        pickup = get_object_or_404(PickupDelivery, id=pd_id)
        pickup.delete()
        return Response({"success": True, "message": "Pickup/Delivery deleted"})
    


from django.utils import timezone
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

class PickupDeliveryActionView(APIView):
    """
    POST /pickup-delivery/{pd_id}/{action}/
    action: mark-picked-up / mark-delivered
    """
    def post(self, request, pd_id, action):
        pickup = get_object_or_404(PickupDelivery, id=pd_id)
        now = timezone.now()

        if action == "mark-picked-up" and pickup.service_type == PickupDelivery.ServiceType.PICKUP:
            pickup.picked_at = now
            pickup.status = PickupDelivery.ServiceType.PICKUP
        elif action == "mark-delivered" and pickup.service_type == PickupDelivery.ServiceType.DELIVERY:
            pickup.delivered_at = now
            pickup.status = PickupDelivery.ServiceType.DELIVERY
        else:
            return Response({"detail": "Invalid action"}, status=status.HTTP_400_BAD_REQUEST)

        pickup.actual_date = now
        pickup.save()

        from .serializers import PickupDeliverySerializer
        return Response(PickupDeliverySerializer(pickup).data)


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from django.core.exceptions import PermissionDenied

from .models import Feedback, Order, User
from .serializers import FeedbackSerializer
from .permissions import IsStaffOrAdmin


class FeedbackView(APIView):
    
    # -----------------------------------------
    # GET
    # -----------------------------------------
    def get(self, request, feedback_id=None, order_id=None, user_id=None):
        # Get single feedback
        if feedback_id:
            feedback = get_object_or_404(Feedback, pk=feedback_id)
            serializer = FeedbackSerializer(feedback)
            return Response(serializer.data, status=status.HTTP_200_OK)

        # Get feedback by order
        if order_id:
            feedback = get_object_or_404(Feedback, order_id=order_id)
            serializer = FeedbackSerializer(feedback)
            return Response(serializer.data, status=status.HTTP_200_OK)

        # Get feedbacks by user
        if user_id:
            feedbacks = Feedback.objects.filter(user_id=user_id)
            serializer = FeedbackSerializer(feedbacks, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)

        # Get all feedbacks
        feedbacks = Feedback.objects.all()
        serializer = FeedbackSerializer(feedbacks, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    # -----------------------------------------
    # POST
    # -----------------------------------------
    def post(self, request, order_id=None):
        data = request.data
        user = request.user

        # force add order id in the payload
        data["order"] = order_id

        # Validate ratings between 1 and 5
        ratings = [
            data.get("rating"),
            data.get("service_quality", 5),
            data.get("delivery_time", 5),
            data.get("staff_behavior", 5),
        ]

        for rating in ratings:
            if rating < 1 or rating > 5:
                return Response(
                    {"detail": "All ratings must be between 1 and 5"},
                    status=status.HTTP_400_BAD_REQUEST
                )

        serializer = FeedbackSerializer(data=data)
        if serializer.is_valid():
            serializer.save(user=user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # -----------------------------------------
    # PUT
    # -----------------------------------------
    def put(self, request, feedback_id):
        feedback = get_object_or_404(Feedback, pk=feedback_id)
        user = request.user

        # Only owner or staff/admin can update
        if feedback.user != user and user.role not in ["staff", "admin"]:
            raise PermissionDenied("Not authorized to update this feedback")

        serializer = FeedbackSerializer(feedback, data=request.data, partial=True)
        if serializer.is_valid():
            # Restrict regular users from updating replies
            if user.role not in ["staff", "admin"] and "reply" in serializer.validated_data:
                serializer.validated_data.pop("reply")
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # -----------------------------------------
    # DELETE
    # -----------------------------------------
    def delete(self, request, feedback_id):
        feedback = get_object_or_404(Feedback, pk=feedback_id)
        user = request.user

        # Only owner can delete
        if feedback.user != user:
            raise PermissionDenied("Not authorized to delete this feedback")

        feedback.delete()
        return Response({"message": "Feedback deleted successfully"}, status=status.HTTP_204_NO_CONTENT)

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Count
from django.utils.dateparse import parse_date
from datetime import datetime, timedelta

from .models import Order  # make sure this path is correct


class DashboardView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):

        # -----------------------------
        # 1. Read filters from request
        # -----------------------------
        status_filter = request.GET.get("status", None)
        start_date = request.GET.get("start_date", None)
        end_date = request.GET.get("end_date", None)

        orders = Order.objects.all()

        # -----------------------------
        # 2. Apply STATUS filter
        # -----------------------------
        if status_filter:
            orders = orders.filter(status=status_filter)

        # -----------------------------
        # 3. Apply DATE filter
        # -----------------------------
        if start_date:
            start_date = parse_date(start_date)
            if start_date:
                orders = orders.filter(created_at__date__gte=start_date)

        if end_date:
            end_date = parse_date(end_date)
            if end_date:
                orders = orders.filter(created_at__date__lte=end_date)

        # -----------------------------
        # 4. Calculations
        # -----------------------------

        total_orders = orders.count()

        # order counts by status
        pending_orders = orders.filter(status="pending").count()
        confirmed_orders = orders.filter(status="confirmed").count()
        picked_up_orders = orders.filter(status="picked_up").count()
        ready_to_pick_orders = orders.filter(status="ready_to_pick").count()
        in_progress_orders = orders.filter(status="in_progress").count()
        completed_orders = orders.filter(status="completed").count()
        delivered_orders = orders.filter(status="delivered").count()
        cancelled_orders = orders.filter(status="cancelled").count()
        rejected_orders = orders.filter(status="rejected").count()

        # custom calculation example
        ready_to_pick_calculated = (
            confirmed_orders + in_progress_orders - picked_up_orders
        )
        if ready_to_pick_calculated < 0:
            ready_to_pick_calculated = 0

        today = datetime.now().date()
        today_orders = orders.filter(created_at__date=today).count()

        # -----------------------------
        # 5. Response
        # -----------------------------
        return Response({
            "total_orders": total_orders,
            "pending_orders": pending_orders,
            "confirmed_orders": confirmed_orders,
            "picked_up_orders": picked_up_orders,
            "ready_to_pick_orders": ready_to_pick_orders,
            "ready_to_pick_calculated": ready_to_pick_calculated,
            "completed_orders": completed_orders,
            "delivered_orders": delivered_orders,
            "cancelled_orders": cancelled_orders,
            "rejected_orders": rejected_orders,
            "today_orders": today_orders,
        })


from django.db.models import Count
from django.db.models.functions import TruncMonth
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Order


class MonthlyOrdersReportView(APIView):

    def get(self, request):
        queryset = (
            Order.objects
            .annotate(month=TruncMonth('created_at'))
            .values('month')
            .annotate(total_orders=Count('order_id'))
            .order_by('month')
        )

        data = [
            {
                "month": item["month"].strftime("%Y-%m"),
                "total_orders": item["total_orders"]
            }
            for item in queryset
        ]

        return Response({
            "status": True,
            "data": data
        })

class WebsiteOrderView(APIView):
    authentication_classes = []  # No auth
    permission_classes = []      # No permissions

    def post(self, request):
        try:
            print("🌐 Website Order:", request.data)

            # ----- GET OR CREATE USER -----
            user_id = request.data.get("user_id", None)
            user = None

            if user_id:
                try:
                    user = User.objects.get(user_id=user_id)
                except User.DoesNotExist:
                    user = None

            if not user:
                # Guest checkout: create a temporary user
                mobile_no = request.data.get("customer_mobile", f"guest_{random.randint(1000,9999)}")
                name = request.data.get("customer_name", "Guest")
                
                # Ensure mobile_no is unique
                while User.objects.filter(mobile_no=mobile_no).exists():
                    mobile_no = f"guest_{random.randint(1000,9999)}"

                user = User.objects.create(
                    name=name,
                    mobile_no=mobile_no,
                    role="customer"
                )

            # ----- CREATE ADDRESS -----
            raw_addr = request.data.get("delivery_address", "")

            address = Address.objects.create(
                user=user,
                address_line1=raw_addr,
                address_line2="",
                landmark="",
                city="Unknown",
                pincode=""
            )

            # ----- CREATE ORDER -----
            # Pick first active service (required field)
            service = Service.objects.first()
            if not service:
                return Response({"error": "No service found in the system"}, status=400)

            order = Order.objects.create(
                user=user,
                address=address,
                service=service,
                status="pending"
            )

            print("🆕 New Website Order:", order.order_id)

            # ----- CREATE ORDER ITEMS -----
            items = request.data.get("items", [])
            for item in items:
                service_item = Service.objects.get(id=item.get("service_id"))

                category, _ = ServiceCategory.objects.get_or_create(
                    name=item.get("category_name", ""),
                    service=service_item
                )

                product, _ = ServiceProduct.objects.get_or_create(
                    name=item.get("product_name", ""),
                    category=category,
                    defaults={"price": 0.0, "is_active": True}
                )

                OrderItem.objects.create(
                    order=order,
                    service=service_item,
                    category=category,
                    product=product,
                    quantity=item.get("quantity", 1)
                )

            order.refresh_from_db()

            return Response(
                {"message": "Order placed successfully", "order": OrderSerializer(order).data},
                status=201
            )

        except Exception as e:
            print("❌ Website Order Error:", e)
            return Response({"error": str(e)}, status=500)
