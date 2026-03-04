# Checkout Flow Specification

## Smart Distribution E-Commerce Platform

**Document ID:** FED-CFS-032  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Frontend Development Team  
**Status:** Draft  

---

## Table of Contents

1. [Flow Overview](#1-flow-overview)
2. [Checkout Steps](#2-checkout-steps)
3. [Payment Integration](#3-payment-integration)
4. [Order Confirmation](#4-order-confirmation)

---

## 1. Flow Overview

### 1.1 Checkout Steps

```
Checkout Flow
├── Step 1: Shipping Information
│   ├── Address form
│   ├── Delivery options
│   └── Saved addresses
├── Step 2: Payment Method
│   ├── bKash
│   ├── Nagad
│   ├── Card (SSLCommerz)
│   └── Cash on Delivery
├── Step 3: Review Order
│   ├── Item summary
│   ├── Address confirmation
│   ├── Payment confirmation
│   └── Final total
└── Step 4: Order Confirmation
    ├── Order ID
    ├── Success message
    └── Continue shopping
```

### 1.2 URL Structure

```
/checkout              # Shipping step (default)
/checkout/payment      # Payment step
/checkout/review       # Review step
/checkout/success      # Confirmation
```

---

## 2. Checkout Steps

### 2.1 Shipping Information

```typescript
interface ShippingFormData {
  fullName: string;
  phone: string;
  address: string;
  city: string;
  postalCode?: string;
  deliveryInstructions?: string;
  saveAddress: boolean;
}

const cities = [
  'Dhaka',
  'Chittagong',
  'Sylhet',
  'Khulna',
  'Rajshahi',
  'Barisal',
  'Rangpur',
  'Mymensingh',
];
```

### 2.2 Payment Methods

```typescript
interface PaymentMethod {
  id: string;
  name: string;
  type: 'wallet' | 'card' | 'cod';
  icon: string;
  enabled: boolean;
}

const paymentMethods: PaymentMethod[] = [
  { id: 'bkash', name: 'bKash', type: 'wallet', icon: '/icons/bkash.svg', enabled: true },
  { id: 'nagad', name: 'Nagad', type: 'wallet', icon: '/icons/nagad.svg', enabled: true },
  { id: 'card', name: 'Credit/Debit Card', type: 'card', icon: '/icons/card.svg', enabled: true },
  { id: 'cod', name: 'Cash on Delivery', type: 'cod', icon: '/icons/cod.svg', enabled: true },
];
```

---

## 3. Payment Integration

### 3.1 bKash Integration

```typescript
// bKash payment flow
async function processBkashPayment(orderId: string, amount: number) {
  // 1. Create payment
  const payment = await fetch('/api/payments/bkash/create', {
    method: 'POST',
    body: JSON.stringify({ orderId, amount }),
  });
  
  // 2. Execute payment
  const result = await fetch('/api/payments/bkash/execute', {
    method: 'POST',
    body: JSON.stringify({ paymentID: payment.id }),
  });
  
  return result;
}
```

### 3.2 SSLCommerz Integration

```typescript
async function processCardPayment(orderId: string, amount: number) {
  const response = await fetch('/api/payments/sslcommerz/initiate', {
    method: 'POST',
    body: JSON.stringify({
      orderId,
      amount,
      currency: 'BDT',
      success_url: `/checkout/success?order=${orderId}`,
      fail_url: `/checkout/fail?order=${orderId}`,
      cancel_url: `/checkout/cancel?order=${orderId}`,
    }),
  });
  
  // Redirect to SSLCommerz gateway
  window.location.href = response.GatewayPageURL;
}
```

---

## 4. Order Confirmation

### 4.1 Success Page

```typescript
interface OrderConfirmationData {
  orderId: string;
  orderNumber: string;
  total: number;
  items: CartItem[];
  shippingAddress: Address;
  paymentMethod: PaymentMethod;
  estimatedDelivery: Date;
}

export default function OrderSuccessPage({ 
  searchParams 
}: { 
  searchParams: { order: string } 
}) {
  const order = useOrder(searchParams.order);
  
  return (
    <div className="max-w-2xl mx-auto text-center py-12">
      <CheckCircle className="mx-auto h-16 w-16 text-green-500" />
      <h1 className="mt-4 text-2xl font-bold">Order Confirmed!</h1>
      <p className="mt-2 text-gray-600">
        Thank you for your order. Your order number is:
      </p>
      <p className="mt-2 text-xl font-mono font-bold">{order.orderNumber}</p>
      
      <div className="mt-8 bg-gray-50 p-6 rounded-lg text-left">
        <h2 className="font-semibold mb-4">Order Summary</h2>
        <OrderSummary items={order.items} total={order.total} />
        
        <h2 className="font-semibold mt-6 mb-4">Delivery Information</h2>
        <DeliveryInfo address={order.shippingAddress} 
                     estimatedDelivery={order.estimatedDelivery} />
      </div>
      
      <div className="mt-8 flex gap-4 justify-center">
        <Button variant="outline" asChild>
          <Link href="/account/orders">View Orders</Link>
        </Button>
        <Button asChild>
          <Link href="/products">Continue Shopping</Link>
        </Button>
      </div>
    </div>
  );
}
```

### 4.2 Order Email

```typescript
// Trigger order confirmation email
async function sendOrderConfirmation(orderId: string) {
  await fetch('/api/emails/order-confirmation', {
    method: 'POST',
    body: JSON.stringify({ orderId }),
  });
}
```
