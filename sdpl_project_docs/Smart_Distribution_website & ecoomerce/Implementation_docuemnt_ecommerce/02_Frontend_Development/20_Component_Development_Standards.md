# Component Development Standards

## Smart Distribution E-Commerce Platform

**Document ID:** FED-CDS-020  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Frontend Development Team  
**Status:** Draft  

---

## Table of Contents

1. [Component Structure](#1-component-structure)
2. [Naming Conventions](#2-naming-conventions)
3. [TypeScript Standards](#3-typescript-standards)
4. [Styling Standards](#4-styling-standards)
5. [Testing Standards](#5-testing-standards)

---

## 1. Component Structure

### 1.1 File Organization

```typescript
// 1. Imports (grouped: external → internal → types)
import React from 'react';
import { cn } from '@/lib/utils';
import type { Product } from '@/types/product';

// 2. Types/Interfaces
interface ProductCardProps {
  product: Product;
  variant?: 'default' | 'compact' | 'featured';
  onAddToCart?: (product: Product) => void;
}

// 3. Component Definition
export function ProductCard({ 
  product, 
  variant = 'default',
  onAddToCart 
}: ProductCardProps) {
  // 4. Hooks
  const [isHovered, setIsHovered] = React.useState(false);
  
  // 5. Event Handlers
  const handleAddToCart = () => {
    onAddToCart?.(product);
  };

  // 6. Render
  return (
    <div 
      className={cn(
        'product-card',
        variant === 'compact' && 'product-card--compact'
      )}
      onMouseEnter={() => setIsHovered(true)}
      onMouseLeave={() => setIsHovered(false)}
    >
      {/* JSX */}
    </div>
  );
}

// 7. Sub-components (if any)
ProductCard.Image = ProductCardImage;
ProductCard.Content = ProductCardContent;
```

### 1.2 Component Categories

```
components/
├── ui/                    # shadcn/ui components
│   ├── button.tsx
│   ├── card.tsx
│   └── input.tsx
├── layout/               # Layout components
│   ├── header.tsx
│   ├── footer.tsx
│   └── sidebar.tsx
├── shared/               # Shared components
│   ├── loading.tsx
│   ├── error-boundary.tsx
│   └── empty-state.tsx
└── features/             # Feature components
    ├── products/
    ├── cart/
    └── checkout/
```

---

## 2. Naming Conventions

### 2.1 Component Naming

| Type | Convention | Example |
|------|------------|---------|
| Components | PascalCase | `ProductCard.tsx` |
| Hooks | camelCase with `use` prefix | `useCart.ts` |
| Utils | camelCase | `formatPrice.ts` |
| Constants | UPPER_SNAKE_CASE | `API_BASE_URL` |
| Types/Interfaces | PascalCase | `Product.ts` |

### 2.2 File Naming

```
Component files: PascalCase.tsx
Hook files: camelCase.ts
Utility files: camelCase.ts
Test files: ComponentName.test.tsx
Style files: ComponentName.module.css
```

---

## 3. TypeScript Standards

### 3.1 Props Interface

```typescript
// Define explicit props interface
interface ButtonProps {
  variant?: 'primary' | 'secondary' | 'ghost';
  size?: 'sm' | 'md' | 'lg';
  isLoading?: boolean;
  children: React.ReactNode;
  onClick?: () => void;
}

// Use type for unions
type ButtonVariant = 'primary' | 'secondary' | 'ghost';
type ButtonSize = 'sm' | 'md' | 'lg';

// Export component with forwardRef when needed
export const Button = React.forwardRef<HTMLButtonElement, ButtonProps>(
  ({ variant = 'primary', size = 'md', ...props }, ref) => {
    return <button ref={ref} {...props} />;
  }
);
Button.displayName = 'Button';
```

### 3.2 Type Safety

```typescript
// Use strict types
function calculateTotal(items: CartItem[]): number {
  return items.reduce((sum, item) => sum + item.price * item.quantity, 0);
}

// Avoid `any`
// ❌ Bad
function processData(data: any) { }

// ✅ Good
function processData(data: ProductData) { }

// Use generics for reusable components
interface ListProps<T> {
  items: T[];
  renderItem: (item: T) => React.ReactNode;
}

export function List<T>({ items, renderItem }: ListProps<T>) {
  return <>{items.map(renderItem)}</>;
}
```

---

## 4. Styling Standards

### 4.1 Tailwind CSS Usage

```typescript
// Use cn() utility for conditional classes
import { cn } from '@/lib/utils';

// ❌ Bad - string concatenation
<div className={`btn ${isActive ? 'btn-active' : ''}`} />

// ✅ Good - cn() utility
<div className={cn(
  'btn',
  isActive && 'btn-active'
)} />

// Extract common patterns
const buttonVariants = cva(
  'inline-flex items-center justify-center',
  {
    variants: {
      variant: {
        primary: 'bg-blue-600 text-white',
        secondary: 'bg-gray-200 text-gray-800',
      },
      size: {
        sm: 'h-8 px-3 text-sm',
        md: 'h-10 px-4 text-base',
      },
    },
  }
);
```

### 4.2 CSS Organization

```css
/* Component styles */
.component {
  /* Layout */
  display: flex;
  gap: 1rem;
  
  /* Box Model */
  padding: 1rem;
  border: 1px solid;
  border-radius: 0.5rem;
  
  /* Visual */
  background: white;
  box-shadow: 0 1px 3px rgba(0,0,0,0.1);
  
  /* Typography */
  font-size: 1rem;
  line-height: 1.5;
  
  /* Interactive */
  cursor: pointer;
  transition: all 0.2s;
}
```

---

## 5. Testing Standards

### 5.1 Test Structure

```typescript
// __tests__/components/ProductCard.test.tsx
import { render, screen, fireEvent } from '@testing-library/react';
import { ProductCard } from '@/components/products/product-card';

describe('ProductCard', () => {
  const mockProduct = {
    id: '1',
    name: 'Test Product',
    price: 100,
    image: '/test.jpg',
  };

  it('renders product information', () => {
    render(<ProductCard product={mockProduct} />);
    
    expect(screen.getByText('Test Product')).toBeInTheDocument();
    expect(screen.getByText('৳100')).toBeInTheDocument();
  });

  it('calls onAddToCart when button clicked', () => {
    const handleAddToCart = jest.fn();
    render(
      <ProductCard 
        product={mockProduct} 
        onAddToCart={handleAddToCart}
      />
    );
    
    fireEvent.click(screen.getByText('Add to Cart'));
    expect(handleAddToCart).toHaveBeenCalledWith(mockProduct);
  });

  it('shows loading state', () => {
    render(<ProductCard product={mockProduct} isLoading />);
    
    expect(screen.getByTestId('loading-spinner')).toBeInTheDocument();
  });
});
```

### 5.2 Testing Best Practices

```
Testing Guidelines
├── Use data-testid for selecting elements
├── Test user interactions, not implementation
├── Mock external dependencies
├── Test accessibility (aria labels, roles)
├── Test responsive behavior
└── Maintain >80% code coverage
```
