# TypeScript Coding Standards

## Smart Distribution E-Commerce Platform

**Document ID:** FED-TCS-022  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Frontend Development Team  
**Status:** Draft  

---

## Table of Contents

1. [Configuration](#1-configuration)
2. [Type Definitions](#2-type-definitions)
3. [Coding Patterns](#3-coding-patterns)
4. [Best Practices](#4-best-practices)

---

## 1. Configuration

### 1.1 tsconfig.json

```json
{
  "compilerOptions": {
    "lib": ["dom", "dom.iterable", "esnext"],
    "allowJs": true,
    "skipLibCheck": true,
    "strict": true,
    "noEmit": true,
    "esModuleInterop": true,
    "module": "esnext",
    "moduleResolution": "bundler",
    "resolveJsonModule": true,
    "isolatedModules": true,
    "jsx": "preserve",
    "incremental": true,
    "plugins": [{ "name": "next" }],
    "paths": {
      "@/*": ["./src/*"]
    }
  },
  "include": ["next-env.d.ts", "**/*.ts", "**/*.tsx", ".next/types/**/*.ts"],
  "exclude": ["node_modules"]
}
```

---

## 2. Type Definitions

### 2.1 Interface vs Type

```typescript
// Use interface for object shapes
interface User {
  id: string;
  name: string;
  email: string;
}

// Use type for unions
type Status = 'pending' | 'processing' | 'completed';
type UserOrId = User | string;

// Interface extension
interface Customer extends User {
  orders: Order[];
}
```

### 2.2 Props Interfaces

```typescript
interface ButtonProps {
  variant?: 'primary' | 'secondary' | 'ghost';
  size?: 'sm' | 'md' | 'lg';
  isLoading?: boolean;
  children: React.ReactNode;
  onClick?: () => void;
  className?: string;
}

export function Button({ 
  variant = 'primary',
  size = 'md',
  isLoading = false,
  children,
  onClick,
  className
}: ButtonProps) {
  return (
    <button className={className} onClick={onClick}>
      {isLoading ? 'Loading...' : children}
    </button>
  );
}
```

---

## 3. Coding Patterns

### 3.1 Generic Components

```typescript
interface ListProps<T> {
  items: T[];
  keyExtractor: (item: T) => string;
  renderItem: (item: T) => React.ReactNode;
}

export function List<T>({ items, keyExtractor, renderItem }: ListProps<T>) {
  return (
    <ul>
      {items.map((item) => (
        <li key={keyExtractor(item)}>{renderItem(item)}</li>
      ))}
    </ul>
  );
}
```

### 3.2 Type Guards

```typescript
function isProduct(item: Product | Category): item is Product {
  return 'price' in item;
}

function isError(response: ApiResponse): response is ApiError {
  return response.success === false;
}
```

---

## 4. Best Practices

### 4.1 Avoid `any`

```typescript
// Bad
function processData(data: any) {
  return data.value;
}

// Good
function processData(data: { value: number }) {
  return data.value;
}
```

### 4.2 Use const assertions

```typescript
// Mutable
const config = {
  apiUrl: 'https://api.example.com',
  timeout: 5000,
};

// Immutable
const config = {
  apiUrl: 'https://api.example.com',
  timeout: 5000,
} as const;
```

### 4.3 Null Safety

```typescript
// Safe with optional chaining
function getUserName(user: User | null) {
  return user?.name ?? 'Anonymous';
}

// Safe with type guard
function getUserName(user: User | null) {
  if (!user) return 'Anonymous';
  return user.name;
}
```
