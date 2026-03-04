# React Best Practices Guide

## Smart Distribution E-Commerce Platform

**Document ID:** FED-RBP-023  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Frontend Development Team  
**Status:** Draft  

---

## Table of Contents

1. [Component Design](#1-component-design)
2. [Hooks Usage](#2-hooks-usage)
3. [Performance Optimization](#3-performance-optimization)
4. [State Management](#4-state-management)

---

## 1. Component Design

### 1.1 Single Responsibility

```typescript
// ❌ Bad - Multiple responsibilities
function ProductPage() {
  const [products, setProducts] = useState([]);
  const [cart, setCart] = useState([]);
  const [user, setUser] = useState(null);
  
  // Fetch products
  useEffect(() => {
    fetchProducts().then(setProducts);
  }, []);
  
  // Fetch cart
  useEffect(() => {
    fetchCart().then(setCart);
  }, []);
  
  // Fetch user
  useEffect(() => {
    fetchUser().then(setUser);
  }, []);
  
  // Render everything...
}

// ✅ Good - Separated concerns
function ProductPage() {
  return (
    <ProductProvider>
      <CartProvider>
        <UserProvider>
          <ProductList />
          <CartSummary />
          <UserProfile />
        </UserProvider>
      </CartProvider>
    </ProductProvider>
  );
}
```

### 1.2 Props Interface

```typescript
// Define clear props interface
interface ProductCardProps {
  product: Product;
  onAddToCart?: (product: Product) => void;
  variant?: 'default' | 'compact';
}

// Use destructuring
export function ProductCard({ 
  product, 
  onAddToCart,
  variant = 'default' 
}: ProductCardProps) {
  return (
    <div className={variant === 'compact' ? 'compact' : 'default'}>
      <h3>{product.name}</h3>
      <button onClick={() => onAddToCart?.(product)}>
        Add to Cart
      </button>
    </div>
  );
}
```

---

## 2. Hooks Usage

### 2.1 useEffect Best Practices

```typescript
// ✅ Dependency array includes all dependencies
useEffect(() => {
  fetchProducts(category, page);
}, [category, page]);

// ✅ Cleanup function
useEffect(() => {
  const subscription = subscribeToUpdates();
  return () => subscription.unsubscribe();
}, []);

// ✅ Multiple effects for different concerns
useEffect(() => {
  // Handle product loading
}, [productId]);

useEffect(() => {
  // Handle analytics
}, [page]);
```

### 2.2 Custom Hooks

```typescript
// Extract reusable logic into custom hooks
function useProducts(filters: ProductFilters) {
  const [products, setProducts] = useState<Product[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<Error | null>(null);
  
  useEffect(() => {
    setLoading(true);
    fetchProducts(filters)
      .then(setProducts)
      .catch(setError)
      .finally(() => setLoading(false));
  }, [filters]);
  
  return { products, loading, error };
}

// Usage
function ProductList() {
  const { products, loading, error } = useProducts({ category: 'all' });
  
  if (loading) return <Loading />;
  if (error) return <Error error={error} />;
  
  return <>{products.map(p => <ProductCard key={p.id} product={p} />)}</>;
}
```

### 2.3 useMemo and useCallback

```typescript
// ✅ useMemo for expensive calculations
const totalPrice = useMemo(() => {
  return items.reduce((sum, item) => sum + item.price * item.quantity, 0);
}, [items]);

// ✅ useCallback for function props
const handleAddToCart = useCallback((product: Product) => {
  addToCart(product);
  showToast(`${product.name} added to cart`);
}, [addToCart]);

// ❌ Don't overuse - simple calculations don't need memoization
const doubleCount = useMemo(() => count * 2, [count]); // Overkill
const doubleCount = count * 2; // Better
```

---

## 3. Performance Optimization

### 3.1 React.memo

```typescript
// Memoize expensive components
const ProductCard = React.memo(function ProductCard({ 
  product, 
  onAddToCart 
}: ProductCardProps) {
  return (
    <div>
      <img src={product.image} alt={product.name} />
      <h3>{product.name}</h3>
      <button onClick={() => onAddToCart(product)}>Add to Cart</button>
    </div>
  );
});

// Custom comparison function
const ProductCard = React.memo(
  function ProductCard({ product, onAddToCart }) {
    // ...
  },
  (prevProps, nextProps) => {
    return prevProps.product.id === nextProps.product.id;
  }
);
```

### 3.2 Code Splitting

```typescript
// Dynamic imports for route-based splitting
const ProductPage = dynamic(() => import('./product-page'), {
  loading: () => <ProductSkeleton />,
});

// Component-level splitting
const ProductReviews = dynamic(
  () => import('./product-reviews'),
  { ssr: false }
);
```

### 3.3 Virtualization

```typescript
// Use virtualization for long lists
import { VirtualList } from 'react-window';

function ProductList({ products }: { products: Product[] }) {
  return (
    <VirtualList
      height={600}
      itemCount={products.length}
      itemSize={200}
      width="100%"
    >
      {({ index, style }) => (
        <div style={style}>
          <ProductCard product={products[index]} />
        </div>
      )}
    </VirtualList>
  );
}
```

---

## 4. State Management

### 4.1 Local vs Global State

```typescript
// Local state - useState
function Counter() {
  const [count, setCount] = useState(0);
  return <button onClick={() => setCount(c => c + 1)}>{count}</button>;
}

// Global state - Zustand
const useCartStore = create<CartState>((set) => ({
  items: [],
  addItem: (item) => set((state) => ({ 
    items: [...state.items, item] 
  })),
}));

// Server state - React Query
const { data: products } = useQuery({
  queryKey: ['products'],
  queryFn: fetchProducts,
});
```

### 4.2 State Colocation

```typescript
// Keep state as close to where it's used as possible

// ❌ Global state for everything
const globalStore = create(() => ({
  searchQuery: '',
  filterCategory: '',
  sortOrder: '',
  // ... all state here
}));

// ✅ Colocated state
function ProductFilter() {
  const [searchQuery, setSearchQuery] = useState('');
  const [category, setCategory] = useState('');
  
  return (
    <div>
      <SearchInput value={searchQuery} onChange={setSearchQuery} />
      <CategorySelect value={category} onChange={setCategory} />
    </div>
  );
}
```

### 4.3 Immutable Updates

```typescript
// ✅ Immutable state updates
const [items, setItems] = useState<Item[]>([]);

// Add item
setItems(prev => [...prev, newItem]);

// Remove item
setItems(prev => prev.filter(item => item.id !== id));

// Update item
setItems(prev => prev.map(item => 
  item.id === id ? { ...item, quantity: item.quantity + 1 } : item
));

// Using Immer with Zustand
const useStore = create((set) => ({
  items: [],
  updateItem: (id, updates) => 
    set(produce((draft) => {
      const item = draft.items.find(i => i.id === id);
      if (item) Object.assign(item, updates);
    })),
}));
```
