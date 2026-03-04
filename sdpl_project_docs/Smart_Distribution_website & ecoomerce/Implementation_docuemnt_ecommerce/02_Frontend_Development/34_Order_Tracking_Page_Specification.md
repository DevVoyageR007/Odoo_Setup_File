# Order Tracking Page Specification

## Smart Distribution E-Commerce Platform

**Document ID:** FED-OTP-034  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Frontend Development Team  
**Status:** Draft  

---

## Table of Contents

1. [Page Overview](#1-page-overview)
2. [Tracking Interface](#2-tracking-interface)
3. [Order Timeline](#3-order-timeline)
4. [Integration](#4-integration)

---

## 1. Page Overview

### 1.1 Purpose

Allow customers to track their order status and delivery progress in real-time.

### 1.2 URLs

```
/account/orders/{id}/track    # From account
/track?order={orderNumber}    # Public tracking (guest)
```

---

## 2. Tracking Interface

### 2.1 Order Status Display

```typescript
interface TrackingInfo {
  orderNumber: string;
  status: OrderStatus;
  estimatedDelivery: Date;
  currentLocation?: string;
  trackingNumber?: string;
  carrier?: string;
  events: TrackingEvent[];
}

interface TrackingEvent {
  id: string;
  status: string;
  location: string;
  timestamp: Date;
  description: string;
  completed: boolean;
}

const trackingStatuses = [
  { key: 'confirmed', label: 'Order Confirmed', icon: CheckCircle },
  { key: 'processing', label: 'Processing', icon: Package },
  { key: 'shipped', label: 'Shipped', icon: Truck },
  { key: 'out_for_delivery', label: 'Out for Delivery', icon: MapPin },
  { key: 'delivered', label: 'Delivered', icon: Home },
];
```

### 2.2 Public Tracking Form

```typescript
function PublicTrackingPage() {
  const [orderNumber, setOrderNumber] = useState('');
  const [phone, setPhone] = useState('');
  const [trackingInfo, setTrackingInfo] = useState<TrackingInfo | null>(null);
  
  const handleTrack = async (e: FormEvent) => {
    e.preventDefault();
    const info = await trackOrder(orderNumber, phone);
    setTrackingInfo(info);
  };
  
  return (
    <div className="max-w-2xl mx-auto py-12">
      <h1 className="text-2xl font-bold text-center">Track Your Order</h1>
      
      <form onSubmit={handleTrack} className="mt-8 space-y-4">
        <Input
          label="Order Number"
          placeholder="e.g., SD-2026-001234"
          value={orderNumber}
          onChange={(e) => setOrderNumber(e.target.value)}
        />
        <Input
          label="Phone Number"
          placeholder="01XXXXXXXXX"
          value={phone}
          onChange={(e) => setPhone(e.target.value)}
        />
        <Button type="submit" className="w-full">
          Track Order
        </Button>
      </form>
      
      {trackingInfo && <TrackingResult info={trackingInfo} />}
    </div>
  );
}
```

---

## 3. Order Timeline

### 3.1 Visual Timeline

```typescript
function OrderTimeline({ events, currentStatus }: OrderTimelineProps) {
  const currentIndex = trackingStatuses.findIndex(s => s.key === currentStatus);
  
  return (
    <div className="relative">
      {/* Progress Line */}
      <div className="absolute left-6 top-0 bottom-0 w-0.5 bg-gray-200">
        <div 
          className="absolute top-0 left-0 w-full bg-green-500 transition-all"
          style={{ height: `${(currentIndex / (trackingStatuses.length - 1)) * 100}%` }}
        />
      </div>
      
      {/* Status Steps */}
      <div className="space-y-8">
        {trackingStatuses.map((status, index) => {
          const isCompleted = index <= currentIndex;
          const isCurrent = index === currentIndex;
          const event = events.find(e => e.status === status.key);
          
          return (
            <div key={status.key} className="relative flex items-start gap-4">
              {/* Status Icon */}
              <div className={cn(
                "relative z-10 w-12 h-12 rounded-full flex items-center justify-center",
                isCompleted ? "bg-green-500 text-white" : "bg-gray-200 text-gray-400"
              )}>
                <status.icon className="w-6 h-6" />
              </div>
              
              {/* Status Content */}
              <div className="flex-1 pt-2">
                <p className={cn(
                  "font-semibold",
                  isCompleted ? "text-gray-900" : "text-gray-400"
                )}>
                  {status.label}
                </p>
                
                {event && (
                  <>
                    <p className="text-sm text-gray-600 mt-1">
                      {event.description}
                    </p>
                    <p className="text-sm text-gray-400 mt-1">
                      {formatDateTime(event.timestamp)}
                    </p>
                    {event.location && (
                      <p className="text-sm text-gray-500 mt-1">
                        <MapPin className="inline w-4 h-4 mr-1" />
                        {event.location}
                      </p>
                    )}
                  </>
                )}
                
                {isCurrent && !event && (
                  <p className="text-sm text-blue-600 mt-1">
                    In progress...
                  </p>
                )}
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
```

### 3.2 Mobile Timeline

```typescript
function MobileOrderTimeline({ events, currentStatus }: OrderTimelineProps) {
  return (
    <div className="space-y-6">
      {events.map((event, index) => (
        <div key={event.id} className="flex gap-4">
          <div className="flex flex-col items-center">
            <div className="w-3 h-3 rounded-full bg-green-500" />
            {index < events.length - 1 && (
              <div className="w-0.5 flex-1 bg-green-500 mt-2" />
            )}
          </div>
          <div className="flex-1 pb-6">
            <p className="font-medium">{event.description}</p>
            <p className="text-sm text-gray-500">
              {formatDateTime(event.timestamp)}
            </p>
            {event.location && (
              <p className="text-sm text-gray-400">{event.location}</p>
            )}
          </div>
        </div>
      ))}
    </div>
  );
}
```

---

## 4. Integration

### 4.1 Courier Integration

```typescript
// Pathao API integration
async function getPathaoTracking(trackingNumber: string) {
  const response = await fetch(`/api/tracking/pathao/${trackingNumber}`);
  return response.json();
}

// Redx API integration
async function getRedxTracking(trackingNumber: string) {
  const response = await fetch(`/api/tracking/redx/${trackingNumber}`);
  return response.json();
}

// Unified tracking interface
async function getTrackingInfo(orderId: string): Promise<TrackingInfo> {
  const order = await getOrder(orderId);
  
  if (!order.trackingNumber) {
    return {
      orderNumber: order.orderNumber,
      status: order.status,
      estimatedDelivery: order.estimatedDelivery,
      events: generateEventsFromStatus(order.status),
    };
  }
  
  // Fetch from courier API
  const courierTracking = order.carrier === 'pathao'
    ? await getPathaoTracking(order.trackingNumber)
    : await getRedxTracking(order.trackingNumber);
  
  return mapCourierToTrackingInfo(courierTracking, order);
}
```

### 4.2 Real-time Updates

```typescript
function useRealtimeTracking(orderId: string) {
  const [trackingInfo, setTrackingInfo] = useState<TrackingInfo | null>(null);
  
  useEffect(() => {
    // Initial fetch
    getTrackingInfo(orderId).then(setTrackingInfo);
    
    // WebSocket for real-time updates
    const ws = new WebSocket(`wss://api.smartdistributionbd.com/ws/tracking/${orderId}`);
    
    ws.onmessage = (event) => {
      const update = JSON.parse(event.data);
      setTrackingInfo(update);
    };
    
    // Poll as fallback
    const interval = setInterval(() => {
      getTrackingInfo(orderId).then(setTrackingInfo);
    }, 60000); // Every minute
    
    return () => {
      ws.close();
      clearInterval(interval);
    };
  }, [orderId]);
  
  return trackingInfo;
}
```
