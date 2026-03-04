# Customer Account Portal Specification

## Smart Distribution E-Commerce Platform

**Document ID:** FED-CAP-033  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Frontend Development Team  
**Status:** Draft  

---

## Table of Contents

1. [Portal Overview](#1-portal-overview)
2. [Dashboard](#2-dashboard)
3. [Order Management](#3-order-management)
4. [Profile Management](#4-profile-management)

---

## 1. Portal Overview

### 1.1 URLs

```
/account                 # Dashboard
/account/orders          # Order history
/account/orders/{id}     # Order detail
/account/addresses       # Saved addresses
/account/profile         # Profile settings
/account/wishlist        # Saved items
/account/notifications   # Notification preferences
```

### 1.2 Layout

```
Account Portal
├── Sidebar Navigation
│   ├── Overview
│   ├── My Orders
│   ├── Addresses
│   ├── Wishlist
│   ├── Profile
│   └── Logout
└── Main Content Area
    └── Page-specific content
```

---

## 2. Dashboard

### 2.1 Dashboard Widgets

```typescript
interface DashboardData {
  stats: {
    totalOrders: number;
    pendingOrders: number;
    wishlistItems: number;
  };
  recentOrders: Order[];
  recommendedProducts: Product[];
}

function AccountDashboard() {
  const { user } = useAuth();
  const { data: dashboard } = useDashboardData();
  
  return (
    <div className="space-y-8">
      <h1 className="text-2xl font-bold">Welcome back, {user.name}!</h1>
      
      {/* Stats Cards */}
      <div className="grid grid-cols-3 gap-4">
        <StatCard 
          icon={Package} 
          label="Total Orders" 
          value={dashboard.stats.totalOrders} 
        />
        <StatCard 
          icon={Clock} 
          label="Pending" 
          value={dashboard.stats.pendingOrders} 
        />
        <StatCard 
          icon={Heart} 
          label="Wishlist" 
          value={dashboard.stats.wishlistItems} 
        />
      </div>
      
      {/* Recent Orders */}
      <section>
        <div className="flex justify-between items-center mb-4">
          <h2 className="text-lg font-semibold">Recent Orders</h2>
          <Link href="/account/orders" className="text-sm text-blue-600">
            View All
          </Link>
        </div>
        <OrderList orders={dashboard.recentOrders} />
      </section>
    </div>
  );
}
```

---

## 3. Order Management

### 3.1 Order List

```typescript
interface Order {
  id: string;
  orderNumber: string;
  date: Date;
  total: number;
  status: 'pending' | 'processing' | 'shipped' | 'delivered' | 'cancelled';
  items: OrderItem[];
  trackingNumber?: string;
}

function OrderList({ orders }: { orders: Order[] }) {
  return (
    <div className="space-y-4">
      {orders.map((order) => (
        <Card key={order.id}>
          <CardContent className="p-4">
            <div className="flex justify-between items-start">
              <div>
                <p className="font-semibold">{order.orderNumber}</p>
                <p className="text-sm text-gray-500">
                  {formatDate(order.date)}
                </p>
              </div>
              <Badge variant={getStatusVariant(order.status)}>
                {order.status}
              </Badge>
            </div>
            <div className="mt-4 flex justify-between items-center">
              <p className="font-medium">৳{order.total}</p>
              <Button variant="outline" size="sm" asChild>
                <Link href={`/account/orders/${order.id}`}>
                  View Details
                </Link>
              </Button>
            </div>
          </CardContent>
        </Card>
      ))}
    </div>
  );
}
```

### 3.2 Order Detail

```typescript
function OrderDetail({ order }: { order: Order }) {
  return (
    <div className="space-y-6">
      <div className="flex justify-between items-start">
        <div>
          <h1 className="text-2xl font-bold">{order.orderNumber}</h1>
          <p className="text-gray-500">Placed on {formatDate(order.date)}</p>
        </div>
        <OrderStatusBadge status={order.status} />
      </div>
      
      {/* Order Timeline */}
      <OrderTimeline status={order.status} />
      
      {/* Items */}
      <Card>
        <CardHeader>
          <CardTitle>Items</CardTitle>
        </CardHeader>
        <CardContent>
          {order.items.map((item) => (
            <OrderItemRow key={item.id} item={item} />
          ))}
        </CardContent>
      </Card>
      
      {/* Shipping & Payment */}
      <div className="grid grid-cols-2 gap-4">
        <Card>
          <CardHeader>
            <CardTitle>Shipping Address</CardTitle>
          </CardHeader>
          <CardContent>
            <AddressDisplay address={order.shippingAddress} />
          </CardContent>
        </Card>
        
        <Card>
          <CardHeader>
            <CardTitle>Payment</CardTitle>
          </CardHeader>
          <CardContent>
            <p>{order.paymentMethod}</p>
            <p className="text-gray-500">{order.paymentStatus}</p>
          </CardContent>
        </Card>
      </div>
      
      {/* Actions */}
      <div className="flex gap-4">
        {order.status === 'delivered' && (
          <Button variant="outline">Write Review</Button>
        )}
        {order.status === 'pending' && (
          <Button variant="destructive">Cancel Order</Button>
        )}
        <Button variant="outline">Reorder</Button>
      </div>
    </div>
  );
}
```

---

## 4. Profile Management

### 4.1 Profile Form

```typescript
interface ProfileFormData {
  name: string;
  email: string;
  phone: string;
  dateOfBirth?: Date;
  gender?: 'male' | 'female' | 'other';
}

function ProfileForm() {
  const { user, updateProfile } = useAuth();
  const form = useForm<ProfileFormData>({
    defaultValues: {
      name: user.name,
      email: user.email,
      phone: user.phone,
    },
  });
  
  const onSubmit = async (data: ProfileFormData) => {
    await updateProfile(data);
    toast.success('Profile updated successfully');
  };
  
  return (
    <form onSubmit={form.handleSubmit(onSubmit)} className="space-y-4">
      <Input
        label="Full Name"
        {...form.register('name')}
      />
      <Input
        label="Email"
        type="email"
        {...form.register('email')}
      />
      <Input
        label="Phone Number"
        {...form.register('phone')}
      />
      <Button type="submit">Save Changes</Button>
    </form>
  );
}
```

### 4.2 Address Management

```typescript
interface Address {
  id: string;
  label: string; // 'Home', 'Office', etc.
  fullName: string;
  phone: string;
  address: string;
  city: string;
  postalCode?: string;
  isDefault: boolean;
}

function AddressManager() {
  const { addresses, addAddress, updateAddress, deleteAddress } = useAddresses();
  
  return (
    <div className="space-y-4">
      <Button asChild>
        <Link href="/account/addresses/new">Add New Address</Link>
      </Button>
      
      {addresses.map((address) => (
        <Card key={address.id}>
          <CardContent className="p-4">
            <div className="flex justify-between">
              <div>
                <div className="flex items-center gap-2">
                  <span className="font-semibold">{address.label}</span>
                  {address.isDefault && (
                    <Badge variant="secondary">Default</Badge>
                  )}
                </div>
                <p className="mt-1">{address.fullName}</p>
                <p className="text-gray-500">{address.address}</p>
                <p className="text-gray-500">{address.city}</p>
              </div>
              <div className="flex gap-2">
                <Button variant="ghost" size="icon" asChild>
                  <Link href={`/account/addresses/${address.id}/edit`}>
                    <Edit className="h-4 w-4" />
                  </Link>
                </Button>
                <Button 
                  variant="ghost" 
                  size="icon"
                  onClick={() => deleteAddress(address.id)}
                >
                  <Trash className="h-4 w-4" />
                </Button>
              </div>
            </div>
          </CardContent>
        </Card>
      ))}
    </div>
  );
}
```
