from rest_framework import serializers
from .models import (
    User, Address, Service, ServiceCategory, ServiceProduct,
    Order, OrderItem, PickupDelivery, Feedback
)

# ----------------------------
# USER SERIALIZERS
# ----------------------------
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'
        extra_kwargs = {
            
            'name': {'required': False},
            'password': {'required': False, 'write_only': True},
        }



class CustomerSerializer(serializers.ModelSerializer):
    addresses = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = User
        fields = '__all__'
        read_only_fields = ['user_id', 'created_at', 'updated_at']
        extra_kwargs = {
            'password': {'required': False, 'write_only': True},
            'name': {'required': False},
          
        }

    def get_addresses(self, obj):
        return AddressSerializer(obj.addresses.all(), many=True).data


# class StaffSerializer(serializers.ModelSerializer):
#     addresses = serializers.SerializerMethodField(read_only=True)

#     class Meta:
#         model = User
#         fields = '__all__'
#         read_only_fields = ['user_id', 'created_at', 'updated_at']

#     def get_addresses(self, obj):
#         return AddressSerializer(obj.addresses.all(), many=True).data

class StaffSerializer(serializers.ModelSerializer):
    addresses = serializers.SerializerMethodField(read_only=True)
    picked_orders = serializers.SerializerMethodField()
    delivered_orders = serializers.SerializerMethodField()
    pickup_addresses = serializers.SerializerMethodField()
    delivery_addresses = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = "__all__"
        read_only_fields = ['user_id', 'created_at', 'updated_at']

    def get_picked_orders(self, obj):
        from laundryapp.models import Order
        orders = Order.objects.filter(picked_by=obj.name)
        return OrderSerializer(orders, many=True).data

    def get_delivered_orders(self, obj):
        from laundryapp.models import Order
        orders = Order.objects.filter(delivered_by=obj.name)
        return OrderSerializer(orders, many=True).data

    def get_pickup_addresses(self, obj):
        from laundryapp.models import Order
        orders = Order.objects.filter(picked_by=obj.name)
        return AddressSerializer([order.address for order in orders], many=True).data

    def get_delivery_addresses(self, obj):
        from laundryapp.models import Order
        orders = Order.objects.filter(delivered_by=obj.name)
        return AddressSerializer([order.address for order in orders], many=True).data
    def get_addresses(self, obj):
        return AddressSerializer(obj.addresses.all(), many=True).data

