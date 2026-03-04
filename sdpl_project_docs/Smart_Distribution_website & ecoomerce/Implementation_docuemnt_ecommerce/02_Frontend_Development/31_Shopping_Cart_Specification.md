# Shopping Cart Specification

## Smart Distribution E-Commerce Platform

**Document ID:** FED-SCS-031  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Frontend Development Team  
**Status:** Draft  

---

## Table of Contents

1. [Page Overview](#1-page-overview)
2. [Cart States](#2-cart-states)
3. [Component Structure](#3-component-structure)
4. [Cart Operations](#4-cart-operations)

---

## 1. Page Overview

### 1.1 Purpose

Review cart items, adjust quantities, apply discounts, and proceed to checkout.

### 1.2 URLs

```
/cart              # Full cart page
/cart/mini         # Mini cart drawer
```

---

## 2. Cart States

### 2.1 Empty Cart

```typescript
function EmptyCart() {
  return (
    <div className="text-center py-16">
      <ShoppingCart className="mx-auto h-16 w-16 text-gray-300" />
      <h2 className="mt-4 text-xl font-semibold">Your cart is empty</h2>
      <p className="mt-2 text-gray-500">Looks like you haven't added anything yet.</p>
      <Button className="mt-6" asChild>
        <Link href="/products">Start Shopping</Link>
      </Button>
    </div>
  );
}
```

### 2.2 Cart with Items

```typescript
interface CartItem {
  id: string;
  productId: string;
  name: string;
  brand: string;
  price: number;
  originalPrice?: number;
  quantity: number;
  image: string;
  variant?: {
    name: string;
    value: string;
  };
  stock: number;
}

interface CartSummary {
  subtotal: number;
  discount: number;
  shipping: number;
  total: number;
  itemCount: number;
}
```

---

## 3. Component Structure

### 3.1 Full Cart Page

```
Cart Page
├── Page Header
│   └── Title + Item Count
├── Cart Items List
│   └── Cart Item (each)
│       ├── Product Image
│       ├── Product Details
│       │   ├── Name
│       │   ├── Brand
│       │   ├── Variant
│       │   └── Unit Price
│       ├── Quantity Selector
│       ├── Item Total
│       └── Remove Button
├── Cart Summary (Desktop: sidebar, Mobile: bottom)
│   ├── Subtotal
│   ├── Discount Input
│   ├── Shipping (Free threshold)
│   └── Total
├── Action Buttons
│   ├── Continue Shopping
│   └── Checkout
└── Recently Viewed
```

### 3.2 Mini Cart (Drawer)

```typescript
function MiniCart({ isOpen, onClose }: MiniCartProps) {
  const { items, total } = useCartStore();
  
  return (
    <Sheet open={isOpen} onOpenChange={onClose}>
      <SheetContent className="w-full sm:max-w-lg">
        <SheetHeader>
          <SheetTitle>Shopping Cart ({items.length})</SheetTitle>
        </SheetHeader>
        
        <ScrollArea className="flex-1 my-4">
          {items.map((item) => (
            <MiniCartItem key={item.id} item={item} />
          ))}
        </ScrollArea>
        
        <div className="border-t pt-4">
          <div className="flex justify-between text-lg font-bold">
            <span>Total</span>
            <span>৳{total}</span>
          </div>
          <Button className="w-full mt-4" asChild>
            <Link href="/checkout">Checkout</Link>
          </Button>
        </div>
      </SheetContent>
    </Sheet>
  );
}
```

---

## 4. Cart Operations

### 4.1 Quantity Update

```typescript
function QuantitySelector({ 
  value, 
  max, 
  onChange 
}: QuantitySelectorProps) {
  return (
    <div className="flex items-center border rounded">
      <button 
        onClick={() => onChange(Math.max(1, value - 1))}
        disabled={value <= 1}
        className="px-3 py-1"
      >
        <Minus className="h-4 w-4" />
      </button>
      <span className="w-12 text-center">{value}</span>
      <button 
        onClick={() => onChange(Math.min(max, value + 1))}
        disabled={value >= max}
        className="px-3 py-1"
      >
        <Plus className="h-4 w-4" />
      </button>
    </div>
  );
}
```

### 4.2 Promo Code

```typescript
function PromoCodeInput() {
  const [code, setCode] = useState('');
  const { applyPromo, appliedPromo, removePromo } = useCartStore();
  
  const handleApply = async () => {
    await applyPromo(code);
    setCode('');
  };
  
  if (appliedPromo) {
    return (
      <div className="flex items-center justify-between bg-green-50 p-3 rounded">
        <span className="text-green-700">{appliedPromo.code} applied!</span>
        <button onClick={removePromo} className="text-sm text-gray-500">
          Remove
        </button>
      </div>
    );
  }
  
  return (
    <div className="flex gap-2">
      <Input
        placeholder="Enter promo code"
        value={code}
        onChange={(e) => setCode(e.target.value)}
      />
      <Button onClick={handleApply} disabled={!code}>
        Apply
      </Button>
    </div>
  );
}
```
