# SEO Implementation Guide

## Smart Distribution E-Commerce Platform

**Document ID:** FED-SIG-027  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Frontend Development Team  
**Status:** Draft  

---

## Table of Contents

1. [SEO Strategy](#1-seo-strategy)
2. [Technical SEO](#2-technical-seo)
3. [Content SEO](#3-content-seo)
4. [Structured Data](#4-structured-data)

---

## 1. SEO Strategy

### 1.1 Target Keywords

| Category | Keywords |
|----------|----------|
| Brand | Smart Distribution, Smart Distribution Bangladesh |
| Products | Nannys diapers, SmartCare wipes, Ermani air freshener |
| Categories | Baby care products Bangladesh, Household products online |
| Location | Buy diapers online Dhaka, FMCG products Bangladesh |

### 1.2 SEO Goals

- Increase organic traffic by 150% in 6 months
- Rank top 3 for target keywords
- Achieve 95%+ index coverage
- Maintain <3s page load time

---

## 2. Technical SEO

### 2.1 Meta Tags

```typescript
// app/layout.tsx
import type { Metadata } from 'next';

export const metadata: Metadata = {
  metadataBase: new URL('https://smartdistributionbd.com'),
  title: {
    template: '%s | Smart Distribution',
    default: 'Smart Distribution - Premium FMCG Products in Bangladesh',
  },
  description: 'Your trusted source for premium baby care, household, and food products in Bangladesh. Shop Nannys, SmartCare, and more.',
  keywords: ['FMCG', 'baby care', 'household products', 'Bangladesh'],
  authors: [{ name: 'Smart Distribution' }],
  openGraph: {
    type: 'website',
    locale: 'en_BD',
    siteName: 'Smart Distribution',
  },
  twitter: {
    card: 'summary_large_image',
    site: '@smartdistribution',
  },
  robots: {
    index: true,
    follow: true,
    googleBot: {
      index: true,
      follow: true,
      'max-video-preview': -1,
      'max-image-preview': 'large',
      'max-snippet': -1,
    },
  },
};
```

### 2.2 Dynamic Meta Tags

```typescript
// app/products/[slug]/page.tsx
export async function generateMetadata({ params }): Promise<Metadata> {
  const product = await getProduct(params.slug);
  
  return {
    title: `${product.name} | Smart Distribution`,
    description: product.description.slice(0, 160),
    openGraph: {
      title: product.name,
      description: product.description,
      images: [{ url: product.image }],
      type: 'product',
    },
    alternates: {
      canonical: `/products/${params.slug}`,
    },
  };
}
```

### 2.3 Robots.txt

```
# public/robots.txt
User-agent: *
Allow: /

# Disallow admin routes
Disallow: /admin/
Disallow: /api/
Disallow: /account/

# Sitemap
Sitemap: https://smartdistributionbd.com/sitemap.xml
```

### 2.4 Sitemap

```typescript
// app/sitemap.ts
import { MetadataRoute } from 'next';

export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
  const products = await getAllProducts();
  const categories = await getAllCategories();
  
  const productUrls = products.map((product) => ({
    url: `https://smartdistributionbd.com/products/${product.slug}`,
    lastModified: product.updatedAt,
    changeFrequency: 'weekly',
    priority: 0.8,
  }));
  
  const categoryUrls = categories.map((category) => ({
    url: `https://smartdistributionbd.com/categories/${category.slug}`,
    lastModified: new Date(),
    changeFrequency: 'daily',
    priority: 0.9,
  }));
  
  return [
    {
      url: 'https://smartdistributionbd.com',
      lastModified: new Date(),
      changeFrequency: 'daily',
      priority: 1,
    },
    ...categoryUrls,
    ...productUrls,
  ];
}
```

---

## 3. Content SEO

### 3.1 Heading Hierarchy

```typescript
// Proper heading structure
export function ProductPage({ product }) {
  return (
    <>
      <h1>{product.name}</h1>
      <h2>Product Description</h2>
      <h2>Specifications</h2>
      <h2>Customer Reviews</h2>
        <h3>Review 1</h3>
        <h3>Review 2</h3>
      <h2>Related Products</h2>
    </>
  );
}
```

### 3.2 Image Optimization

```typescript
// SEO-friendly images
<Image
  src={product.image}
  alt={`${product.name} - ${product.brand}`}
  width={800}
  height={600}
  sizes="(max-width: 768px) 100vw, 50vw"
/>
```

---

## 4. Structured Data

### 4.1 Product Schema

```typescript
// components/structured-data/product-schema.tsx
export function ProductSchema({ product }: { product: Product }) {
  const schema = {
    '@context': 'https://schema.org',
    '@type': 'Product',
    name: product.name,
    image: product.image,
    description: product.description,
    brand: {
      '@type': 'Brand',
      name: product.brand,
    },
    offers: {
      '@type': 'Offer',
      price: product.price,
      priceCurrency: 'BDT',
      availability: product.inStock 
        ? 'https://schema.org/InStock' 
        : 'https://schema.org/OutOfStock',
    },
    aggregateRating: product.rating ? {
      '@type': 'AggregateRating',
      ratingValue: product.rating,
      reviewCount: product.reviewCount,
    } : undefined,
  };
  
  return (
    <script
      type="application/ld+json"
      dangerouslySetInnerHTML={{ __html: JSON.stringify(schema) }}
    />
  );
}
```

### 4.2 Organization Schema

```typescript
// components/structured-data/organization-schema.tsx
export function OrganizationSchema() {
  const schema = {
    '@context': 'https://schema.org',
    '@type': 'Organization',
    name: 'Smart Distribution',
    url: 'https://smartdistributionbd.com',
    logo: 'https://smartdistributionbd.com/logo.png',
    sameAs: [
      'https://facebook.com/smartdistribution',
      'https://instagram.com/smartdistribution',
    ],
    contactPoint: {
      '@type': 'ContactPoint',
      telephone: '+880-XXXX-XXXXXX',
      contactType: 'Customer Service',
    },
  };
  
  return (
    <script
      type="application/ld+json"
      dangerouslySetInnerHTML={{ __html: JSON.stringify(schema) }}
    />
  );
}
```

### 4.3 Breadcrumb Schema

```typescript
// components/structured-data/breadcrumb-schema.tsx
export function BreadcrumbSchema({ items }: { items: BreadcrumbItem[] }) {
  const schema = {
    '@context': 'https://schema.org',
    '@type': 'BreadcrumbList',
    itemListElement: items.map((item, index) => ({
      '@type': 'ListItem',
      position: index + 1,
      name: item.name,
      item: `https://smartdistributionbd.com${item.href}`,
    })),
  };
  
  return (
    <script
      type="application/ld+json"
      dangerouslySetInnerHTML={{ __html: JSON.stringify(schema) }}
    />
  );
}
```