# ----------------------------
# ADDRESS SERIALIZER
# ----------------------------
class AddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = [
            "address_id",
            "address_line1",
            "address_line2",
            "landmark",
            "city",
            "pincode",
            "address_type", 
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["address_id", "created_at", "updated_at"]



class CustomerRegistrationSerializer(serializers.ModelSerializer):
    addresses = AddressSerializer(many=True, required=False)
    password = serializers.CharField(write_only=True, required=False)
    
    class Meta:
        model = User
        fields = ['user_id', 'name', 'email', 'mobile_no', 'password', 'addresses', 'role', 'status']  # Added user_id, role, status
    
    def create(self, validated_data):
        addresses_data = validated_data.pop('addresses', [])
        
        # Set default role and status
        validated_data.setdefault('role', 'customer')
        validated_data.setdefault('status', 'active')
        
        # Default email if not provided
        if not validated_data.get('email'):
            validated_data['email'] = f"{validated_data['mobile_no']}@customer.laundry.com"
        
        # Create user - this will automatically generate user_id
        user = User.objects.create_user(
            mobile_no=validated_data['mobile_no'],
            name=validated_data['name'],
            email=validated_data.get('email'),
            password=validated_data.get('password'),
            role=validated_data.get('role'),
            status=validated_data.get('status')
        )
        
        # Create addresses
        for address_data in addresses_data:
            Address.objects.create(
                user=user,
                **address_data
            )
        
        return user
# ----------------------------
# SERVICE, CATEGORY, PRODUCT SERIALIZERS
# ----------------------------
class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = '__all__'


class ServiceCategorySerializer(serializers.ModelSerializer):
    service = serializers.PrimaryKeyRelatedField(queryset=Service.objects.all(), write_only=True)
    service_detail = ServiceSerializer(source='service', read_only=True)

    class Meta:
        model = ServiceCategory
        fields = '__all__'


class ServiceProductSerializer(serializers.ModelSerializer):
    category = serializers.PrimaryKeyRelatedField(queryset=ServiceCategory.objects.all(), write_only=True)
    category_detail = ServiceCategorySerializer(source='category', read_only=True)

    class Meta:
        model = ServiceProduct
        fields = '__all__'


# ----------------------------
# ORDER ITEM SERIALIZER
# ----------------------------
class OrderItemSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    product_name = serializers.CharField(source='product.name', read_only=True)
    service = serializers.CharField(source='service.name', read_only=True)
    order_id = serializers.IntegerField(source='order.order_id', read_only=True)

    class Meta:
        model = OrderItem
        fields = [
            'order_item_id', 'order_id', 'category_name', 'product_name', 
            'quantity', 'service', 'status', 'created_at', 'updated_at'
        ]
# ----------------------------
# ORDER SERIALIZER
# ----------------------------
class OrderSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.name', read_only=True)
    user_mobile = serializers.CharField(source='user.mobile_no', read_only=True)
    address_details = AddressSerializer(source='address', read_only=True)
    service = serializers.CharField(source='service.name', read_only=True)
    
    # Include address fields from the related Address object
    address_line1 = serializers.CharField(source='address.address_line1', read_only=True)
    address_line2 = serializers.CharField(source='address.address_line2', read_only=True)
    city = serializers.CharField(source='address.city', read_only=True)
    landmark = serializers.CharField(source='address.landmark', read_only=True)
    pincode = serializers.CharField(source='address.pincode', read_only=True)
    
    # FIXED: Remove the source parameter since field name matches related_name
    items = OrderItemSerializer(many=True, read_only=True)
    # order_items = OrderItemSerializer(many=True, read_only=True, source='items')

    # Write-only fields for creation/updating via IDs
    user_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(), source='user', write_only=True, required=False
    )
    address_id = serializers.PrimaryKeyRelatedField(
        queryset=Address.objects.all(), source='address', write_only=True
    )
    service_id = serializers.PrimaryKeyRelatedField(
        queryset=Service.objects.all(), source='service', write_only=True
    )

    class Meta:
        model = Order
        fields = [
            'order_id', 'user_id', 'address_id','service', 'service_id','status',
            'address_line1', 'address_line2', 'city', 'landmark', 'pincode',
            'created_at', 'updated_at', 'created_by', 'updated_by',
            'picked_at', 'delivered_at', 'cancelled_at', 'picked_by', 
            'delivered_by', 'cancelled_by', 'cancel_reason',
            'user_name', 'user_mobile', 'address_details', 'items'
        ]
        read_only_fields = ['picked_at', 'Token_no', 'delivered_at', 'cancelled_at', 'picked_by', 
                          'delivered_by', 'cancelled_by', 'created_at', 'updated_at']
# ----------------------------
# PICKUP/DELIVERY SERIALIZER
# ----------------------------
class PickupDeliverySerializer(serializers.ModelSerializer):
    order = serializers.PrimaryKeyRelatedField(queryset=Order.objects.all(), write_only=True)
    order_detail = OrderSerializer(source='order', read_only=True)

    class Meta:
        model = PickupDelivery
        fields = '__all__'


# ----------------------------
# FEEDBACK SERIALIZER
# ----------------------------
class FeedbackSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    order = OrderSerializer(read_only=True)

    # Write-only IDs
    user_id = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), source='user', write_only=True)
    order_id = serializers.PrimaryKeyRelatedField(queryset=Order.objects.all(), source='order', write_only=True)

    class Meta:
        model = Feedback
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']
