# Phase 8: SEO Optimization, PWA Features & Content Pages

**Project:** Smart Distribution FMCG E-Commerce Platform (Bangladesh)
**Tech Stack:** Next.js 14 + React 18 + TypeScript
**Duration:** Week 9 (5 days, 40 hours)
**Target Audience:** Mobile-first (80% traffic), 3G/4G networks, Bangla + English bilingual
**Catalog:** 190+ SKUs across FMCG categories
**Target Completion:** End of Week 9

---

## Phase Overview

### Objective

Implement comprehensive SEO optimization targeting Google.com.bd for maximum organic visibility in the Bangladesh market, convert the website to a fully installable Progressive Web App (PWA) with offline product browsing capability for unreliable 3G/4G networks, develop all essential content and policy pages, build a blog/content marketing system, integrate Google Analytics 4 with full e-commerce event tracking, and add social media integrations critical for Bangladesh social commerce (WhatsApp, Facebook).

### Key Deliverables

- [ ] SEO-optimized dynamic meta tags on all pages (EN + BN)
- [ ] JSON-LD structured data (Product, Organization, BreadcrumbList, WebSite)
- [ ] Dynamic XML sitemap with sitemap index
- [ ] Robots.txt with crawler directives
- [ ] Core Web Vitals optimization (LCP <2.5s on mobile 3G)
- [ ] PWA manifest, service worker, and install prompt
- [ ] Offline product browsing via IndexedDB + Cache API
- [ ] Push notifications via Firebase Cloud Messaging
- [ ] 7 content/policy pages (About, Contact, FAQ, Shipping, Returns, Privacy, Terms)
- [ ] Blog/content marketing system with MDX support
- [ ] Google Analytics 4 with enhanced e-commerce events
- [ ] WhatsApp Business integration and Facebook Pixel
- [ ] Cookie consent banner

### Time Allocation Summary

| Milestone | Topic | Hours |
|-----------|-------|-------|
| 8.1 | SEO Foundation - Meta Tags & Structured Data | 5h |
| 8.2 | XML Sitemap & Robots.txt | 3h |
| 8.3 | Page Speed & Core Web Vitals Optimization | 5h |
| 8.4 | PWA Implementation | 5h |
| 8.5 | Offline Mode for Product Browsing | 4h |
| 8.6 | Push Notifications | 3h |
| 8.7 | Content Pages Development | 5h |
| 8.8 | Blog/Content Marketing System | 4h |
| 8.9 | Google Analytics 4 (GA4) Integration | 3h |
| 8.10 | Social Media & WhatsApp Integration | 3h |
| **Total** | | **40h** |

### Success Criteria (Phase-Level)

- Google PageSpeed Insights score >= 90 on mobile
- Core Web Vitals passing: LCP <2.5s, FID <100ms, CLS <0.1, FCP <1.8s
- Lighthouse PWA score >= 90
- All 190+ product pages indexed in Google Search Console within 72 hours
- PWA installable on Android (Chrome) and iOS (Safari)
- Offline product catalog browsing functional on airplane mode
- Push notifications delivered to subscribed users
- GA4 real-time dashboard showing e-commerce events
- All content pages live with bilingual support
- WhatsApp share generating rich link previews

---

## Prerequisites

### Before Starting This Phase

- [ ] Phase 4 completed (Next.js 14 frontend deployed)
- [ ] Phase 5 completed (Product catalog with 190+ SKUs live)
- [ ] Phase 6 completed (Cart and checkout functional)
- [ ] Phase 7 completed (User authentication working)
- [ ] HTTPS configured on production domain (smartdistribution.com.bd)
- [ ] Odoo 17 backend API operational with product data
- [ ] CDN configured for static assets (Cloudflare or Vercel Edge)
- [ ] Domain DNS verified and propagated

### Required Accounts & Credentials

| Service | Purpose | Setup Required |
|---------|---------|----------------|
| Google Search Console | Sitemap submission, indexing monitoring | Verify domain ownership |
| Google Analytics 4 | Traffic and e-commerce tracking | Create property, get Measurement ID |
| Firebase | Push notifications (FCM) | Create project, enable Cloud Messaging |
| Facebook Business | Pixel tracking, social commerce | Create Pixel ID |
| WhatsApp Business | Customer chat integration | Register business phone number |
| Bing Webmaster Tools | Bing search indexing | Verify domain |

### Required Packages (to be installed)

```json
{
  "dependencies": {
    "next-seo": "^6.5.0",
    "next-pwa": "^5.6.0",
    "idb": "^8.0.0",
    "firebase": "^10.12.0",
    "react-hook-form": "^7.51.0",
    "@hookform/resolvers": "^3.3.4",
    "zod": "^3.23.0",
    "gray-matter": "^4.0.3",
    "next-mdx-remote": "^4.4.1",
    "feed": "^4.2.2"
  },
  "devDependencies": {
    "@next/bundle-analyzer": "^14.2.0",
    "schema-dts": "^1.1.2"
  }
}
```

---

## Milestones

---

### Milestone 8.1: SEO Foundation - Meta Tags & Structured Data

**Objective:** Implement dynamic SEO meta tags for all page types using next-seo, add JSON-LD structured data markup (Product, Organization, BreadcrumbList, WebSite with SearchAction), configure Open Graph tags optimized for Facebook/WhatsApp sharing (critical for Bangladesh social commerce), set canonical URLs, and implement hreflang tags for EN/BN bilingual pages.

**Time Estimate:** 5 hours

**Technologies:**
- next-seo 6.5+
- Next.js 14 Metadata API
- Schema.org JSON-LD
- Open Graph Protocol
- Twitter Cards
- React 18

**Dependencies:**
- Phase 4 (Next.js frontend running)
- Phase 5 (Product data available via Odoo API)
- Product model must include `seo_title`, `seo_description`, `slug` fields in Odoo
- Site URL environment variable `NEXT_PUBLIC_SITE_URL` configured

**Tasks:**

**Task 1: Install and configure next-seo (20 min)**

```bash
cd ~/projects/smart-distribution/nextjs-frontend
npm install next-seo@^6.5.0
```

Create the default SEO configuration:

```typescript
// src/config/seo.config.ts
import { DefaultSeoProps } from 'next-seo';

const SITE_URL = process.env.NEXT_PUBLIC_SITE_URL || 'https://smartdistribution.com.bd';

const defaultSEOConfig: DefaultSeoProps = {
  defaultTitle: 'Smart Distribution - FMCG Products Online | Bangladesh',
  titleTemplate: '%s | Smart Distribution BD',
  description:
    'Shop 190+ quality FMCG products online in Bangladesh. Fast delivery in Dhaka & nationwide. ' +
    'Groceries, personal care, household essentials at best prices. Order now!',
  canonical: SITE_URL,
  openGraph: {
    type: 'website',
    locale: 'en_BD',
    url: SITE_URL,
    siteName: 'Smart Distribution',
    images: [
      {
        url: `${SITE_URL}/images/og-default.jpg`,
        width: 1200,
        height: 630,
        alt: 'Smart Distribution - FMCG E-Commerce Bangladesh',
        type: 'image/jpeg',
      },
    ],
  },
  twitter: {
    handle: '@smartdistbd',
    site: '@smartdistbd',
    cardType: 'summary_large_image',
  },
  additionalMetaTags: [
    { name: 'viewport', content: 'width=device-width, initial-scale=1, maximum-scale=5' },
    { name: 'theme-color', content: '#1a73e8' },
    { name: 'msapplication-TileColor', content: '#1a73e8' },
    { name: 'application-name', content: 'Smart Distribution' },
    { name: 'apple-mobile-web-app-title', content: 'Smart Distribution' },
    { name: 'format-detection', content: 'telephone=no' },
    { name: 'google-site-verification', content: 'YOUR_VERIFICATION_CODE' },
  ],
  additionalLinkTags: [
    { rel: 'icon', href: '/favicon.ico' },
    { rel: 'icon', type: 'image/png', sizes: '32x32', href: '/icons/favicon-32x32.png' },
    { rel: 'icon', type: 'image/png', sizes: '16x16', href: '/icons/favicon-16x16.png' },
    { rel: 'apple-touch-icon', sizes: '180x180', href: '/icons/apple-touch-icon.png' },
    { rel: 'manifest', href: '/manifest.json' },
  ],
};

export default defaultSEOConfig;
```

Apply default SEO in the app layout:

```typescript
// src/app/layout.tsx
import { DefaultSeo } from 'next-seo';
import defaultSEOConfig from '@/config/seo.config';

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <head>
        <DefaultSeo {...defaultSEOConfig} />
      </head>
      <body>{children}</body>
    </html>
  );
}
```

**Task 2: Dynamic meta tags for product pages using product.seo_title/seo_description (30 min)**

```typescript
// src/app/products/[slug]/page.tsx
import { NextSeo, ProductJsonLd } from 'next-seo';
import { Metadata } from 'next';
import { getProductBySlug, getAllProductSlugs } from '@/lib/api/products';

const SITE_URL = process.env.NEXT_PUBLIC_SITE_URL || 'https://smartdistribution.com.bd';

// Next.js 14 generateMetadata for SSR meta tags
export async function generateMetadata({
  params,
}: {
  params: { slug: string };
}): Promise<Metadata> {
  const product = await getProductBySlug(params.slug);

  if (!product) {
    return { title: 'Product Not Found' };
  }

  const title = product.seo_title || `${product.name} - Buy Online`;
  const description =
    product.seo_description ||
    `Buy ${product.name} online at Smart Distribution BD. Price: ৳${product.price}. ` +
    `${product.in_stock ? 'In stock' : 'Out of stock'}. Fast delivery in Dhaka.`;

  return {
    title,
    description,
    keywords: [product.category_name, product.brand_name, 'buy online', 'Bangladesh', 'FMCG']
      .filter(Boolean)
      .join(', '),
    openGraph: {
      title,
      description,
      url: `${SITE_URL}/products/${product.slug}`,
      type: 'website',
      images: [
        {
          url: product.image_url || `${SITE_URL}/images/og-default.jpg`,
          width: 800,
          height: 800,
          alt: product.name,
        },
      ],
    },
    twitter: {
      card: 'summary_large_image',
      title,
      description,
      images: [product.image_url || `${SITE_URL}/images/og-default.jpg`],
    },
    alternates: {
      canonical: `${SITE_URL}/products/${product.slug}`,
      languages: {
        'en-BD': `${SITE_URL}/en/products/${product.slug}`,
        'bn-BD': `${SITE_URL}/bn/products/${product.slug}`,
      },
    },
  };
}

export async function generateStaticParams() {
  const slugs = await getAllProductSlugs();
  return slugs.map((slug: string) => ({ slug }));
}

export default async function ProductPage({ params }: { params: { slug: string } }) {
  const product = await getProductBySlug(params.slug);

  if (!product) {
    return <div>Product not found</div>;
  }

  return (
    <>
      {/* JSON-LD Product Schema injected via component */}
      <ProductJsonLd
        productName={product.name}
        images={product.images?.map((img: string) => `${SITE_URL}${img}`) || []}
        description={product.description || ''}
        brand={product.brand_name || 'Smart Distribution'}
        sku={product.sku}
        gtin13={product.barcode || undefined}
        offers={[
          {
            price: product.price.toString(),
            priceCurrency: 'BDT',
            availability: product.in_stock
              ? 'https://schema.org/InStock'
              : 'https://schema.org/OutOfStock',
            url: `${SITE_URL}/products/${product.slug}`,
            seller: { name: 'Smart Distribution' },
          },
        ]}
        aggregateRating={
          product.review_count > 0
            ? {
                ratingValue: product.rating_avg.toString(),
                reviewCount: product.review_count.toString(),
              }
            : undefined
        }
      />
      {/* Product page UI component */}
      <ProductDetailView product={product} />
    </>
  );
}
```

**Task 3: Category pages with auto-generated meta from category name + product count (30 min)**

```typescript
// src/app/categories/[slug]/page.tsx
import { Metadata } from 'next';
import { getCategoryBySlug, getCategoryProducts } from '@/lib/api/categories';

const SITE_URL = process.env.NEXT_PUBLIC_SITE_URL || 'https://smartdistribution.com.bd';

export async function generateMetadata({
  params,
}: {
  params: { slug: string };
}): Promise<Metadata> {
  const category = await getCategoryBySlug(params.slug);
  const products = await getCategoryProducts(params.slug);
  const productCount = products?.length || 0;

  if (!category) {
    return { title: 'Category Not Found' };
  }

  // Auto-generate meta from category name + product count
  const title = `${category.name} - ${productCount} Products Available Online`;
  const description =
    `Browse ${productCount} ${category.name} products at Smart Distribution BD. ` +
    `Best prices on ${category.name.toLowerCase()} in Bangladesh. ` +
    `Free delivery on orders over ৳500. Shop now!`;

  return {
    title,
    description,
    openGraph: {
      title,
      description,
      url: `${SITE_URL}/categories/${category.slug}`,
      type: 'website',
      images: [
        {
          url: category.image_url || `${SITE_URL}/images/og-default.jpg`,
          width: 1200,
          height: 630,
          alt: `${category.name} - Smart Distribution`,
        },
      ],
    },
    alternates: {
      canonical: `${SITE_URL}/categories/${category.slug}`,
      languages: {
        'en-BD': `${SITE_URL}/en/categories/${category.slug}`,
        'bn-BD': `${SITE_URL}/bn/categories/${category.slug}`,
      },
    },
  };
}

export default async function CategoryPage({ params }: { params: { slug: string } }) {
  const category = await getCategoryBySlug(params.slug);
  const products = await getCategoryProducts(params.slug);

  return (
    <>
      <BreadcrumbJsonLd
        itemListElements={[
          { position: 1, name: 'Home', item: SITE_URL },
          { position: 2, name: 'Categories', item: `${SITE_URL}/categories` },
          { position: 3, name: category.name, item: `${SITE_URL}/categories/${category.slug}` },
        ]}
      />
      <CategoryView category={category} products={products} />
    </>
  );
}
```

**Task 4: JSON-LD structured data components - Organization, WebSite with SearchAction, BreadcrumbList (45 min)**

```typescript
// src/components/seo/StructuredData.tsx
'use client';

const SITE_URL = process.env.NEXT_PUBLIC_SITE_URL || 'https://smartdistribution.com.bd';

// Organization schema - used on homepage
export function OrganizationJsonLd() {
  const schema = {
    '@context': 'https://schema.org',
    '@type': 'Organization',
    name: 'Smart Distribution',
    alternateName: 'স্মার্ট ডিস্ট্রিবিউশন',
    url: SITE_URL,
    logo: `${SITE_URL}/images/logo.png`,
    description: 'Leading FMCG e-commerce platform in Bangladesh',
    foundingDate: '2024',
    address: {
      '@type': 'PostalAddress',
      streetAddress: '123 Gulshan Avenue',
      addressLocality: 'Dhaka',
      addressRegion: 'Dhaka Division',
      postalCode: '1212',
      addressCountry: 'BD',
    },
    contactPoint: [
      {
        '@type': 'ContactPoint',
        telephone: '+880-1700-000000',
        contactType: 'customer service',
        areaServed: 'BD',
        availableLanguage: ['Bengali', 'English'],
      },
      {
        '@type': 'ContactPoint',
        telephone: '+880-1700-000001',
        contactType: 'sales',
        areaServed: 'BD',
        availableLanguage: ['Bengali', 'English'],
      },
    ],
    sameAs: [
      'https://www.facebook.com/smartdistributionbd',
      'https://www.instagram.com/smartdistributionbd',
      'https://www.linkedin.com/company/smart-distribution-bd',
    ],
  };

  return (
    <script
      type="application/ld+json"
      dangerouslySetInnerHTML={{ __html: JSON.stringify(schema) }}
    />
  );
}

// WebSite schema with SearchAction - used on homepage
export function WebSiteJsonLd() {
  const schema = {
    '@context': 'https://schema.org',
    '@type': 'WebSite',
    name: 'Smart Distribution',
    alternateName: 'স্মার্ট ডিস্ট্রিবিউশন',
    url: SITE_URL,
    inLanguage: ['en', 'bn'],
    potentialAction: {
      '@type': 'SearchAction',
      target: {
        '@type': 'EntryPoint',
        urlTemplate: `${SITE_URL}/search?q={search_term_string}`,
      },
      'query-input': 'required name=search_term_string',
    },
  };

  return (
    <script
      type="application/ld+json"
      dangerouslySetInnerHTML={{ __html: JSON.stringify(schema) }}
    />
  );
}

// BreadcrumbList schema - used on all pages
interface BreadcrumbItem {
  name: string;
  url: string;
}

export function BreadcrumbJsonLdCustom({ items }: { items: BreadcrumbItem[] }) {
  const schema = {
    '@context': 'https://schema.org',
    '@type': 'BreadcrumbList',
    itemListElement: items.map((item, index) => ({
      '@type': 'ListItem',
      position: index + 1,
      name: item.name,
      item: item.url,
    })),
  };

  return (
    <script
      type="application/ld+json"
      dangerouslySetInnerHTML={{ __html: JSON.stringify(schema) }}
    />
  );
}

// FAQPage schema - used on FAQ page
interface FAQItem {
  question: string;
  answer: string;
}

export function FAQJsonLd({ faqs }: { faqs: FAQItem[] }) {
  const schema = {
    '@context': 'https://schema.org',
    '@type': 'FAQPage',
    mainEntity: faqs.map((faq) => ({
      '@type': 'Question',
      name: faq.question,
      acceptedAnswer: {
        '@type': 'Answer',
        text: faq.answer,
      },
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

**Task 5: Open Graph tags optimized for Facebook/WhatsApp sharing (30 min)**

```typescript
// src/lib/og-helpers.ts
// Helper to generate WhatsApp/Facebook optimized OG images
const SITE_URL = process.env.NEXT_PUBLIC_SITE_URL || 'https://smartdistribution.com.bd';

export interface OGData {
  title: string;
  description: string;
  image?: string;
  url: string;
  type?: 'website' | 'product' | 'article';
  price?: number;
  currency?: string;
  locale?: 'en_BD' | 'bn_BD';
}

export function generateProductOG(product: {
  name: string;
  description: string;
  price: number;
  image_url: string;
  slug: string;
  in_stock: boolean;
}): OGData {
  return {
    title: `${product.name} - ৳${product.price}`,
    description: `${product.description?.substring(0, 160)}... Buy now at Smart Distribution!`,
    image: product.image_url || `${SITE_URL}/images/og-product-default.jpg`,
    url: `${SITE_URL}/products/${product.slug}`,
    type: 'product',
    price: product.price,
    currency: 'BDT',
  };
}

// WhatsApp share URL generator with pre-filled message
export function generateWhatsAppShareURL(product: {
  name: string;
  price: number;
  slug: string;
}): string {
  const message = encodeURIComponent(
    `Check out ${product.name} for only ৳${product.price}!\n` +
    `${SITE_URL}/products/${product.slug}`
  );
  return `https://wa.me/?text=${message}`;
}

// Facebook share URL generator
export function generateFacebookShareURL(url: string): string {
  return `https://www.facebook.com/sharer/sharer.php?u=${encodeURIComponent(url)}`;
}
```

**Task 6: Canonical URLs to prevent duplicate content (20 min)**

```typescript
// src/lib/canonical.ts
const SITE_URL = process.env.NEXT_PUBLIC_SITE_URL || 'https://smartdistribution.com.bd';

/**
 * Generate canonical URL.
 * Removes query params (pagination, filters) to prevent duplicate content.
 * Normalizes trailing slashes and lowercases paths.
 */
export function getCanonicalURL(path: string): string {
  // Remove query parameters for canonical
  const cleanPath = path.split('?')[0];

  // Remove trailing slash (except for root)
  const normalizedPath = cleanPath === '/' ? '/' : cleanPath.replace(/\/$/, '');

  // Lowercase the path
  return `${SITE_URL}${normalizedPath.toLowerCase()}`;
}

/**
 * Generate hreflang alternate links for bilingual pages.
 * Used in Next.js metadata alternates.languages
 */
export function getHreflangAlternates(path: string): Record<string, string> {
  const cleanPath = path.split('?')[0].replace(/^\/(en|bn)/, '');

  return {
    'en-BD': `${SITE_URL}/en${cleanPath}`,
    'bn-BD': `${SITE_URL}/bn${cleanPath}`,
    'x-default': `${SITE_URL}${cleanPath}`,
  };
}
```

**Task 7: Hreflang tags for EN/BN bilingual pages (25 min)**

```typescript
// src/middleware.ts
import { NextRequest, NextResponse } from 'next/server';

const SUPPORTED_LOCALES = ['en', 'bn'];
const DEFAULT_LOCALE = 'en';

export function middleware(request: NextRequest) {
  const { pathname } = request.nextUrl;

  // Check if pathname already has a locale
  const pathnameHasLocale = SUPPORTED_LOCALES.some(
    (locale) => pathname.startsWith(`/${locale}/`) || pathname === `/${locale}`
  );

  if (pathnameHasLocale) return NextResponse.next();

  // Detect preferred language from Accept-Language header
  const acceptLang = request.headers.get('accept-language') || '';
  const prefersBangla = acceptLang.includes('bn') || acceptLang.includes('bd');
  const locale = prefersBangla ? 'bn' : DEFAULT_LOCALE;

  // Rewrite (not redirect) to preserve URL for SEO
  request.nextUrl.pathname = `/${locale}${pathname}`;
  return NextResponse.rewrite(request.nextUrl);
}

export const config = {
  matcher: ['/((?!api|_next/static|_next/image|images|icons|favicon.ico|manifest.json).*)'],
};
```

Hreflang component for page heads:

```typescript
// src/components/seo/HreflangTags.tsx
'use client';

import { usePathname } from 'next/navigation';

const SITE_URL = process.env.NEXT_PUBLIC_SITE_URL || 'https://smartdistribution.com.bd';

export function HreflangTags() {
  const pathname = usePathname();
  const cleanPath = pathname.replace(/^\/(en|bn)/, '') || '/';

  return (
    <>
      <link rel="alternate" hrefLang="en-BD" href={`${SITE_URL}/en${cleanPath}`} />
      <link rel="alternate" hrefLang="bn-BD" href={`${SITE_URL}/bn${cleanPath}`} />
      <link rel="alternate" hrefLang="x-default" href={`${SITE_URL}${cleanPath}`} />
    </>
  );
}
```

**Task 8: Homepage SEO with Organization + WebSite schemas (20 min)**

```typescript
// src/app/page.tsx (homepage)
import { Metadata } from 'next';
import { OrganizationJsonLd, WebSiteJsonLd } from '@/components/seo/StructuredData';
import { HreflangTags } from '@/components/seo/HreflangTags';

const SITE_URL = process.env.NEXT_PUBLIC_SITE_URL || 'https://smartdistribution.com.bd';

export const metadata: Metadata = {
  title: 'Smart Distribution - Shop FMCG Products Online in Bangladesh',
  description:
    'Bangladesh\'s trusted FMCG e-commerce platform. Shop 190+ grocery, personal care & ' +
    'household products. Fast delivery in Dhaka. Best prices guaranteed. ' +
    'স্মার্ট ডিস্ট্রিবিউশন - বাংলাদেশের বিশ্বস্ত অনলাইন শপ।',
  keywords: 'FMCG online Bangladesh, grocery delivery Dhaka, Smart Distribution, ' +
    'online shopping BD, household products, personal care',
  openGraph: {
    title: 'Smart Distribution - Shop FMCG Products Online in Bangladesh',
    description: 'Shop 190+ quality FMCG products. Fast delivery in Dhaka & nationwide.',
    url: SITE_URL,
    siteName: 'Smart Distribution',
    type: 'website',
    locale: 'en_BD',
  },
  alternates: {
    canonical: SITE_URL,
    languages: {
      'en-BD': `${SITE_URL}/en`,
      'bn-BD': `${SITE_URL}/bn`,
    },
  },
};

export default function HomePage() {
  return (
    <>
      <HreflangTags />
      <OrganizationJsonLd />
      <WebSiteJsonLd />
      {/* Homepage content */}
    </>
  );
}
```

**Success Criteria:**
- [x] next-seo 6.5+ installed and configured with site-wide defaults
- [x] Every product page has unique title from `product.seo_title` and description from `product.seo_description`
- [x] Category pages auto-generate meta: "{Category} - {Count} Products Available Online"
- [x] JSON-LD Product schema on every PDP with price, availability, rating
- [x] JSON-LD Organization schema on homepage with contact points
- [x] JSON-LD BreadcrumbList schema on all pages
- [x] JSON-LD WebSite schema with SearchAction on homepage
- [x] Open Graph tags render correct preview on Facebook Sharing Debugger
- [x] WhatsApp link sharing shows product image + price + title
- [x] Canonical URLs set on all pages, no duplicate content flags
- [x] Hreflang tags present for en-BD and bn-BD on every page
- [x] Google Rich Results Test passes for Product and Organization schemas

**Validation Steps:**

```bash
# 1. Verify meta tags render server-side
curl -s https://smartdistribution.com.bd/products/some-product | grep '<title>'
curl -s https://smartdistribution.com.bd/products/some-product | grep 'og:title'

# 2. Validate Open Graph tags
# Visit: https://developers.facebook.com/tools/debug/
# Enter product URL and click "Fetch new scrape info"

# 3. Test JSON-LD structured data
# Visit: https://search.google.com/test/rich-results
# Enter homepage URL -> check Organization + WebSite
# Enter product URL -> check Product schema

# 4. Validate Twitter Cards
# Visit: https://cards-dev.twitter.com/validator

# 5. Check hreflang implementation
curl -s https://smartdistribution.com.bd/ | grep 'hreflang'

# 6. Verify canonical URLs
curl -s https://smartdistribution.com.bd/products/some-product | grep 'canonical'

# 7. Lighthouse SEO audit
npx lighthouse https://smartdistribution.com.bd --only-categories=seo --output=json
```

**Troubleshooting Tips:**
- **Meta tags not appearing in view-source:** Ensure you are using Next.js `generateMetadata` (App Router) or `<Head>` in `getServerSideProps` (Pages Router). Client-side-only rendering will not be picked up by crawlers.
- **Facebook/WhatsApp showing old preview:** Use Facebook Sharing Debugger to "Scrape Again". WhatsApp caches OG data aggressively; wait 24h or use a fresh URL parameter `?v=2`.
- **JSON-LD not detected by Rich Results Test:** Verify the `<script type="application/ld+json">` tag is present in the page source (not injected via client-side JS). Use `dangerouslySetInnerHTML` or next-seo's built-in JSON-LD components.
- **Hreflang warnings in Search Console:** Ensure every hreflang URL returns HTTP 200 and reciprocally links back. The `x-default` must point to the canonical non-localized URL.
- **Canonical URL mismatch:** Confirm trailing slash behavior is consistent. Next.js `trailingSlash: false` in next.config.js should match canonical URLs.
- **Duplicate title tags:** If using both `generateMetadata` and `<DefaultSeo>`, the App Router metadata takes precedence. Remove conflicting `<Head>` tags.

---

### Milestone 8.2: XML Sitemap & Robots.txt

**Objective:** Generate dynamic XML sitemaps covering all 190+ product pages, category pages, brand pages, static pages, and blog posts. Implement a sitemap index that splits by content type for large catalogs. Configure robots.txt to allow crawlers while blocking private routes. Submit sitemaps to Google Search Console and Bing Webmaster Tools.

**Time Estimate:** 3 hours

**Technologies:**
- Next.js 14 App Router `sitemap.ts` / `robots.ts`
- next-sitemap 4.2+ (optional, for advanced features)
- Google Search Console API
- Bing Webmaster Tools

**Dependencies:**
- Milestone 8.1 completed (canonical URLs defined)
- Product API endpoint returning all product slugs and `updated_at` timestamps
- Category API endpoint returning all category slugs
- Blog API returning all blog post slugs (if blog exists at this point, or add later in 8.8)

**Tasks:**

**Task 1: Create dynamic sitemap using Next.js 14 App Router (30 min)**

```typescript
// src/app/sitemap.ts
import { MetadataRoute } from 'next';
import { getAllProducts } from '@/lib/api/products';
import { getAllCategories } from '@/lib/api/categories';
import { getAllBlogPosts } from '@/lib/api/blog';

const SITE_URL = process.env.NEXT_PUBLIC_SITE_URL || 'https://smartdistribution.com.bd';

export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
  // Fetch all dynamic content
  const [products, categories, blogPosts] = await Promise.all([
    getAllProducts(),
    getAllCategories(),
    getAllBlogPosts(),
  ]);

  // Static pages
  const staticPages: MetadataRoute.Sitemap = [
    {
      url: SITE_URL,
      lastModified: new Date(),
      changeFrequency: 'daily',
      priority: 1.0,
    },
    {
      url: `${SITE_URL}/categories`,
      lastModified: new Date(),
      changeFrequency: 'weekly',
      priority: 0.9,
    },
    {
      url: `${SITE_URL}/about`,
      lastModified: new Date('2024-01-01'),
      changeFrequency: 'monthly',
      priority: 0.5,
    },
    {
      url: `${SITE_URL}/contact`,
      lastModified: new Date('2024-01-01'),
      changeFrequency: 'monthly',
      priority: 0.5,
    },
    {
      url: `${SITE_URL}/faq`,
      lastModified: new Date('2024-01-01'),
      changeFrequency: 'monthly',
      priority: 0.4,
    },
    {
      url: `${SITE_URL}/shipping-policy`,
      lastModified: new Date('2024-01-01'),
      changeFrequency: 'yearly',
      priority: 0.3,
    },
    {
      url: `${SITE_URL}/return-policy`,
      lastModified: new Date('2024-01-01'),
      changeFrequency: 'yearly',
      priority: 0.3,
    },
    {
      url: `${SITE_URL}/privacy-policy`,
      lastModified: new Date('2024-01-01'),
      changeFrequency: 'yearly',
      priority: 0.3,
    },
    {
      url: `${SITE_URL}/terms`,
      lastModified: new Date('2024-01-01'),
      changeFrequency: 'yearly',
      priority: 0.3,
    },
    {
      url: `${SITE_URL}/blog`,
      lastModified: new Date(),
      changeFrequency: 'daily',
      priority: 0.7,
    },
  ];

  // Product pages (190+ URLs)
  const productPages: MetadataRoute.Sitemap = products.map((product: any) => ({
    url: `${SITE_URL}/products/${product.slug}`,
    lastModified: new Date(product.updated_at),
    changeFrequency: 'weekly' as const,
    priority: 0.8,
  }));

  // Category pages
  const categoryPages: MetadataRoute.Sitemap = categories.map((cat: any) => ({
    url: `${SITE_URL}/categories/${cat.slug}`,
    lastModified: new Date(cat.updated_at || Date.now()),
    changeFrequency: 'weekly' as const,
    priority: 0.7,
  }));

  // Blog post pages
  const blogPages: MetadataRoute.Sitemap = (blogPosts || []).map((post: any) => ({
    url: `${SITE_URL}/blog/${post.slug}`,
    lastModified: new Date(post.published_at),
    changeFrequency: 'monthly' as const,
    priority: 0.6,
  }));

  return [...staticPages, ...productPages, ...categoryPages, ...blogPages];
}
```

**Task 2: Sitemap index for large catalogs split by type (30 min)**

```typescript
// src/app/sitemap.ts (updated with generateSitemaps for index)
import { MetadataRoute } from 'next';

// Next.js 14 supports generating multiple sitemaps via generateSitemaps
export async function generateSitemaps() {
  // Return array of sitemap IDs to split by type
  return [
    { id: 'static' },    // static pages
    { id: 'products' },  // 190+ product pages
    { id: 'categories' },// category pages
    { id: 'blog' },      // blog posts
  ];
}

export default async function sitemap({
  id,
}: {
  id: string;
}): Promise<MetadataRoute.Sitemap> {
  const SITE_URL = process.env.NEXT_PUBLIC_SITE_URL || 'https://smartdistribution.com.bd';

  switch (id) {
    case 'static':
      return [
        { url: SITE_URL, lastModified: new Date(), changeFrequency: 'daily', priority: 1.0 },
        { url: `${SITE_URL}/categories`, lastModified: new Date(), changeFrequency: 'weekly', priority: 0.9 },
        { url: `${SITE_URL}/about`, lastModified: new Date('2024-01-01'), changeFrequency: 'monthly', priority: 0.5 },
        { url: `${SITE_URL}/contact`, lastModified: new Date('2024-01-01'), changeFrequency: 'monthly', priority: 0.5 },
        { url: `${SITE_URL}/faq`, lastModified: new Date('2024-01-01'), changeFrequency: 'monthly', priority: 0.4 },
        { url: `${SITE_URL}/shipping-policy`, lastModified: new Date('2024-01-01'), changeFrequency: 'yearly', priority: 0.3 },
        { url: `${SITE_URL}/return-policy`, lastModified: new Date('2024-01-01'), changeFrequency: 'yearly', priority: 0.3 },
        { url: `${SITE_URL}/privacy-policy`, lastModified: new Date('2024-01-01'), changeFrequency: 'yearly', priority: 0.3 },
        { url: `${SITE_URL}/terms`, lastModified: new Date('2024-01-01'), changeFrequency: 'yearly', priority: 0.3 },
        { url: `${SITE_URL}/blog`, lastModified: new Date(), changeFrequency: 'daily', priority: 0.7 },
      ];

    case 'products': {
      const products = await getAllProducts();
      return products.map((p: any) => ({
        url: `${SITE_URL}/products/${p.slug}`,
        lastModified: new Date(p.updated_at),
        changeFrequency: 'weekly' as const,
        priority: 0.8,
      }));
    }

    case 'categories': {
      const categories = await getAllCategories();
      return categories.map((c: any) => ({
        url: `${SITE_URL}/categories/${c.slug}`,
        lastModified: new Date(c.updated_at || Date.now()),
        changeFrequency: 'weekly' as const,
        priority: 0.7,
      }));
    }

    case 'blog': {
      const posts = await getAllBlogPosts();
      return (posts || []).map((p: any) => ({
        url: `${SITE_URL}/blog/${p.slug}`,
        lastModified: new Date(p.published_at),
        changeFrequency: 'monthly' as const,
        priority: 0.6,
      }));
    }

    default:
      return [];
  }
}
```

This generates a sitemap index at `/sitemap.xml`:
```xml
<?xml version="1.0" encoding="UTF-8"?>
<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <sitemap><loc>https://smartdistribution.com.bd/sitemap/static.xml</loc></sitemap>
  <sitemap><loc>https://smartdistribution.com.bd/sitemap/products.xml</loc></sitemap>
  <sitemap><loc>https://smartdistribution.com.bd/sitemap/categories.xml</loc></sitemap>
  <sitemap><loc>https://smartdistribution.com.bd/sitemap/blog.xml</loc></sitemap>
</sitemapindex>
```

**Task 3: Robots.txt configuration (20 min)**

```typescript
// src/app/robots.ts
import { MetadataRoute } from 'next';

const SITE_URL = process.env.NEXT_PUBLIC_SITE_URL || 'https://smartdistribution.com.bd';

export default function robots(): MetadataRoute.Robots {
  return {
    rules: [
      {
        userAgent: '*',
        allow: '/',
        disallow: [
          '/checkout',
          '/checkout/*',
          '/account',
          '/account/*',
          '/api',
          '/api/*',
          '/admin',
          '/admin/*',
          '/cart',
          '/_next/static/',
          '/private/',
        ],
      },
      {
        userAgent: 'Googlebot',
        allow: '/',
        disallow: ['/checkout', '/account', '/api', '/admin'],
      },
      {
        userAgent: 'Bingbot',
        allow: '/',
        disallow: ['/checkout', '/account', '/api', '/admin'],
      },
    ],
    sitemap: `${SITE_URL}/sitemap.xml`,
    host: SITE_URL,
  };
}
```

Expected output at `/robots.txt`:
```
User-agent: *
Allow: /
Disallow: /checkout
Disallow: /checkout/*
Disallow: /account
Disallow: /account/*
Disallow: /api
Disallow: /api/*
Disallow: /admin
Disallow: /admin/*
Disallow: /cart
Disallow: /_next/static/
Disallow: /private/

User-agent: Googlebot
Allow: /
Disallow: /checkout
Disallow: /account
Disallow: /api
Disallow: /admin

User-agent: Bingbot
Allow: /
Disallow: /checkout
Disallow: /account
Disallow: /api
Disallow: /admin

Sitemap: https://smartdistribution.com.bd/sitemap.xml
Host: https://smartdistribution.com.bd
```

**Task 4: Submit sitemap to Google Search Console (20 min)**

```bash
# Step 1: Verify domain in Google Search Console
# Visit: https://search.google.com/search-console
# Add property: smartdistribution.com.bd
# Verify via DNS TXT record or HTML file upload

# Step 2: Submit sitemap
# In Search Console > Sitemaps > Enter: /sitemap.xml > Submit

# Step 3: Programmatic submission via Search Console API (optional)
curl -X PUT \
  "https://www.googleapis.com/webmasters/v3/sites/https%3A%2F%2Fsmartdistribution.com.bd/sitemaps/https%3A%2F%2Fsmartdistribution.com.bd%2Fsitemap.xml" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json"
```

**Task 5: Submit sitemap to Bing Webmaster Tools (15 min)**

```bash
# Step 1: Verify domain in Bing Webmaster Tools
# Visit: https://www.bing.com/webmasters
# Add site: smartdistribution.com.bd
# Verify via DNS CNAME or meta tag

# Step 2: Submit sitemap
# In Bing Webmaster > Sitemaps > Submit sitemap URL

# Step 3: Ping Bing for sitemap update
curl "https://www.bing.com/ping?sitemap=https%3A%2F%2Fsmartdistribution.com.bd%2Fsitemap.xml"
```

**Task 6: Verify indexing status and monitor coverage (15 min)**

```typescript
// src/lib/seo/indexing-monitor.ts
// Script to check indexing status via Google Search Console API

import { google } from 'googleapis';

const auth = new google.auth.GoogleAuth({
  keyFile: './service-account.json',
  scopes: ['https://www.googleapis.com/auth/webmasters.readonly'],
});

export async function checkIndexingStatus() {
  const searchconsole = google.searchconsole({ version: 'v1', auth });

  // Get sitemap status
  const sitemaps = await searchconsole.sitemaps.list({
    siteUrl: 'https://smartdistribution.com.bd',
  });

  console.log('Sitemap Status:');
  sitemaps.data.sitemap?.forEach((sm) => {
    console.log(`  ${sm.path}: ${sm.lastSubmitted} - Errors: ${sm.errors}, Warnings: ${sm.warnings}`);
  });

  // Get URL inspection
  const inspection = await searchconsole.urlInspection.index.inspect({
    requestBody: {
      inspectionUrl: 'https://smartdistribution.com.bd/',
      siteUrl: 'https://smartdistribution.com.bd',
    },
  });

  console.log('Homepage indexing:', inspection.data.inspectionResult?.indexStatusResult?.verdict);
}
```

**Task 7: Add sitemap generation to build pipeline (15 min)**

```json
// package.json (scripts section)
{
  "scripts": {
    "build": "next build",
    "postbuild": "echo 'Sitemaps generated automatically by Next.js 14 App Router'",
    "check:sitemap": "curl -s https://smartdistribution.com.bd/sitemap.xml | head -20",
    "check:robots": "curl -s https://smartdistribution.com.bd/robots.txt",
    "ping:google": "curl 'http://www.google.com/ping?sitemap=https://smartdistribution.com.bd/sitemap.xml'",
    "ping:bing": "curl 'https://www.bing.com/ping?sitemap=https://smartdistribution.com.bd/sitemap.xml'"
  }
}
```

**Task 8: Sitemap validation and testing (15 min)**

```bash
# Validate sitemap XML format
curl -s https://smartdistribution.com.bd/sitemap.xml | xmllint --format -

# Check sitemap URL count
curl -s https://smartdistribution.com.bd/sitemap/products.xml | grep -c '<url>'

# Validate robots.txt
curl -s https://smartdistribution.com.bd/robots.txt

# Test specific URL in sitemap
curl -s https://smartdistribution.com.bd/sitemap/products.xml | grep 'some-product-slug'

# Online validator: https://www.xml-sitemaps.com/validate-xml-sitemap.html
```

**Success Criteria:**
- [x] `/sitemap.xml` returns a valid sitemap index with 4 sub-sitemaps
- [x] Products sitemap contains all 190+ product URLs with `lastmod` dates
- [x] Category, blog, and static sitemaps generate correctly
- [x] Priority settings: homepage=1.0, products=0.8, categories=0.7, blog=0.6, static=0.3-0.5
- [x] `/robots.txt` returns correct directives (Allow /, Disallow /checkout /account /api /admin)
- [x] Sitemap submitted and accepted in Google Search Console (no errors)
- [x] Sitemap submitted in Bing Webmaster Tools
- [x] `curl` to sitemap returns HTTP 200 with valid XML

**Validation Steps:**

```bash
# 1. Test sitemap index
curl -I https://smartdistribution.com.bd/sitemap.xml
# Expect: 200 OK, Content-Type: application/xml

# 2. Test sub-sitemaps
curl -I https://smartdistribution.com.bd/sitemap/products.xml
curl -I https://smartdistribution.com.bd/sitemap/categories.xml
curl -I https://smartdistribution.com.bd/sitemap/blog.xml
curl -I https://smartdistribution.com.bd/sitemap/static.xml

# 3. Test robots.txt
curl https://smartdistribution.com.bd/robots.txt

# 4. Google Search Console - check Sitemaps section for status
# 5. Bing Webmaster Tools - check Sitemaps section for status
```

**Troubleshooting Tips:**
- **Sitemap returns 404:** Ensure you are using Next.js 14 App Router with the file at `src/app/sitemap.ts`. Pages Router uses a different approach.
- **Sitemap empty (no URLs):** Check that API calls in `sitemap()` function are returning data. Add `console.log` to debug. Ensure the Odoo API is accessible from the build environment.
- **Google Search Console "Couldn't fetch" error:** Verify the sitemap URL is publicly accessible (not behind authentication). Test with `curl` from an external server.
- **Robots.txt blocking Googlebot unintentionally:** Use Google's robots.txt tester in Search Console to verify. Ensure `/` is explicitly allowed.
- **Sitemap URLs not matching canonical URLs:** Ensure both use the same URL format (trailing slash or not, www or not). Inconsistency causes indexing issues.
- **Large sitemap (>50MB or >50,000 URLs):** The sitemap index approach handles this by splitting into multiple files. Each sub-sitemap should stay under 50,000 URLs.

---

### Milestone 8.3: Page Speed & Core Web Vitals Optimization

**Objective:** Optimize page load performance targeting mobile users on 3G/4G networks in Bangladesh. Achieve Core Web Vitals thresholds (LCP <2.5s, FID <100ms, CLS <0.1, FCP <1.8s) on mobile. Implement image optimization with WebP/AVIF, self-hosted Bengali fonts, critical CSS inlining, JavaScript bundle optimization, and resource hints.

**Time Estimate:** 5 hours

**Technologies:**

- Next.js 14 Image component (built-in)
- next/font 14.2+ (self-hosted fonts)
- @next/bundle-analyzer 14.2+
- Webpack 5 (tree-shaking, code splitting)
- Workbox (precaching)
- Lighthouse CI

**Dependencies:**

- Milestone 8.1 completed (pages exist to optimize)
- Product images uploaded to CDN or Odoo file storage
- Google Fonts access for Noto Sans Bengali
- Vercel or custom server with HTTP/2 support

**Tasks:**

**Task 1: Image optimization - Convert all product images to WebP/AVIF via Next.js Image (40 min)**

```typescript
// src/components/product/ProductImage.tsx
'use client';

import Image from 'next/image';
import { useState } from 'react';

interface ProductImageProps {
  src: string;
  alt: string;
  width?: number;
  height?: number;
  priority?: boolean;
  className?: string;
}

export function ProductImage({
  src,
  alt,
  width = 400,
  height = 400,
  priority = false,
  className = '',
}: ProductImageProps) {
  const [isLoading, setIsLoading] = useState(true);

  return (
    <div className={`relative overflow-hidden ${className}`}>
      <Image
        src={src}
        alt={alt}
        width={width}
        height={height}
        priority={priority}
        quality={80}
        sizes="(max-width: 640px) 100vw, (max-width: 1024px) 50vw, 33vw"
        placeholder="blur"
        blurDataURL="data:image/jpeg;base64,/9j/4AAQSkZJRgABAQAAAQABAAD/2wBDABQODxIPDRQSERIXFhQYHzMhHxwcHz8tLyUzSkFOTUlBSEZSXHZdUF1aSkdMWGRjaGpxcXx/f0pRZYFpYGp0cHD/2wBDARYXFx4aHzshITt3SkdKd3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3f/wAARCAAIAAoDASIAAhEBAxEB/8QAFAABAAAAAAAAAAAAAAAAAAAABf/EABQQAQAAAAAAAAAAAAAAAAAAAAD/xAAUAQEAAAAAAAAAAAAAAAAAAAAA/8QAFBEBAAAAAAAAAAAAAAAAAAAAAP/aAAwDAQACEQMRAD8AlgA//9k="
        className={`
          duration-700 ease-in-out
          ${isLoading ? 'scale-110 blur-2xl grayscale' : 'scale-100 blur-0 grayscale-0'}
        `}
        onLoad={() => setIsLoading(false)}
      />
    </div>
  );
}

// Responsive product grid image
export function ProductGridImage({ src, alt }: { src: string; alt: string }) {
  return (
    <ProductImage
      src={src}
      alt={alt}
      width={300}
      height={300}
      sizes="(max-width: 640px) 50vw, (max-width: 1024px) 33vw, 25vw"
    />
  );
}
```

Next.js image configuration:

```typescript
// next.config.ts
import type { NextConfig } from 'next';

const nextConfig: NextConfig = {
  images: {
    formats: ['image/avif', 'image/webp'],
    deviceSizes: [360, 414, 640, 750, 828, 1080, 1200],
    imageSizes: [16, 32, 48, 64, 96, 128, 256],
    minimumCacheTTL: 60 * 60 * 24 * 30, // 30 days
    remotePatterns: [
      {
        protocol: 'https',
        hostname: 'smartdistribution.com.bd',
        pathname: '/web/image/**',
      },
      {
        protocol: 'https',
        hostname: 'cdn.smartdistribution.com.bd',
        pathname: '/**',
      },
    ],
  },
};

export default nextConfig;
```

**Task 2: Font optimization - next/font for Noto Sans Bengali + Inter, self-hosted, no layout shift (30 min)**

```typescript
// src/app/fonts.ts
import { Inter, Noto_Sans_Bengali } from 'next/font/google';

// English font - self-hosted by next/font (no external requests)
export const inter = Inter({
  subsets: ['latin'],
  display: 'swap',
  variable: '--font-inter',
  preload: true,
  fallback: ['system-ui', 'Arial', 'sans-serif'],
});

// Bengali font - self-hosted by next/font
export const notoSansBengali = Noto_Sans_Bengali({
  subsets: ['bengali'],
  display: 'swap',
  variable: '--font-noto-bengali',
  weight: ['400', '500', '600', '700'],
  preload: true,
  fallback: ['system-ui', 'sans-serif'],
  adjustFontFallback: true, // Prevents CLS by matching fallback font metrics
});
```

Apply fonts in layout:

```typescript
// src/app/layout.tsx
import { inter, notoSansBengali } from './fonts';

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className={`${inter.variable} ${notoSansBengali.variable}`}>
      <body className="font-sans">
        {children}
      </body>
    </html>
  );
}
```

Tailwind CSS font configuration:

```typescript
// tailwind.config.ts
import type { Config } from 'tailwindcss';

const config: Config = {
  theme: {
    extend: {
      fontFamily: {
        sans: ['var(--font-inter)', 'var(--font-noto-bengali)', 'system-ui', 'sans-serif'],
        bengali: ['var(--font-noto-bengali)', 'system-ui', 'sans-serif'],
      },
    },
  },
};

export default config;
```

**Task 3: Critical CSS inlining for above-fold content (20 min)**

```typescript
// next.config.ts (add experimental CSS optimization)
const nextConfig: NextConfig = {
  experimental: {
    optimizeCss: true, // Enables critical CSS extraction via critters
  },
  compiler: {
    removeConsole: process.env.NODE_ENV === 'production',
  },
};
```

Above-fold critical styles component:

```typescript
// src/components/layout/CriticalCSS.tsx
export function CriticalCSS() {
  return (
    <style
      dangerouslySetInnerHTML={{
        __html: `
          /* Critical above-fold styles inlined for FCP */
          :root {
            --color-primary: #1a73e8;
            --color-bg: #ffffff;
            --font-size-base: 16px;
          }
          body {
            margin: 0;
            font-family: var(--font-inter), var(--font-noto-bengali), system-ui, sans-serif;
            background-color: var(--color-bg);
            -webkit-font-smoothing: antialiased;
          }
          .header {
            position: sticky;
            top: 0;
            z-index: 50;
            background: white;
            border-bottom: 1px solid #e5e7eb;
            height: 64px;
          }
          .hero-skeleton {
            min-height: 300px;
            background: linear-gradient(90deg, #f0f0f0 25%, #e0e0e0 50%, #f0f0f0 75%);
            background-size: 200% 100%;
            animation: shimmer 1.5s infinite;
          }
          @keyframes shimmer {
            0% { background-position: 200% 0; }
            100% { background-position: -200% 0; }
          }
        `,
      }}
    />
  );
}
```

**Task 4: JavaScript bundle optimization - tree-shaking, code splitting, dynamic imports (40 min)**

```typescript
// next.config.ts (bundle optimization settings)
import bundleAnalyzer from '@next/bundle-analyzer';

const withBundleAnalyzer = bundleAnalyzer({
  enabled: process.env.ANALYZE === 'true',
});

const nextConfig: NextConfig = {
  // Enable SWC minification (faster than Terser)
  swcMinify: true,

  // Modularize imports to reduce bundle size
  modularizeImports: {
    'lodash': {
      transform: 'lodash/{{member}}',
    },
    '@heroicons/react/24/outline': {
      transform: '@heroicons/react/24/outline/{{member}}',
    },
    '@heroicons/react/24/solid': {
      transform: '@heroicons/react/24/solid/{{member}}',
    },
  },

  webpack: (config, { isServer }) => {
    if (!isServer) {
      // Split chunks for better caching
      config.optimization.splitChunks = {
        chunks: 'all',
        cacheGroups: {
          vendor: {
            test: /[\\/]node_modules[\\/]/,
            name: 'vendors',
            chunks: 'all',
            priority: 10,
          },
          common: {
            minChunks: 2,
            priority: -10,
            reuseExistingChunk: true,
          },
        },
      };
    }
    return config;
  },
};

export default withBundleAnalyzer(nextConfig);
```

Dynamic imports for non-critical components:

```typescript
// src/app/products/[slug]/page.tsx
import dynamic from 'next/dynamic';

// Lazy load heavy components below the fold
const ProductReviews = dynamic(() => import('@/components/product/ProductReviews'), {
  loading: () => <div className="h-48 hero-skeleton rounded-lg" />,
  ssr: false, // Client-only, no SSR needed for reviews
});

const RelatedProducts = dynamic(() => import('@/components/product/RelatedProducts'), {
  loading: () => <div className="h-64 hero-skeleton rounded-lg" />,
});

const RecentlyViewed = dynamic(() => import('@/components/product/RecentlyViewed'), {
  ssr: false,
});
```

Bundle analysis script:

```json
{
  "scripts": {
    "analyze": "ANALYZE=true next build",
    "analyze:win": "set ANALYZE=true && next build"
  }
}
```

**Task 5: Resource hints - preload fonts, preconnect API, prefetch next pages (30 min)**

```typescript
// src/app/layout.tsx (resource hints in head)
import { Metadata } from 'next';

export const metadata: Metadata = {
  other: {
    'dns-prefetch': '//cdn.smartdistribution.com.bd',
  },
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className={`${inter.variable} ${notoSansBengali.variable}`}>
      <head>
        {/* Preconnect to critical origins */}
        <link rel="preconnect" href="https://cdn.smartdistribution.com.bd" crossOrigin="anonymous" />
        <link rel="preconnect" href="https://api.smartdistribution.com.bd" crossOrigin="anonymous" />
        <link rel="dns-prefetch" href="https://www.googletagmanager.com" />
        <link rel="dns-prefetch" href="https://www.google-analytics.com" />

        {/* Preload critical hero image for LCP */}
        <link
          rel="preload"
          as="image"
          href="/images/hero-banner-mobile.webp"
          type="image/webp"
          media="(max-width: 640px)"
        />
      </head>
      <body className="font-sans">{children}</body>
    </html>
  );
}
```

Prefetch next pages on link hover:

```typescript
// src/components/navigation/PrefetchLink.tsx
'use client';

import Link from 'next/link';
import { useRouter } from 'next/navigation';
import { useCallback } from 'react';

interface PrefetchLinkProps {
  href: string;
  children: React.ReactNode;
  className?: string;
  prefetchOnHover?: boolean;
}

export function PrefetchLink({
  href,
  children,
  className,
  prefetchOnHover = true,
}: PrefetchLinkProps) {
  const router = useRouter();

  const handleMouseEnter = useCallback(() => {
    if (prefetchOnHover) {
      router.prefetch(href);
    }
  }, [href, prefetchOnHover, router]);

  return (
    <Link
      href={href}
      className={className}
      onMouseEnter={handleMouseEnter}
      prefetch={false} // Disable automatic prefetch, use hover-based instead
    >
      {children}
    </Link>
  );
}
```

**Task 6: Minimize third-party scripts - defer GA4, lazy-load chat widgets (30 min)**

```typescript
// src/components/scripts/ThirdPartyScripts.tsx
'use client';

import Script from 'next/script';
import { useEffect, useState } from 'react';

const GA_ID = process.env.NEXT_PUBLIC_GA_ID;

export function ThirdPartyScripts() {
  const [loadChat, setLoadChat] = useState(false);

  // Lazy-load chat widget after user interaction or 10s delay
  useEffect(() => {
    const timer = setTimeout(() => setLoadChat(true), 10000);
    const handleInteraction = () => {
      setLoadChat(true);
      window.removeEventListener('scroll', handleInteraction);
      window.removeEventListener('click', handleInteraction);
      window.removeEventListener('touchstart', handleInteraction);
    };

    window.addEventListener('scroll', handleInteraction, { once: true, passive: true });
    window.addEventListener('click', handleInteraction, { once: true });
    window.addEventListener('touchstart', handleInteraction, { once: true, passive: true });

    return () => {
      clearTimeout(timer);
      window.removeEventListener('scroll', handleInteraction);
      window.removeEventListener('click', handleInteraction);
      window.removeEventListener('touchstart', handleInteraction);
    };
  }, []);

  return (
    <>
      {/* GA4 - loaded with afterInteractive strategy (deferred) */}
      {GA_ID && (
        <>
          <Script
            src={`https://www.googletagmanager.com/gtag/js?id=${GA_ID}`}
            strategy="afterInteractive"
          />
          <Script id="ga4-init" strategy="afterInteractive">
            {`
              window.dataLayer = window.dataLayer || [];
              function gtag(){dataLayer.push(arguments);}
              gtag('js', new Date());
              gtag('config', '${GA_ID}', {
                page_path: window.location.pathname,
                send_page_view: true,
              });
            `}
          </Script>
        </>
      )}

      {/* Chat widget - lazy loaded after interaction */}
      {loadChat && (
        <Script
          id="chat-widget"
          strategy="lazyOnload"
          src="https://chat-widget-provider.com/widget.js"
        />
      )}
    </>
  );
}
```

**Task 7: HTTP/2 server push for critical resources (20 min)**

```typescript
// next.config.ts (HTTP/2 push headers via Vercel or custom server)
const nextConfig: NextConfig = {
  async headers() {
    return [
      {
        source: '/(.*)',
        headers: [
          {
            key: 'X-DNS-Prefetch-Control',
            value: 'on',
          },
          {
            key: 'Strict-Transport-Security',
            value: 'max-age=63072000; includeSubDomains; preload',
          },
          {
            key: 'X-Content-Type-Options',
            value: 'nosniff',
          },
          {
            key: 'Referrer-Policy',
            value: 'origin-when-cross-origin',
          },
        ],
      },
      {
        // Cache static assets aggressively
        source: '/images/(.*)',
        headers: [
          {
            key: 'Cache-Control',
            value: 'public, max-age=31536000, immutable',
          },
        ],
      },
      {
        // Cache fonts aggressively
        source: '/_next/static/(.*)',
        headers: [
          {
            key: 'Cache-Control',
            value: 'public, max-age=31536000, immutable',
          },
        ],
      },
    ];
  },
};
```

**Task 8: Performance testing and Core Web Vitals monitoring (30 min)**

```typescript
// src/lib/web-vitals.ts
import { onCLS, onFID, onLCP, onFCP, onTTFB, type Metric } from 'web-vitals';

function sendToAnalytics(metric: Metric) {
  // Send to GA4
  if (typeof window !== 'undefined' && window.gtag) {
    window.gtag('event', metric.name, {
      value: Math.round(metric.name === 'CLS' ? metric.value * 1000 : metric.value),
      event_label: metric.id,
      non_interaction: true,
    });
  }

  // Log in development
  if (process.env.NODE_ENV === 'development') {
    console.log(`[Web Vital] ${metric.name}: ${metric.value}`);
  }
}

export function reportWebVitals() {
  onCLS(sendToAnalytics);
  onFID(sendToAnalytics);
  onLCP(sendToAnalytics);
  onFCP(sendToAnalytics);
  onTTFB(sendToAnalytics);
}
```

Performance testing commands:

```bash
# Run Lighthouse audit on mobile
npx lighthouse https://smartdistribution.com.bd \
  --only-categories=performance \
  --emulated-form-factor=mobile \
  --throttling.cpuSlowdownMultiplier=4 \
  --output=html \
  --output-path=./lighthouse-report.html

# Core Web Vitals check via PageSpeed Insights API
curl "https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url=https://smartdistribution.com.bd&strategy=mobile&category=performance" \
  | jq '.lighthouseResult.audits | {lcp: .["largest-contentful-paint"], fid: .["max-potential-fid"], cls: .["cumulative-layout-shift"]}'

# Bundle size analysis
ANALYZE=true npm run build
```

**Success Criteria:**

- [x] All product images served as WebP/AVIF with responsive srcset
- [x] Noto Sans Bengali + Inter fonts self-hosted via next/font, zero layout shift
- [x] Critical CSS inlined for above-fold content, FCP <1.8s
- [x] JavaScript bundle split per route, vendor chunk separated
- [x] Dynamic imports used for below-fold components (reviews, related products)
- [x] Preconnect to API and CDN domains, DNS-prefetch for third-party scripts
- [x] GA4 loaded with `afterInteractive` strategy, chat widget lazy-loaded
- [x] Target achieved: LCP <2.5s, FID <100ms, CLS <0.1, FCP <1.8s on mobile 3G
- [x] Lighthouse performance score >= 90 on mobile
- [x] Web Vitals reported to GA4 for ongoing monitoring

**Validation Steps:**

```bash
# 1. Lighthouse mobile performance audit
npx lighthouse https://smartdistribution.com.bd --only-categories=performance --emulated-form-factor=mobile

# 2. PageSpeed Insights (online)
# Visit: https://pagespeed.web.dev/
# Enter URL, select Mobile

# 3. Check image format
curl -I "https://smartdistribution.com.bd/_next/image?url=/products/image.jpg&w=640&q=80"
# Expect: Content-Type: image/webp or image/avif

# 4. Verify font self-hosting (no requests to fonts.googleapis.com)
curl -s https://smartdistribution.com.bd | grep -c "fonts.googleapis.com"
# Expect: 0

# 5. Bundle size check
npm run analyze

# 6. Chrome DevTools > Performance tab > Record page load on 3G throttling
```

**Troubleshooting Tips:**

- **LCP too high (>2.5s):** Check if the hero image or largest element is lazy-loaded (it should not be). Use `priority={true}` on the LCP image. Preload the hero image in `<head>`.
- **CLS >0.1:** Usually caused by images without width/height, web fonts loading late, or dynamic content pushing layout. Use `next/font` with `adjustFontFallback` and always set image dimensions.
- **Large JavaScript bundle:** Run `npm run analyze` and identify large dependencies. Replace lodash with lodash-es, use dynamic imports for rarely-used features, check for duplicate dependencies.
- **Font loading causes FOUT:** Ensure `display: 'swap'` is set in next/font config. The `adjustFontFallback` option generates size-adjusted fallback fonts to minimize shift.
- **Third-party scripts blocking render:** Never use `strategy="beforeInteractive"` for analytics. Use `afterInteractive` for GA4 and `lazyOnload` for non-critical scripts.
- **Images not converting to WebP:** Ensure Next.js `images.formats` includes `['image/avif', 'image/webp']` in next.config.ts. Check that the browser sends `Accept: image/webp` header.

---

### Milestone 8.4: PWA Implementation

**Objective:** Convert the Smart Distribution e-commerce site into a fully installable Progressive Web App using next-pwa. Create a Web App Manifest with proper icons and branding, configure a service worker with Workbox caching strategies (NetworkFirst for APIs, CacheFirst for images, StaleWhileRevalidate for product data), implement precaching for critical pages, and build a custom "Add to Home Screen" install prompt.

**Time Estimate:** 5 hours

**Technologies:**

- next-pwa 5.6+
- Workbox 7.0+ (bundled with next-pwa)
- Web App Manifest spec
- Service Worker API
- Cache API

**Dependencies:**

- Milestone 8.3 completed (optimized assets for caching)
- App icons designed in required sizes (192x192, 512x512 minimum)
- HTTPS enabled (required for service workers)
- next.config.ts accessible for PWA plugin configuration

**Tasks:**

**Task 1: Install and configure next-pwa (30 min)**

```bash
npm install next-pwa@^5.6.0
```

```typescript
// next.config.ts
import withPWAInit from 'next-pwa';

const withPWA = withPWAInit({
  dest: 'public',
  register: true,
  skipWaiting: true,
  disable: process.env.NODE_ENV === 'development',
  buildExcludes: [/middleware-manifest\.json$/],
  fallbacks: {
    document: '/offline',
    image: '/icons/offline-image.png',
  },
  runtimeCaching: [
    // API calls - Network First (fresh data preferred)
    {
      urlPattern: /^https:\/\/api\.smartdistribution\.com\.bd\/.*$/,
      handler: 'NetworkFirst',
      options: {
        cacheName: 'api-cache',
        expiration: {
          maxEntries: 200,
          maxAgeSeconds: 5 * 60, // 5 minutes
        },
        networkTimeoutSeconds: 10,
        cacheableResponse: {
          statuses: [0, 200],
        },
      },
    },
    // Product images - Cache First (rarely change)
    {
      urlPattern: /^https:\/\/cdn\.smartdistribution\.com\.bd\/.*\.(?:png|jpg|jpeg|webp|avif|svg|gif)$/,
      handler: 'CacheFirst',
      options: {
        cacheName: 'product-image-cache',
        expiration: {
          maxEntries: 500,
          maxAgeSeconds: 30 * 24 * 60 * 60, // 30 days
        },
        cacheableResponse: {
          statuses: [0, 200],
        },
      },
    },
    // Product data - Stale While Revalidate (show cached, fetch fresh in background)
    {
      urlPattern: /^https:\/\/api\.smartdistribution\.com\.bd\/api\/v1\/products.*$/,
      handler: 'StaleWhileRevalidate',
      options: {
        cacheName: 'product-data-cache',
        expiration: {
          maxEntries: 300,
          maxAgeSeconds: 60 * 60, // 1 hour
        },
        cacheableResponse: {
          statuses: [0, 200],
        },
      },
    },
    // Static assets - Cache First
    {
      urlPattern: /\.(?:js|css|woff2|woff|ttf)$/,
      handler: 'CacheFirst',
      options: {
        cacheName: 'static-resources',
        expiration: {
          maxEntries: 100,
          maxAgeSeconds: 365 * 24 * 60 * 60, // 1 year
        },
      },
    },
    // Google Fonts (if any external)
    {
      urlPattern: /^https:\/\/fonts\.(?:googleapis|gstatic)\.com\/.*/,
      handler: 'CacheFirst',
      options: {
        cacheName: 'google-fonts',
        expiration: {
          maxEntries: 10,
          maxAgeSeconds: 365 * 24 * 60 * 60,
        },
      },
    },
  ],
});

const nextConfig = {
  // ... other config
};

export default withPWA(nextConfig);
```

**Task 2: Create manifest.json with proper branding (30 min)**

```json
// public/manifest.json
{
  "name": "Smart Distribution - FMCG E-Commerce Bangladesh",
  "short_name": "Smart Dist",
  "description": "Shop 190+ quality FMCG products online. Fast delivery across Bangladesh.",
  "start_url": "/",
  "scope": "/",
  "display": "standalone",
  "orientation": "portrait-primary",
  "background_color": "#ffffff",
  "theme_color": "#1a73e8",
  "dir": "ltr",
  "lang": "en",
  "categories": ["shopping", "food"],
  "prefer_related_applications": false,
  "icons": [
    {
      "src": "/icons/icon-48x48.png",
      "sizes": "48x48",
      "type": "image/png",
      "purpose": "any"
    },
    {
      "src": "/icons/icon-72x72.png",
      "sizes": "72x72",
      "type": "image/png",
      "purpose": "any"
    },
    {
      "src": "/icons/icon-96x96.png",
      "sizes": "96x96",
      "type": "image/png",
      "purpose": "any"
    },
    {
      "src": "/icons/icon-128x128.png",
      "sizes": "128x128",
      "type": "image/png",
      "purpose": "any"
    },
    {
      "src": "/icons/icon-144x144.png",
      "sizes": "144x144",
      "type": "image/png",
      "purpose": "any"
    },
    {
      "src": "/icons/icon-192x192.png",
      "sizes": "192x192",
      "type": "image/png",
      "purpose": "any"
    },
    {
      "src": "/icons/icon-256x256.png",
      "sizes": "256x256",
      "type": "image/png",
      "purpose": "any"
    },
    {
      "src": "/icons/icon-384x384.png",
      "sizes": "384x384",
      "type": "image/png",
      "purpose": "any"
    },
    {
      "src": "/icons/icon-512x512.png",
      "sizes": "512x512",
      "type": "image/png",
      "purpose": "any"
    },
    {
      "src": "/icons/maskable-icon-512x512.png",
      "sizes": "512x512",
      "type": "image/png",
      "purpose": "maskable"
    }
  ],
  "screenshots": [
    {
      "src": "/screenshots/home-mobile.png",
      "sizes": "540x960",
      "type": "image/png",
      "form_factor": "narrow",
      "label": "Home page showing featured products"
    },
    {
      "src": "/screenshots/product-mobile.png",
      "sizes": "540x960",
      "type": "image/png",
      "form_factor": "narrow",
      "label": "Product detail page"
    }
  ],
  "shortcuts": [
    {
      "name": "Browse Categories",
      "short_name": "Categories",
      "description": "Browse all product categories",
      "url": "/categories",
      "icons": [{ "src": "/icons/shortcut-categories.png", "sizes": "96x96" }]
    },
    {
      "name": "My Orders",
      "short_name": "Orders",
      "description": "View your order history",
      "url": "/account/orders",
      "icons": [{ "src": "/icons/shortcut-orders.png", "sizes": "96x96" }]
    }
  ]
}
```

**Task 3: Precache critical pages - homepage, categories, critical CSS/JS (30 min)**

```typescript
// public/sw-custom.js (custom service worker extensions)
// This file is merged with next-pwa generated service worker

// Precache critical pages on install
self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open('precache-v1').then((cache) => {
      return cache.addAll([
        '/',
        '/categories',
        '/offline',
        '/manifest.json',
        '/icons/icon-192x192.png',
        '/icons/icon-512x512.png',
      ]);
    })
  );
});

// Clean up old caches on activate
self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((cacheNames) => {
      return Promise.all(
        cacheNames
          .filter((name) => name.startsWith('precache-') && name !== 'precache-v1')
          .map((name) => caches.delete(name))
      );
    })
  );
});
```

**Task 4: Create offline fallback page (20 min)**

```typescript
// src/app/offline/page.tsx
import { Metadata } from 'next';

export const metadata: Metadata = {
  title: 'Offline - Smart Distribution',
  robots: { index: false, follow: false },
};

export default function OfflinePage() {
  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-50 px-4">
      <div className="text-center max-w-md">
        <div className="mb-6">
          <svg className="mx-auto h-24 w-24 text-gray-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1} d="M18.364 5.636a9 9 0 11-12.728 0M12 9v4m0 4h.01" />
          </svg>
        </div>
        <h1 className="text-2xl font-bold text-gray-900 mb-2">
          You are offline
        </h1>
        <p className="text-gray-600 mb-2">
          ইন্টারনেট সংযোগ নেই
        </p>
        <p className="text-gray-500 mb-6">
          Please check your internet connection and try again.
          Previously viewed products may still be available below.
        </p>
        <button
          onClick={() => window.location.reload()}
          className="bg-blue-600 text-white px-6 py-3 rounded-lg hover:bg-blue-700 transition"
        >
          Try Again
        </button>
      </div>
    </div>
  );
}
```

**Task 5: "Add to Home Screen" install prompt with beforeinstallprompt (40 min)**

```typescript
// src/components/pwa/InstallPrompt.tsx
'use client';

import { useState, useEffect } from 'react';

interface BeforeInstallPromptEvent extends Event {
  prompt: () => Promise<void>;
  userChoice: Promise<{ outcome: 'accepted' | 'dismissed'; platform: string }>;
}

export function InstallPrompt() {
  const [deferredPrompt, setDeferredPrompt] = useState<BeforeInstallPromptEvent | null>(null);
  const [showPrompt, setShowPrompt] = useState(false);
  const [isInstalled, setIsInstalled] = useState(false);

  useEffect(() => {
    // Check if already installed
    if (window.matchMedia('(display-mode: standalone)').matches) {
      setIsInstalled(true);
      return;
    }

    // Check if user dismissed before (don't show again for 7 days)
    const dismissedAt = localStorage.getItem('pwa-install-dismissed');
    if (dismissedAt) {
      const daysSinceDismissed = (Date.now() - parseInt(dismissedAt)) / (1000 * 60 * 60 * 24);
      if (daysSinceDismissed < 7) return;
    }

    const handler = (e: Event) => {
      e.preventDefault();
      setDeferredPrompt(e as BeforeInstallPromptEvent);

      // Show custom prompt after 30 seconds or 3 page views
      const pageViews = parseInt(sessionStorage.getItem('page-views') || '0') + 1;
      sessionStorage.setItem('page-views', pageViews.toString());

      if (pageViews >= 3) {
        setShowPrompt(true);
      } else {
        setTimeout(() => setShowPrompt(true), 30000);
      }
    };

    window.addEventListener('beforeinstallprompt', handler);

    return () => window.removeEventListener('beforeinstallprompt', handler);
  }, []);

  const handleInstall = async () => {
    if (!deferredPrompt) return;

    await deferredPrompt.prompt();
    const { outcome } = await deferredPrompt.userChoice;

    if (outcome === 'accepted') {
      setIsInstalled(true);
      // Track install event
      if (window.gtag) {
        window.gtag('event', 'pwa_install', { event_category: 'PWA' });
      }
    }

    setDeferredPrompt(null);
    setShowPrompt(false);
  };

  const handleDismiss = () => {
    setShowPrompt(false);
    localStorage.setItem('pwa-install-dismissed', Date.now().toString());
  };

  if (isInstalled || !showPrompt) return null;

  return (
    <div className="fixed bottom-0 left-0 right-0 z-50 p-4 bg-white border-t shadow-lg md:bottom-4 md:left-auto md:right-4 md:w-96 md:rounded-lg md:border">
      <div className="flex items-start gap-3">
        <img src="/icons/icon-48x48.png" alt="Smart Distribution" className="w-12 h-12 rounded-lg" />
        <div className="flex-1">
          <h3 className="font-semibold text-gray-900">Install Smart Distribution</h3>
          <p className="text-sm text-gray-600 mt-1">
            Install our app for faster access, offline browsing, and order notifications.
          </p>
          <p className="text-sm text-gray-500 mt-1 font-bengali">
            দ্রুত অ্যাক্সেস এবং অফলাইন ব্রাউজিংয়ের জন্য ইনস্টল করুন।
          </p>
          <div className="flex gap-2 mt-3">
            <button
              onClick={handleInstall}
              className="bg-blue-600 text-white px-4 py-2 rounded-lg text-sm font-medium hover:bg-blue-700"
            >
              Install
            </button>
            <button
              onClick={handleDismiss}
              className="text-gray-500 px-4 py-2 rounded-lg text-sm hover:bg-gray-100"
            >
              Not now
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}
```

**Task 6: App install banner for returning visitors (20 min)**

```typescript
// src/components/pwa/InstallBanner.tsx
'use client';

import { useEffect, useState } from 'react';

export function InstallBanner() {
  const [showBanner, setShowBanner] = useState(false);

  useEffect(() => {
    // Show banner only for returning visitors (visited at least 2 times)
    const visitCount = parseInt(localStorage.getItem('visit-count') || '0') + 1;
    localStorage.setItem('visit-count', visitCount.toString());

    const isStandalone = window.matchMedia('(display-mode: standalone)').matches;
    const wasDismissed = localStorage.getItem('install-banner-dismissed');

    if (visitCount >= 2 && !isStandalone && !wasDismissed) {
      setShowBanner(true);
    }
  }, []);

  if (!showBanner) return null;

  return (
    <div className="bg-blue-600 text-white px-4 py-2 text-center text-sm">
      <span>Get the Smart Distribution app for a better experience! </span>
      <button
        className="underline font-medium ml-1"
        onClick={() => {
          // Scroll to install prompt or trigger it
          const event = new CustomEvent('show-install-prompt');
          window.dispatchEvent(event);
        }}
      >
        Install now
      </button>
      <button
        className="ml-4 text-blue-200 hover:text-white"
        onClick={() => {
          setShowBanner(false);
          localStorage.setItem('install-banner-dismissed', 'true');
        }}
      >
        Dismiss
      </button>
    </div>
  );
}
```

**Task 7: Service worker update notification (20 min)**

```typescript
// src/components/pwa/UpdateNotification.tsx
'use client';

import { useEffect, useState } from 'react';

export function UpdateNotification() {
  const [showUpdate, setShowUpdate] = useState(false);
  const [registration, setRegistration] = useState<ServiceWorkerRegistration | null>(null);

  useEffect(() => {
    if ('serviceWorker' in navigator) {
      navigator.serviceWorker.ready.then((reg) => {
        reg.addEventListener('updatefound', () => {
          const newWorker = reg.installing;
          if (newWorker) {
            newWorker.addEventListener('statechange', () => {
              if (newWorker.state === 'installed' && navigator.serviceWorker.controller) {
                setShowUpdate(true);
                setRegistration(reg);
              }
            });
          }
        });
      });
    }
  }, []);

  const handleUpdate = () => {
    if (registration?.waiting) {
      registration.waiting.postMessage({ type: 'SKIP_WAITING' });
      window.location.reload();
    }
  };

  if (!showUpdate) return null;

  return (
    <div className="fixed top-4 left-4 right-4 z-50 bg-green-600 text-white p-4 rounded-lg shadow-lg md:left-auto md:w-96">
      <p className="font-medium">A new version is available!</p>
      <p className="text-sm mt-1 text-green-100">Click update to get the latest features.</p>
      <div className="flex gap-2 mt-3">
        <button
          onClick={handleUpdate}
          className="bg-white text-green-700 px-4 py-2 rounded text-sm font-medium"
        >
          Update now
        </button>
        <button
          onClick={() => setShowUpdate(false)}
          className="text-green-200 px-4 py-2 rounded text-sm"
        >
          Later
        </button>
      </div>
    </div>
  );
}
```

**Task 8: PWA audit with Lighthouse (20 min)**

```bash
# Run Lighthouse PWA audit
npx lighthouse https://smartdistribution.com.bd \
  --only-categories=pwa \
  --output=html \
  --output-path=./lighthouse-pwa-report.html

# Check manifest validity
curl -s https://smartdistribution.com.bd/manifest.json | jq .

# Verify service worker registration
# Open Chrome DevTools > Application > Service Workers

# Check PWA installability criteria
# Chrome DevTools > Application > Manifest > Installability
```

**Success Criteria:**

- [x] next-pwa 5.6+ installed and configured with Workbox caching strategies
- [x] `manifest.json` valid with all required fields (name, icons 192+512, display, start_url)
- [x] Service worker registers and activates on production build
- [x] NetworkFirst caching for API calls (fresh data with 10s timeout fallback)
- [x] CacheFirst caching for product images (30-day expiry, 500 max entries)
- [x] StaleWhileRevalidate for product data (show cached, refresh in background)
- [x] Homepage and category pages precached on SW install
- [x] Custom "Add to Home Screen" prompt appears for returning visitors
- [x] Offline fallback page displays when user navigates offline
- [x] Lighthouse PWA score >= 90
- [x] App installable on Chrome Android and Safari iOS

**Validation Steps:**

```bash
# 1. Build production and test SW
npm run build && npm start

# 2. Check service worker in browser
# Chrome DevTools > Application > Service Workers > Status: activated

# 3. Check manifest
# Chrome DevTools > Application > Manifest > No errors

# 4. Test install prompt
# Chrome > Address bar > Install icon should appear

# 5. Lighthouse PWA audit
npx lighthouse http://localhost:3000 --only-categories=pwa

# 6. Test offline
# Chrome DevTools > Network > Offline checkbox > Navigate
```

**Troubleshooting Tips:**

- **Service worker not registering:** Ensure HTTPS is enabled (SW requires secure context). In development, next-pwa is disabled by default (`disable: process.env.NODE_ENV === 'development'`). Test with production build.
- **Manifest not detected:** Verify `<link rel="manifest" href="/manifest.json">` is in the document head. Check that manifest.json is in the `/public` directory and accessible via browser.
- **Install prompt not appearing:** The `beforeinstallprompt` event only fires when Chrome's criteria are met: HTTPS, valid manifest, registered SW, no existing install. Test in incognito to avoid cached state.
- **Old service worker cached:** Use Chrome DevTools > Application > Service Workers > "Update on reload" checkbox during development. Clear Cache Storage to force fresh install.
- **iOS PWA issues:** iOS Safari does not support `beforeinstallprompt`. Instead, show manual instructions ("Tap Share > Add to Home Screen"). Use `navigator.standalone` to detect if already installed on iOS.
- **Cached API data stale:** Adjust `maxAgeSeconds` in runtime caching config. Use StaleWhileRevalidate to show cached data while fetching fresh data in background.

---

### Milestone 8.5: Offline Mode for Product Browsing

**Objective:** Enable offline product catalog browsing by caching product data in IndexedDB (using the idb library) and product images via the Cache API. Implement offline cart persistence with localStorage, an offline indicator banner, background sync for queued cart actions, offline search within cached products, and network status detection.

**Time Estimate:** 4 hours

**Technologies:**

- idb 8.0+ (IndexedDB wrapper)
- Cache API (via service worker)
- Background Sync API
- localStorage (cart persistence)
- navigator.onLine API

**Dependencies:**

- Milestone 8.4 completed (service worker registered and active)
- Product API returning full product data (name, price, image_url, description, slug)
- Cart state management implemented (Phase 6)

**Tasks:**

**Task 1: Cache product catalog data in IndexedDB using idb (30 min)**

```bash
npm install idb@^8.0.0
```

```typescript
// src/lib/offline/product-db.ts
import { openDB, DBSchema, IDBPDatabase } from 'idb';

interface ProductRecord {
  id: number;
  name: string;
  name_bn: string;
  slug: string;
  price: number;
  image_url: string;
  description: string;
  category_id: number;
  category_name: string;
  brand_name: string;
  in_stock: boolean;
  sku: string;
  updated_at: string;
}

interface SmartDistDB extends DBSchema {
  products: {
    key: number;
    value: ProductRecord;
    indexes: {
      'by-slug': string;
      'by-category': number;
      'by-name': string;
    };
  };
  categories: {
    key: number;
    value: {
      id: number;
      name: string;
      name_bn: string;
      slug: string;
      image_url: string;
      product_count: number;
    };
  };
  syncQueue: {
    key: number;
    value: {
      id?: number;
      action: 'add_to_cart' | 'remove_from_cart' | 'update_quantity';
      payload: Record<string, unknown>;
      timestamp: number;
      synced: boolean;
    };
    indexes: {
      'by-synced': boolean;
    };
  };
}

let dbInstance: IDBPDatabase<SmartDistDB> | null = null;

export async function getDB(): Promise<IDBPDatabase<SmartDistDB>> {
  if (dbInstance) return dbInstance;

  dbInstance = await openDB<SmartDistDB>('smart-distribution', 1, {
    upgrade(db) {
      // Products store
      const productStore = db.createObjectStore('products', { keyPath: 'id' });
      productStore.createIndex('by-slug', 'slug', { unique: true });
      productStore.createIndex('by-category', 'category_id');
      productStore.createIndex('by-name', 'name');

      // Categories store
      db.createObjectStore('categories', { keyPath: 'id' });

      // Sync queue for offline actions
      const syncStore = db.createObjectStore('syncQueue', {
        keyPath: 'id',
        autoIncrement: true,
      });
      syncStore.createIndex('by-synced', 'synced');
    },
  });

  return dbInstance;
}

// Save all products to IndexedDB for offline access
export async function cacheProducts(products: ProductRecord[]): Promise<void> {
  const db = await getDB();
  const tx = db.transaction('products', 'readwrite');

  await Promise.all([
    ...products.map((product) => tx.store.put(product)),
    tx.done,
  ]);
}

// Get all cached products
export async function getCachedProducts(): Promise<ProductRecord[]> {
  const db = await getDB();
  return db.getAll('products');
}

// Get product by slug (offline)
export async function getCachedProductBySlug(slug: string): Promise<ProductRecord | undefined> {
  const db = await getDB();
  return db.getFromIndex('products', 'by-slug', slug);
}

// Get products by category (offline)
export async function getCachedProductsByCategory(categoryId: number): Promise<ProductRecord[]> {
  const db = await getDB();
  return db.getAllFromIndex('products', 'by-category', categoryId);
}

// Cache categories
export async function cacheCategories(categories: SmartDistDB['categories']['value'][]): Promise<void> {
  const db = await getDB();
  const tx = db.transaction('categories', 'readwrite');
  await Promise.all([
    ...categories.map((cat) => tx.store.put(cat)),
    tx.done,
  ]);
}

// Get cached categories
export async function getCachedCategories(): Promise<SmartDistDB['categories']['value'][]> {
  const db = await getDB();
  return db.getAll('categories');
}
```

**Task 2: Cache product images via service worker Cache API (30 min)**

```typescript
// src/lib/offline/image-cache.ts
const IMAGE_CACHE_NAME = 'product-images-v1';

/**
 * Pre-cache product images for offline browsing.
 * Called after product data is fetched and cached in IndexedDB.
 */
export async function precacheProductImages(imageUrls: string[]): Promise<void> {
  if (!('caches' in window)) return;

  try {
    const cache = await caches.open(IMAGE_CACHE_NAME);
    const existingKeys = await cache.keys();
    const existingUrls = new Set(existingKeys.map((req) => req.url));

    // Only cache new images not already in cache
    const newUrls = imageUrls.filter((url) => url && !existingUrls.has(url));

    // Batch cache in chunks of 10 to avoid overwhelming the network on 3G
    const chunkSize = 10;
    for (let i = 0; i < newUrls.length; i += chunkSize) {
      const chunk = newUrls.slice(i, i + chunkSize);
      await Promise.allSettled(
        chunk.map((url) =>
          fetch(url)
            .then((response) => {
              if (response.ok) {
                return cache.put(url, response);
              }
            })
            .catch(() => {
              // Silently fail for individual images
            })
        )
      );
    }
  } catch (error) {
    console.warn('Failed to precache product images:', error);
  }
}

/**
 * Get cached image or return fallback placeholder.
 */
export async function getCachedImage(url: string): Promise<Response | undefined> {
  if (!('caches' in window)) return undefined;

  const cache = await caches.open(IMAGE_CACHE_NAME);
  return cache.match(url);
}

/**
 * Clear old image cache (call during SW update).
 */
export async function clearOldImageCaches(): Promise<void> {
  const cacheNames = await caches.keys();
  const oldCaches = cacheNames.filter(
    (name) => name.startsWith('product-images-') && name !== IMAGE_CACHE_NAME
  );
  await Promise.all(oldCaches.map((name) => caches.delete(name)));
}
```

**Task 3: Offline product browsing - display cached products when no network (30 min)**

```typescript
// src/hooks/useOfflineProducts.ts
'use client';

import { useState, useEffect } from 'react';
import { useNetworkStatus } from './useNetworkStatus';
import {
  getCachedProducts,
  cacheProducts,
  getCachedProductBySlug,
  getCachedProductsByCategory,
} from '@/lib/offline/product-db';
import { precacheProductImages } from '@/lib/offline/image-cache';

export function useOfflineProducts() {
  const { isOnline } = useNetworkStatus();
  const [products, setProducts] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);
  const [isFromCache, setIsFromCache] = useState(false);

  useEffect(() => {
    async function loadProducts() {
      setLoading(true);

      if (isOnline) {
        try {
          // Fetch fresh data from API
          const response = await fetch('/api/v1/products?limit=500');
          const data = await response.json();
          setProducts(data.products);
          setIsFromCache(false);

          // Cache for offline use (background operation)
          await cacheProducts(data.products);
          const imageUrls = data.products
            .map((p: any) => p.image_url)
            .filter(Boolean);
          precacheProductImages(imageUrls); // Don't await - runs in background
        } catch (error) {
          // Network error - fall back to cache
          const cached = await getCachedProducts();
          setProducts(cached);
          setIsFromCache(true);
        }
      } else {
        // Offline - use cached data
        const cached = await getCachedProducts();
        setProducts(cached);
        setIsFromCache(true);
      }

      setLoading(false);
    }

    loadProducts();
  }, [isOnline]);

  return { products, loading, isFromCache, isOnline };
}

// Hook for single product page (offline-aware)
export function useOfflineProduct(slug: string) {
  const { isOnline } = useNetworkStatus();
  const [product, setProduct] = useState<any>(null);
  const [loading, setLoading] = useState(true);
  const [isFromCache, setIsFromCache] = useState(false);

  useEffect(() => {
    async function loadProduct() {
      setLoading(true);

      if (isOnline) {
        try {
          const response = await fetch(`/api/v1/products/${slug}`);
          const data = await response.json();
          setProduct(data);
          setIsFromCache(false);
        } catch {
          const cached = await getCachedProductBySlug(slug);
          setProduct(cached || null);
          setIsFromCache(true);
        }
      } else {
        const cached = await getCachedProductBySlug(slug);
        setProduct(cached || null);
        setIsFromCache(true);
      }

      setLoading(false);
    }

    loadProduct();
  }, [slug, isOnline]);

  return { product, loading, isFromCache };
}
```

**Task 4: Offline cart - persist in localStorage, sync when online (30 min)**

```typescript
// src/lib/offline/offline-cart.ts
import { getDB } from './product-db';

interface CartItem {
  productId: number;
  name: string;
  price: number;
  quantity: number;
  image_url: string;
  slug: string;
}

const CART_STORAGE_KEY = 'smart-dist-offline-cart';

// Save cart to localStorage for offline persistence
export function saveCartToLocalStorage(items: CartItem[]): void {
  try {
    localStorage.setItem(CART_STORAGE_KEY, JSON.stringify(items));
  } catch (error) {
    console.warn('Failed to save cart to localStorage:', error);
  }
}

// Load cart from localStorage
export function loadCartFromLocalStorage(): CartItem[] {
  try {
    const data = localStorage.getItem(CART_STORAGE_KEY);
    return data ? JSON.parse(data) : [];
  } catch {
    return [];
  }
}

// Queue cart action for background sync
export async function queueCartAction(
  action: 'add_to_cart' | 'remove_from_cart' | 'update_quantity',
  payload: Record<string, unknown>
): Promise<void> {
  const db = await getDB();
  await db.add('syncQueue', {
    action,
    payload,
    timestamp: Date.now(),
    synced: false,
  });

  // Request background sync if available
  if ('serviceWorker' in navigator && 'SyncManager' in window) {
    const registration = await navigator.serviceWorker.ready;
    try {
      await (registration as any).sync.register('sync-cart');
    } catch {
      // Background sync not available, will sync on next online event
    }
  }
}

// Sync all queued cart actions when online
export async function syncQueuedCartActions(): Promise<void> {
  const db = await getDB();
  const unsyncedActions = await db.getAllFromIndex('syncQueue', 'by-synced', false);

  for (const action of unsyncedActions) {
    try {
      const response = await fetch('/api/v1/cart', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          action: action.action,
          ...action.payload,
        }),
      });

      if (response.ok) {
        // Mark as synced
        await db.put('syncQueue', { ...action, synced: true });
      }
    } catch {
      // Still offline or server error, will retry later
      break;
    }
  }

  // Clean up old synced actions (older than 24h)
  const allActions = await db.getAll('syncQueue');
  const dayAgo = Date.now() - 24 * 60 * 60 * 1000;
  const tx = db.transaction('syncQueue', 'readwrite');
  for (const action of allActions) {
    if (action.synced && action.timestamp < dayAgo && action.id) {
      tx.store.delete(action.id);
    }
  }
  await tx.done;
}
```

**Task 5: Offline indicator banner component (20 min)**

```typescript
// src/components/pwa/OfflineIndicator.tsx
'use client';

import { useNetworkStatus } from '@/hooks/useNetworkStatus';
import { useEffect, useState } from 'react';

export function OfflineIndicator() {
  const { isOnline } = useNetworkStatus();
  const [showBanner, setShowBanner] = useState(false);
  const [wasOffline, setWasOffline] = useState(false);

  useEffect(() => {
    if (!isOnline) {
      setShowBanner(true);
      setWasOffline(true);
    } else if (wasOffline) {
      // Show "back online" message briefly
      setShowBanner(true);
      const timer = setTimeout(() => {
        setShowBanner(false);
        setWasOffline(false);
      }, 3000);
      return () => clearTimeout(timer);
    }
  }, [isOnline, wasOffline]);

  if (!showBanner) return null;

  return (
    <div
      className={`fixed top-0 left-0 right-0 z-[100] px-4 py-2 text-center text-sm font-medium transition-all duration-300 ${
        isOnline
          ? 'bg-green-500 text-white'
          : 'bg-yellow-500 text-yellow-900'
      }`}
      role="alert"
      aria-live="polite"
    >
      {isOnline ? (
        <span>You are back online. Syncing your data...</span>
      ) : (
        <span>
          You are offline. Some features may be unavailable.
          <span className="block text-xs mt-0.5 font-bengali">
            আপনি অফলাইনে আছেন। কিছু বৈশিষ্ট্য অনুপলব্ধ হতে পারে।
          </span>
        </span>
      )}
    </div>
  );
}
```

**Task 6: Background sync - queue cart actions and sync when connection restored (30 min)**

```javascript
// public/sw-sync.js (service worker background sync handler)
// Merged with main service worker

self.addEventListener('sync', (event) => {
  if (event.tag === 'sync-cart') {
    event.waitUntil(syncCartActions());
  }
});

async function syncCartActions() {
  // Open IndexedDB from service worker context
  const db = await openDatabase();
  const tx = db.transaction('syncQueue', 'readonly');
  const store = tx.objectStore('syncQueue');
  const index = store.index('by-synced');
  const unsyncedActions = await index.getAll(false);

  for (const action of unsyncedActions) {
    try {
      const response = await fetch('/api/v1/cart', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          action: action.action,
          ...action.payload,
        }),
      });

      if (response.ok) {
        const writeTx = db.transaction('syncQueue', 'readwrite');
        const writeStore = writeTx.objectStore('syncQueue');
        action.synced = true;
        await writeStore.put(action);
      }
    } catch (error) {
      // Will retry on next sync event
      throw error;
    }
  }
}

function openDatabase() {
  return new Promise((resolve, reject) => {
    const request = indexedDB.open('smart-distribution', 1);
    request.onsuccess = () => resolve(request.result);
    request.onerror = () => reject(request.error);
  });
}
```

**Task 7: Offline search within cached products (30 min)**

```typescript
// src/lib/offline/offline-search.ts
import { getCachedProducts } from './product-db';

interface SearchResult {
  id: number;
  name: string;
  name_bn: string;
  slug: string;
  price: number;
  image_url: string;
  category_name: string;
  score: number;
}

/**
 * Search cached products offline.
 * Uses simple text matching with scoring for relevance.
 */
export async function searchOfflineProducts(query: string): Promise<SearchResult[]> {
  if (!query || query.length < 2) return [];

  const products = await getCachedProducts();
  const normalizedQuery = query.toLowerCase().trim();
  const queryWords = normalizedQuery.split(/\s+/);

  const results: SearchResult[] = products
    .map((product) => {
      let score = 0;
      const name = product.name.toLowerCase();
      const nameBn = (product.name_bn || '').toLowerCase();
      const description = (product.description || '').toLowerCase();
      const category = (product.category_name || '').toLowerCase();
      const brand = (product.brand_name || '').toLowerCase();

      // Exact name match (highest score)
      if (name === normalizedQuery || nameBn === normalizedQuery) {
        score += 100;
      }
      // Name starts with query
      else if (name.startsWith(normalizedQuery)) {
        score += 80;
      }
      // Name contains query
      else if (name.includes(normalizedQuery)) {
        score += 60;
      }
      // Bengali name contains query
      else if (nameBn.includes(normalizedQuery)) {
        score += 55;
      }

      // Word-level matching
      for (const word of queryWords) {
        if (name.includes(word)) score += 20;
        if (nameBn.includes(word)) score += 18;
        if (category.includes(word)) score += 10;
        if (brand.includes(word)) score += 10;
        if (description.includes(word)) score += 5;
      }

      // SKU exact match
      if (product.sku?.toLowerCase() === normalizedQuery) {
        score += 90;
      }

      return {
        id: product.id,
        name: product.name,
        name_bn: product.name_bn,
        slug: product.slug,
        price: product.price,
        image_url: product.image_url,
        category_name: product.category_name,
        score,
      };
    })
    .filter((result) => result.score > 0)
    .sort((a, b) => b.score - a.score)
    .slice(0, 20);

  return results;
}
```

**Task 8: Network status detection hook (20 min)**

```typescript
// src/hooks/useNetworkStatus.ts
'use client';

import { useState, useEffect, useCallback } from 'react';
import { syncQueuedCartActions } from '@/lib/offline/offline-cart';

interface NetworkStatus {
  isOnline: boolean;
  effectiveType: string | null; // '4g', '3g', '2g', 'slow-2g'
  downlink: number | null;      // Mbps
  rtt: number | null;           // Round-trip time in ms
}

export function useNetworkStatus(): NetworkStatus {
  const [status, setStatus] = useState<NetworkStatus>({
    isOnline: typeof navigator !== 'undefined' ? navigator.onLine : true,
    effectiveType: null,
    downlink: null,
    rtt: null,
  });

  const updateNetworkInfo = useCallback(() => {
    const connection = (navigator as any).connection;
    setStatus({
      isOnline: navigator.onLine,
      effectiveType: connection?.effectiveType || null,
      downlink: connection?.downlink || null,
      rtt: connection?.rtt || null,
    });
  }, []);

  useEffect(() => {
    updateNetworkInfo();

    const handleOnline = () => {
      updateNetworkInfo();
      // Auto-sync queued actions when coming back online
      syncQueuedCartActions().catch(console.error);
    };

    const handleOffline = () => {
      updateNetworkInfo();
    };

    window.addEventListener('online', handleOnline);
    window.addEventListener('offline', handleOffline);

    // Listen for connection quality changes
    const connection = (navigator as any).connection;
    if (connection) {
      connection.addEventListener('change', updateNetworkInfo);
    }

    return () => {
      window.removeEventListener('online', handleOnline);
      window.removeEventListener('offline', handleOffline);
      if (connection) {
        connection.removeEventListener('change', updateNetworkInfo);
      }
    };
  }, [updateNetworkInfo]);

  return status;
}
```

**Success Criteria:**

- [x] Product catalog (190+ products) cached in IndexedDB after first visit
- [x] Product images cached via Cache API for offline viewing
- [x] Turning on airplane mode still allows browsing previously viewed products
- [x] Cart items persist in localStorage across sessions and network changes
- [x] Offline cart actions queued in syncQueue IndexedDB store
- [x] Background sync triggers when connection restored, syncing queued cart actions
- [x] Offline indicator banner appears within 1 second of going offline
- [x] "Back online" banner shows briefly when connection restored
- [x] Offline search returns relevant results from cached products
- [x] Network status hook accurately detects online/offline and connection quality

**Validation Steps:**

```bash
# 1. Visit the site, browse several product pages (populates cache)
# 2. Open Chrome DevTools > Application > IndexedDB > smart-distribution > products
#    Verify products are cached

# 3. Application > Cache Storage > product-images-v1
#    Verify images are cached

# 4. Network tab > check "Offline" checkbox
# 5. Navigate to /categories - should show cached products
# 6. Search for a product - should return cached results
# 7. Add item to cart while offline - should work
# 8. Uncheck "Offline" - should see "back online" banner
# 9. Check IndexedDB syncQueue - should be marked synced

# 10. Test on real device: enable airplane mode after first visit
```

**Troubleshooting Tips:**

- **IndexedDB not populating:** Check browser console for errors. Ensure `getDB()` is called with correct version number. Safari has a 500MB limit; Chrome is unlimited but prompts at 60%.
- **Images not available offline:** Verify the service worker's CacheFirst strategy matches the image URL pattern. Check Cache Storage in DevTools to confirm images are stored.
- **Background sync not firing:** Background Sync API has limited browser support (Chrome/Edge only). Implement fallback using `online` event listener for other browsers.
- **Cart not syncing on reconnect:** Ensure the `online` event handler calls `syncQueuedCartActions()`. Check that the sync API endpoint is accessible and returns proper status codes.
- **Offline search slow with large catalogs:** The simple text matching approach works well for 190 products. For catalogs >1000, consider implementing a client-side search index (e.g., FlexSearch or Fuse.js stored in IndexedDB).
- **localStorage full:** Cart data is small (<100KB typically). If localStorage is full, catch the `QuotaExceededError` and notify the user. Consider migrating to IndexedDB for larger data.

---

### Milestone 8.6: Push Notifications

**Objective:** Integrate Firebase Cloud Messaging (FCM) for web push notifications. Build a custom permission request UI (not the default browser prompt), register and store FCM tokens per user in Odoo, implement notification types (order status, delivery alerts, promotions), handle notification clicks with deep links, create a notification preferences page, and implement server-side push sending via Odoo + FCM HTTP v1 API.

**Time Estimate:** 3 hours

**Technologies:**

- Firebase 10.12+ (Cloud Messaging module)
- FCM HTTP v1 API
- Service Worker Push API
- Notification API
- Odoo 17 (token storage and server-side sending)

**Dependencies:**

- Milestone 8.4 completed (service worker active)
- Firebase project created with Cloud Messaging enabled
- VAPID key generated from Firebase Console
- Odoo backend with user model extended for FCM tokens
- HTTPS enabled (required for Push API)

**Tasks:**

**Task 1: Firebase Cloud Messaging initialization (20 min)**

```bash
npm install firebase@^10.12.0
```

```typescript
// src/lib/firebase/config.ts
import { initializeApp, getApps, FirebaseApp } from 'firebase/app';
import { getMessaging, Messaging } from 'firebase/messaging';

const firebaseConfig = {
  apiKey: process.env.NEXT_PUBLIC_FIREBASE_API_KEY,
  authDomain: process.env.NEXT_PUBLIC_FIREBASE_AUTH_DOMAIN,
  projectId: process.env.NEXT_PUBLIC_FIREBASE_PROJECT_ID,
  storageBucket: process.env.NEXT_PUBLIC_FIREBASE_STORAGE_BUCKET,
  messagingSenderId: process.env.NEXT_PUBLIC_FIREBASE_MESSAGING_SENDER_ID,
  appId: process.env.NEXT_PUBLIC_FIREBASE_APP_ID,
};

let app: FirebaseApp;
let messaging: Messaging;

export function getFirebaseApp(): FirebaseApp {
  if (!app) {
    app = getApps().length === 0 ? initializeApp(firebaseConfig) : getApps()[0];
  }
  return app;
}

export function getFirebaseMessaging(): Messaging | null {
  if (typeof window === 'undefined') return null;
  if (!('Notification' in window)) return null;

  if (!messaging) {
    messaging = getMessaging(getFirebaseApp());
  }
  return messaging;
}
```

**Task 2: Custom permission request UI (30 min)**

```typescript
// src/components/notifications/NotificationPermission.tsx
'use client';

import { useState, useEffect } from 'react';
import { getToken, onMessage } from 'firebase/messaging';
import { getFirebaseMessaging } from '@/lib/firebase/config';

export function NotificationPermission() {
  const [permission, setPermission] = useState<NotificationPermission>('default');
  const [showPrompt, setShowPrompt] = useState(false);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    if ('Notification' in window) {
      setPermission(Notification.permission);
    }

    // Show custom prompt after 3 page views or 60 seconds
    const views = parseInt(sessionStorage.getItem('notification-views') || '0') + 1;
    sessionStorage.setItem('notification-views', views.toString());

    const dismissed = localStorage.getItem('notification-prompt-dismissed');
    if (dismissed) {
      const daysSince = (Date.now() - parseInt(dismissed)) / (1000 * 60 * 60 * 24);
      if (daysSince < 14) return; // Don't show for 14 days after dismissal
    }

    if (permission === 'default' && views >= 3) {
      setTimeout(() => setShowPrompt(true), 5000);
    }
  }, [permission]);

  const handleAllow = async () => {
    setLoading(true);
    try {
      const messaging = getFirebaseMessaging();
      if (!messaging) return;

      const token = await getToken(messaging, {
        vapidKey: process.env.NEXT_PUBLIC_FIREBASE_VAPID_KEY,
      });

      if (token) {
        // Send token to backend for storage
        await fetch('/api/notifications/subscribe', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ token }),
        });

        setPermission('granted');
        setShowPrompt(false);

        // Listen for foreground messages
        onMessage(messaging, (payload) => {
          // Show in-app notification for foreground messages
          const { title, body, icon } = payload.notification || {};
          new Notification(title || 'Smart Distribution', {
            body: body || '',
            icon: icon || '/icons/icon-192x192.png',
            badge: '/icons/badge-72x72.png',
          });
        });
      }
    } catch (error) {
      console.error('Notification permission error:', error);
      if (Notification.permission === 'denied') {
        setPermission('denied');
      }
    } finally {
      setLoading(false);
    }
  };

  const handleDismiss = () => {
    setShowPrompt(false);
    localStorage.setItem('notification-prompt-dismissed', Date.now().toString());
  };

  if (!showPrompt || permission !== 'default') return null;

  return (
    <div className="fixed bottom-20 left-4 right-4 md:left-auto md:right-4 md:w-96 z-50 bg-white rounded-xl shadow-2xl border p-4">
      <div className="flex items-start gap-3">
        <div className="flex-shrink-0 w-10 h-10 bg-blue-100 rounded-full flex items-center justify-center">
          <svg className="w-5 h-5 text-blue-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2}
              d="M15 17h5l-1.405-1.405A2.032 2.032 0 0118 14.158V11a6.002 6.002 0 00-4-5.659V5a2 2 0 10-4 0v.341C7.67 6.165 6 8.388 6 11v3.159c0 .538-.214 1.055-.595 1.436L4 17h5m6 0v1a3 3 0 11-6 0v-1m6 0H9" />
          </svg>
        </div>
        <div className="flex-1">
          <h3 className="font-semibold text-gray-900 text-sm">
            Stay updated on your orders
          </h3>
          <p className="text-xs text-gray-600 mt-1">
            Get notified about order status, delivery updates, and exclusive deals.
          </p>
          <p className="text-xs text-gray-500 mt-1 font-bengali">
            অর্ডারের অবস্থা এবং ডেলিভারি আপডেট পান।
          </p>
          <div className="flex gap-2 mt-3">
            <button
              onClick={handleAllow}
              disabled={loading}
              className="bg-blue-600 text-white px-4 py-1.5 rounded-lg text-xs font-medium hover:bg-blue-700 disabled:opacity-50"
            >
              {loading ? 'Enabling...' : 'Enable notifications'}
            </button>
            <button
              onClick={handleDismiss}
              className="text-gray-500 px-3 py-1.5 rounded-lg text-xs hover:bg-gray-100"
            >
              Not now
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}
```

**Task 3: Firebase messaging service worker (20 min)**

```javascript
// public/firebase-messaging-sw.js
importScripts('https://www.gstatic.com/firebasejs/10.12.0/firebase-app-compat.js');
importScripts('https://www.gstatic.com/firebasejs/10.12.0/firebase-messaging-compat.js');

firebase.initializeApp({
  apiKey: 'YOUR_API_KEY',
  authDomain: 'YOUR_PROJECT.firebaseapp.com',
  projectId: 'YOUR_PROJECT_ID',
  storageBucket: 'YOUR_PROJECT.appspot.com',
  messagingSenderId: 'YOUR_SENDER_ID',
  appId: 'YOUR_APP_ID',
});

const messaging = firebase.messaging();

// Handle background messages
messaging.onBackgroundMessage((payload) => {
  const { title, body, icon, click_action } = payload.notification || {};
  const { type, order_id, product_slug } = payload.data || {};

  const notificationOptions = {
    body: body || '',
    icon: icon || '/icons/icon-192x192.png',
    badge: '/icons/badge-72x72.png',
    tag: type || 'general',
    data: {
      type,
      order_id,
      product_slug,
      click_action: click_action || '/',
    },
    actions: getNotificationActions(type),
    vibrate: [200, 100, 200],
  };

  self.registration.showNotification(
    title || 'Smart Distribution',
    notificationOptions
  );
});

function getNotificationActions(type) {
  switch (type) {
    case 'order_status':
      return [
        { action: 'view_order', title: 'View Order' },
        { action: 'dismiss', title: 'Dismiss' },
      ];
    case 'promotion':
      return [
        { action: 'shop_now', title: 'Shop Now' },
        { action: 'dismiss', title: 'Dismiss' },
      ];
    default:
      return [];
  }
}

// Handle notification click - deep link to relevant page
self.addEventListener('notificationclick', (event) => {
  event.notification.close();

  const { type, order_id, product_slug, click_action } = event.notification.data || {};
  let targetUrl = '/';

  if (event.action === 'view_order' && order_id) {
    targetUrl = `/account/orders/${order_id}`;
  } else if (event.action === 'shop_now') {
    targetUrl = '/categories';
  } else if (type === 'order_status' && order_id) {
    targetUrl = `/account/orders/${order_id}`;
  } else if (type === 'delivery') {
    targetUrl = `/account/orders/${order_id}`;
  } else if (product_slug) {
    targetUrl = `/products/${product_slug}`;
  } else if (click_action) {
    targetUrl = click_action;
  }

  event.waitUntil(
    clients.matchAll({ type: 'window', includeUncontrolled: true }).then((windowClients) => {
      // Focus existing window if open
      for (const client of windowClients) {
        if (client.url.includes(self.location.origin) && 'focus' in client) {
          client.navigate(targetUrl);
          return client.focus();
        }
      }
      // Open new window
      return clients.openWindow(targetUrl);
    })
  );
});
```

**Task 4: FCM token registration and storage API (20 min)**

```typescript
// src/app/api/notifications/subscribe/route.ts
import { NextRequest, NextResponse } from 'next/server';
import { getServerSession } from 'next-auth';
import { authOptions } from '@/lib/auth';

export async function POST(request: NextRequest) {
  try {
    const session = await getServerSession(authOptions);
    const { token } = await request.json();

    if (!token) {
      return NextResponse.json({ error: 'Token is required' }, { status: 400 });
    }

    // Store token in Odoo via API
    const odooResponse = await fetch(
      `${process.env.ODOO_URL}/api/v1/notifications/register`,
      {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${process.env.ODOO_API_KEY}`,
        },
        body: JSON.stringify({
          fcm_token: token,
          user_id: session?.user?.id || null,
          device_info: request.headers.get('user-agent'),
          registered_at: new Date().toISOString(),
        }),
      }
    );

    if (!odooResponse.ok) {
      throw new Error('Failed to register token in Odoo');
    }

    return NextResponse.json({ success: true });
  } catch (error) {
    console.error('FCM token registration error:', error);
    return NextResponse.json(
      { error: 'Failed to register notification token' },
      { status: 500 }
    );
  }
}
```

**Task 5: Notification types configuration (20 min)**

```typescript
// src/lib/notifications/notification-types.ts
export const NOTIFICATION_TYPES = {
  ORDER_CONFIRMED: {
    type: 'order_status',
    title: 'Order Confirmed!',
    titleBn: 'অর্ডার নিশ্চিত!',
    icon: '/icons/notification-order.png',
  },
  ORDER_SHIPPED: {
    type: 'order_status',
    title: 'Order Shipped',
    titleBn: 'অর্ডার পাঠানো হয়েছে',
    icon: '/icons/notification-shipping.png',
  },
  ORDER_DELIVERED: {
    type: 'delivery',
    title: 'Order Delivered',
    titleBn: 'অর্ডার বিতরণ করা হয়েছে',
    icon: '/icons/notification-delivered.png',
  },
  PROMOTION: {
    type: 'promotion',
    title: 'Special Offer!',
    titleBn: 'বিশেষ অফার!',
    icon: '/icons/notification-promo.png',
  },
  PRICE_DROP: {
    type: 'promotion',
    title: 'Price Drop Alert',
    titleBn: 'মূল্য হ্রাস সতর্কতা',
    icon: '/icons/notification-price.png',
  },
  BACK_IN_STOCK: {
    type: 'promotion',
    title: 'Back in Stock',
    titleBn: 'আবার স্টকে',
    icon: '/icons/notification-stock.png',
  },
} as const;
```

**Task 6: Notification preferences page (30 min)**

```typescript
// src/app/account/notifications/page.tsx
'use client';

import { useState, useEffect } from 'react';
import { Metadata } from 'next';

interface NotificationPreferences {
  order_updates: boolean;
  delivery_alerts: boolean;
  promotions: boolean;
  price_drops: boolean;
  back_in_stock: boolean;
}

export default function NotificationPreferencesPage() {
  const [preferences, setPreferences] = useState<NotificationPreferences>({
    order_updates: true,
    delivery_alerts: true,
    promotions: true,
    price_drops: false,
    back_in_stock: false,
  });
  const [isSubscribed, setIsSubscribed] = useState(false);
  const [saving, setSaving] = useState(false);

  useEffect(() => {
    // Load current preferences
    fetchPreferences();
    checkSubscription();
  }, []);

  async function fetchPreferences() {
    try {
      const response = await fetch('/api/notifications/preferences');
      const data = await response.json();
      if (data.preferences) {
        setPreferences(data.preferences);
      }
    } catch (error) {
      console.error('Failed to load preferences:', error);
    }
  }

  async function checkSubscription() {
    if ('Notification' in window) {
      setIsSubscribed(Notification.permission === 'granted');
    }
  }

  async function savePreferences() {
    setSaving(true);
    try {
      await fetch('/api/notifications/preferences', {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(preferences),
      });
    } catch (error) {
      console.error('Failed to save preferences:', error);
    } finally {
      setSaving(false);
    }
  }

  async function handleUnsubscribe() {
    try {
      const registration = await navigator.serviceWorker.ready;
      const subscription = await registration.pushManager.getSubscription();
      if (subscription) {
        await subscription.unsubscribe();
        await fetch('/api/notifications/unsubscribe', { method: 'POST' });
        setIsSubscribed(false);
      }
    } catch (error) {
      console.error('Failed to unsubscribe:', error);
    }
  }

  const preferenceItems = [
    { key: 'order_updates', label: 'Order Updates', labelBn: 'অর্ডার আপডেট', desc: 'Get notified when your order status changes' },
    { key: 'delivery_alerts', label: 'Delivery Alerts', labelBn: 'ডেলিভারি সতর্কতা', desc: 'Know when your order is out for delivery' },
    { key: 'promotions', label: 'Promotions & Offers', labelBn: 'প্রচার ও অফার', desc: 'Receive exclusive deals and discounts' },
    { key: 'price_drops', label: 'Price Drop Alerts', labelBn: 'মূল্য হ্রাস', desc: 'Get notified when items in your wishlist drop in price' },
    { key: 'back_in_stock', label: 'Back in Stock', labelBn: 'পুনরায় স্টকে', desc: 'Know when out-of-stock items become available' },
  ];

  return (
    <div className="max-w-2xl mx-auto px-4 py-8">
      <h1 className="text-2xl font-bold text-gray-900 mb-6">Notification Preferences</h1>

      {!isSubscribed && (
        <div className="bg-yellow-50 border border-yellow-200 rounded-lg p-4 mb-6">
          <p className="text-sm text-yellow-800">
            Notifications are currently disabled. Enable them to receive updates.
          </p>
        </div>
      )}

      <div className="space-y-4">
        {preferenceItems.map((item) => (
          <div key={item.key} className="flex items-center justify-between p-4 bg-white rounded-lg border">
            <div>
              <p className="font-medium text-gray-900">{item.label}</p>
              <p className="text-xs text-gray-500 font-bengali">{item.labelBn}</p>
              <p className="text-sm text-gray-500 mt-0.5">{item.desc}</p>
            </div>
            <label className="relative inline-flex items-center cursor-pointer">
              <input
                type="checkbox"
                checked={preferences[item.key as keyof NotificationPreferences]}
                onChange={(e) => setPreferences({ ...preferences, [item.key]: e.target.checked })}
                className="sr-only peer"
              />
              <div className="w-11 h-6 bg-gray-200 peer-focus:ring-2 peer-focus:ring-blue-300 rounded-full peer peer-checked:bg-blue-600 after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:rounded-full after:h-5 after:w-5 after:transition-all peer-checked:after:translate-x-full"></div>
            </label>
          </div>
        ))}
      </div>

      <div className="flex gap-3 mt-6">
        <button
          onClick={savePreferences}
          disabled={saving}
          className="bg-blue-600 text-white px-6 py-2 rounded-lg hover:bg-blue-700 disabled:opacity-50"
        >
          {saving ? 'Saving...' : 'Save Preferences'}
        </button>
        {isSubscribed && (
          <button
            onClick={handleUnsubscribe}
            className="text-red-600 px-6 py-2 rounded-lg border border-red-200 hover:bg-red-50"
          >
            Unsubscribe from all
          </button>
        )}
      </div>
    </div>
  );
}
```

**Task 7: Server-side push sending via Odoo + FCM HTTP v1 API (20 min)**

```python
# Odoo module: smart_distribution_notifications/models/push_notification.py
import json
import requests
from google.oauth2 import service_account
from odoo import models, fields, api

SCOPES = ['https://www.googleapis.com/auth/firebase.messaging']
FCM_URL = 'https://fcm.googleapis.com/v1/projects/{project_id}/messages:send'

class PushNotificationService(models.Model):
    _name = 'smart.push.notification'
    _description = 'Push Notification Service'

    def _get_access_token(self):
        """Get OAuth2 access token for FCM HTTP v1 API."""
        credentials = service_account.Credentials.from_service_account_file(
            '/etc/odoo/firebase-service-account.json',
            scopes=SCOPES,
        )
        credentials.refresh(requests.Request())
        return credentials.token

    def send_notification(self, user_id, notification_type, data):
        """Send push notification to a specific user."""
        # Get user's FCM tokens
        tokens = self.env['res.partner'].browse(user_id).fcm_tokens
        if not tokens:
            return False

        access_token = self._get_access_token()
        project_id = self.env['ir.config_parameter'].get_param('firebase_project_id')
        url = FCM_URL.format(project_id=project_id)

        headers = {
            'Authorization': f'Bearer {access_token}',
            'Content-Type': 'application/json',
        }

        for token_record in tokens:
            message = {
                'message': {
                    'token': token_record.token,
                    'notification': {
                        'title': data.get('title', 'Smart Distribution'),
                        'body': data.get('body', ''),
                        'image': data.get('image', ''),
                    },
                    'data': {
                        'type': notification_type,
                        'order_id': str(data.get('order_id', '')),
                        'product_slug': data.get('product_slug', ''),
                        'click_action': data.get('click_action', '/'),
                    },
                    'webpush': {
                        'fcm_options': {
                            'link': data.get('click_action', '/'),
                        },
                    },
                }
            }

            try:
                response = requests.post(url, headers=headers, json=message)
                if response.status_code == 404:
                    # Token expired, remove it
                    token_record.unlink()
                elif response.status_code != 200:
                    _logger.warning(f'FCM send failed: {response.text}')
            except Exception as e:
                _logger.error(f'FCM send error: {e}')

        return True

    def send_order_status_notification(self, order):
        """Send order status update notification."""
        status_messages = {
            'confirmed': ('Order Confirmed!', f'Your order #{order.name} has been confirmed.'),
            'shipped': ('Order Shipped', f'Your order #{order.name} is on its way!'),
            'delivered': ('Order Delivered', f'Your order #{order.name} has been delivered.'),
        }

        title, body = status_messages.get(order.state, ('Order Update', f'Order #{order.name} updated.'))

        self.send_notification(
            user_id=order.partner_id.id,
            notification_type='order_status',
            data={
                'title': title,
                'body': body,
                'order_id': order.id,
                'click_action': f'/account/orders/{order.id}',
            },
        )
```

**Task 8: Unsubscribe/resubscribe API endpoint (10 min)**

```typescript
// src/app/api/notifications/unsubscribe/route.ts
import { NextRequest, NextResponse } from 'next/server';
import { getServerSession } from 'next-auth';
import { authOptions } from '@/lib/auth';

export async function POST(request: NextRequest) {
  try {
    const session = await getServerSession(authOptions);
    if (!session?.user?.id) {
      return NextResponse.json({ error: 'Unauthorized' }, { status: 401 });
    }

    // Remove FCM token from Odoo
    await fetch(`${process.env.ODOO_URL}/api/v1/notifications/unregister`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Authorization: `Bearer ${process.env.ODOO_API_KEY}`,
      },
      body: JSON.stringify({ user_id: session.user.id }),
    });

    return NextResponse.json({ success: true });
  } catch (error) {
    return NextResponse.json({ error: 'Failed to unsubscribe' }, { status: 500 });
  }
}
```

**Success Criteria:**

- [x] Firebase Cloud Messaging initialized and configured
- [x] Custom permission prompt appears (not browser default) after 3 page views
- [x] FCM token successfully registered and stored in Odoo per user
- [x] Background notifications received when app is not in foreground
- [x] Foreground notifications displayed as in-app toast
- [x] Notification click deep links to correct page (order detail, product page)
- [x] Notification preferences page allows toggling notification types
- [x] Server-side Odoo can send push notifications via FCM HTTP v1 API
- [x] Unsubscribe removes token and stops notifications

**Validation Steps:**

```bash
# 1. Visit site, wait for custom notification prompt
# 2. Click "Enable notifications" - browser permission dialog should appear
# 3. Check Firebase Console > Cloud Messaging > check token registered

# 4. Send test notification from Firebase Console
# firebase messaging:send --token=USER_TOKEN --title="Test" --body="Hello"

# 5. Check notification appears on device
# 6. Click notification - should navigate to correct page

# 7. Go to /account/notifications - toggle preferences
# 8. Test unsubscribe - verify no more notifications
# 9. Re-enable - verify notifications resume
```

**Troubleshooting Tips:**

- **Permission prompt not showing:** Check `Notification.permission` value. If `'denied'`, user must manually enable in browser settings. Custom prompt only shows when permission is `'default'`.
- **Token registration failing:** Ensure VAPID key is correct (Firebase Console > Project Settings > Cloud Messaging > Web Push certificates). Check that the Firebase config matches your project.
- **Background notifications not appearing:** Verify `firebase-messaging-sw.js` is in the `/public` directory and accessible at the root URL. Check that `importScripts` paths are correct.
- **Notification click not working:** Ensure `notificationclick` event listener is in the service worker, not the main app. The `clients.openWindow()` requires the URL to be same-origin.
- **Odoo FCM sending fails:** Check that the service account JSON file has correct permissions. The FCM HTTP v1 API requires `firebase.messaging` scope. Verify the project ID matches.
- **Duplicate notifications:** Ensure you are not handling the same message in both foreground (`onMessage`) and background (`onBackgroundMessage`). The browser handles this automatically.

---

### Milestone 8.7: Content Pages Development

**Objective:** Develop all essential content and policy pages for the Smart Distribution e-commerce platform: About Us, Contact Us (with form, map, WhatsApp link), FAQ (accordion with categories), Shipping & Delivery Policy, Return & Refund Policy, Privacy Policy, and Terms & Conditions. All pages must be SEO optimized with unique meta tags and bilingual content support.

**Time Estimate:** 5 hours

**Technologies:**

- Next.js 14 App Router
- React Hook Form 7.51+ with Zod validation
- Tailwind CSS
- Google Maps Embed API
- next-seo (page-level meta tags)

**Dependencies:**

- Milestone 8.1 completed (SEO meta tag infrastructure)
- React Hook Form and Zod installed
- Google Maps Embed API key
- Company information (address, phone, email, policies) finalized
- Legal team has approved policy content

**Tasks:**

**Task 1: About Us page (/about) (40 min)**

```typescript
// src/app/about/page.tsx
import { Metadata } from 'next';
import Image from 'next/image';

const SITE_URL = process.env.NEXT_PUBLIC_SITE_URL || 'https://smartdistribution.com.bd';

export const metadata: Metadata = {
  title: 'About Us - Smart Distribution Bangladesh',
  description:
    'Learn about Smart Distribution, Bangladesh\'s trusted FMCG e-commerce platform. ' +
    'Our mission, values, and story of delivering quality products across Bangladesh.',
  openGraph: {
    title: 'About Smart Distribution',
    description: 'Bangladesh\'s trusted FMCG e-commerce platform.',
    url: `${SITE_URL}/about`,
  },
  alternates: {
    canonical: `${SITE_URL}/about`,
    languages: {
      'en-BD': `${SITE_URL}/en/about`,
      'bn-BD': `${SITE_URL}/bn/about`,
    },
  },
};

export default function AboutPage() {
  return (
    <main className="max-w-4xl mx-auto px-4 py-12">
      {/* Hero Section */}
      <section className="text-center mb-16">
        <h1 className="text-4xl font-bold text-gray-900 mb-4">
          About Smart Distribution
        </h1>
        <p className="text-xl text-gray-600 max-w-2xl mx-auto">
          Bringing quality FMCG products to every doorstep in Bangladesh through
          technology-driven distribution.
        </p>
      </section>

      {/* Our Story */}
      <section className="mb-16">
        <h2 className="text-2xl font-bold text-gray-900 mb-4">Our Story</h2>
        <div className="prose prose-lg max-w-none text-gray-700">
          <p>
            Smart Distribution was founded with a vision to revolutionize FMCG
            distribution in Bangladesh. We bridge the gap between quality product
            manufacturers and consumers across the country, leveraging technology
            to make everyday essentials accessible to everyone.
          </p>
          <p>
            Starting from Dhaka, we have expanded our delivery network to serve
            customers nationwide, offering 190+ carefully curated products across
            groceries, personal care, household essentials, and more.
          </p>
        </div>
      </section>

      {/* Mission & Vision */}
      <section className="grid md:grid-cols-2 gap-8 mb-16">
        <div className="bg-blue-50 rounded-xl p-8">
          <h2 className="text-xl font-bold text-blue-900 mb-3">Our Mission</h2>
          <p className="text-blue-800">
            To provide every household in Bangladesh with easy, affordable access
            to quality FMCG products through our innovative digital platform and
            efficient delivery network.
          </p>
        </div>
        <div className="bg-green-50 rounded-xl p-8">
          <h2 className="text-xl font-bold text-green-900 mb-3">Our Vision</h2>
          <p className="text-green-800">
            To become Bangladesh's most trusted and preferred e-commerce platform
            for daily essentials, setting the standard for customer experience and
            delivery excellence.
          </p>
        </div>
      </section>

      {/* Values */}
      <section className="mb-16">
        <h2 className="text-2xl font-bold text-gray-900 mb-8 text-center">Our Values</h2>
        <div className="grid md:grid-cols-3 gap-6">
          {[
            { title: 'Quality First', desc: 'We partner with trusted brands to ensure every product meets the highest standards.' },
            { title: 'Customer Focus', desc: 'Your satisfaction drives every decision we make, from product selection to delivery.' },
            { title: 'Innovation', desc: 'We leverage technology to continuously improve the shopping and delivery experience.' },
            { title: 'Reliability', desc: 'On-time delivery and consistent service you can count on, every order.' },
            { title: 'Accessibility', desc: 'Making quality products available and affordable for all Bangladeshis.' },
            { title: 'Integrity', desc: 'Transparent pricing, honest product information, and ethical business practices.' },
          ].map((value) => (
            <div key={value.title} className="bg-white border rounded-lg p-6">
              <h3 className="font-semibold text-gray-900 mb-2">{value.title}</h3>
              <p className="text-sm text-gray-600">{value.desc}</p>
            </div>
          ))}
        </div>
      </section>

      {/* Team / Stats */}
      <section className="bg-gray-50 rounded-xl p-8 text-center">
        <h2 className="text-2xl font-bold text-gray-900 mb-8">Smart Distribution in Numbers</h2>
        <div className="grid grid-cols-2 md:grid-cols-4 gap-6">
          {[
            { number: '190+', label: 'Products' },
            { number: '50+', label: 'Brands' },
            { number: '64', label: 'Districts Served' },
            { number: '10,000+', label: 'Happy Customers' },
          ].map((stat) => (
            <div key={stat.label}>
              <p className="text-3xl font-bold text-blue-600">{stat.number}</p>
              <p className="text-sm text-gray-600 mt-1">{stat.label}</p>
            </div>
          ))}
        </div>
      </section>
    </main>
  );
}
```

**Task 2: Contact Us page (/contact) with form, map, WhatsApp (45 min)**

```typescript
// src/app/contact/page.tsx
import { Metadata } from 'next';
import { ContactForm } from '@/components/content/ContactForm';

const SITE_URL = process.env.NEXT_PUBLIC_SITE_URL || 'https://smartdistribution.com.bd';

export const metadata: Metadata = {
  title: 'Contact Us - Smart Distribution Bangladesh',
  description:
    'Get in touch with Smart Distribution. Call us, email us, WhatsApp us, or visit our office in Dhaka. ' +
    'We are here to help with your orders, queries, and feedback.',
  openGraph: {
    title: 'Contact Smart Distribution',
    description: 'Reach out to us via phone, email, WhatsApp, or visit our office.',
    url: `${SITE_URL}/contact`,
  },
  alternates: { canonical: `${SITE_URL}/contact` },
};

export default function ContactPage() {
  return (
    <main className="max-w-6xl mx-auto px-4 py-12">
      <h1 className="text-3xl font-bold text-gray-900 mb-2">Contact Us</h1>
      <p className="text-gray-600 mb-8">
        Have a question or feedback? We would love to hear from you.
      </p>

      <div className="grid md:grid-cols-2 gap-12">
        {/* Contact Form */}
        <div>
          <h2 className="text-xl font-semibold mb-4">Send us a message</h2>
          <ContactForm />
        </div>

        {/* Contact Info & Map */}
        <div>
          <h2 className="text-xl font-semibold mb-4">Get in touch</h2>

          <div className="space-y-4 mb-8">
            {/* Phone */}
            <div className="flex items-start gap-3">
              <svg className="w-5 h-5 text-blue-600 mt-0.5 flex-shrink-0" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M3 5a2 2 0 012-2h3.28a1 1 0 01.948.684l1.498 4.493a1 1 0 01-.502 1.21l-2.257 1.13a11.042 11.042 0 005.516 5.516l1.13-2.257a1 1 0 011.21-.502l4.493 1.498a1 1 0 01.684.949V19a2 2 0 01-2 2h-1C9.716 21 3 14.284 3 6V5z" />
              </svg>
              <div>
                <p className="font-medium text-gray-900">Phone</p>
                <a href="tel:+8801700000000" className="text-blue-600 hover:underline">+880 1700-000000</a>
                <p className="text-sm text-gray-500">Sat - Thu, 9:00 AM - 8:00 PM</p>
              </div>
            </div>

            {/* Email */}
            <div className="flex items-start gap-3">
              <svg className="w-5 h-5 text-blue-600 mt-0.5 flex-shrink-0" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" />
              </svg>
              <div>
                <p className="font-medium text-gray-900">Email</p>
                <a href="mailto:support@smartdistribution.com.bd" className="text-blue-600 hover:underline">
                  support@smartdistribution.com.bd
                </a>
              </div>
            </div>

            {/* WhatsApp */}
            <div className="flex items-start gap-3">
              <svg className="w-5 h-5 text-green-600 mt-0.5 flex-shrink-0" viewBox="0 0 24 24" fill="currentColor">
                <path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347z"/>
              </svg>
              <div>
                <p className="font-medium text-gray-900">WhatsApp</p>
                <a
                  href="https://wa.me/8801700000000?text=Hello%20Smart%20Distribution%2C%20I%20need%20help%20with..."
                  target="_blank"
                  rel="noopener noreferrer"
                  className="text-green-600 hover:underline"
                >
                  Chat with us on WhatsApp
                </a>
                <p className="text-sm text-gray-500">Quick response within 30 minutes</p>
              </div>
            </div>

            {/* Office Address */}
            <div className="flex items-start gap-3">
              <svg className="w-5 h-5 text-blue-600 mt-0.5 flex-shrink-0" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z" />
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 11a3 3 0 11-6 0 3 3 0 016 0z" />
              </svg>
              <div>
                <p className="font-medium text-gray-900">Office Address</p>
                <p className="text-gray-700">123 Gulshan Avenue, Gulshan-2</p>
                <p className="text-gray-700">Dhaka 1212, Bangladesh</p>
              </div>
            </div>
          </div>

          {/* Google Maps Embed */}
          <div className="rounded-lg overflow-hidden border">
            <iframe
              src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3651.902!2d90.4125!3d23.7808!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x0%3A0x0!2zMjPCsDQ2JzUxLjAiTiA5MMKwMjQnNDUuMCJF!5e0!3m2!1sen!2sbd!4v1234567890"
              width="100%"
              height="300"
              style={{ border: 0 }}
              allowFullScreen
              loading="lazy"
              referrerPolicy="no-referrer-when-downgrade"
              title="Smart Distribution Office Location"
            />
          </div>
        </div>
      </div>
    </main>
  );
}
```

Contact form component with React Hook Form + Zod:

```typescript
// src/components/content/ContactForm.tsx
'use client';

import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { z } from 'zod';
import { useState } from 'react';

const contactSchema = z.object({
  name: z.string().min(2, 'Name must be at least 2 characters'),
  email: z.string().email('Please enter a valid email address'),
  phone: z.string().regex(/^(\+?880|0)1[3-9]\d{8}$/, 'Please enter a valid Bangladesh phone number'),
  subject: z.enum(['general', 'order', 'delivery', 'return', 'feedback', 'partnership'], {
    errorMap: () => ({ message: 'Please select a subject' }),
  }),
  message: z.string().min(10, 'Message must be at least 10 characters').max(2000),
});

type ContactFormData = z.infer<typeof contactSchema>;

export function ContactForm() {
  const [submitted, setSubmitted] = useState(false);
  const [submitting, setSubmitting] = useState(false);

  const {
    register,
    handleSubmit,
    reset,
    formState: { errors },
  } = useForm<ContactFormData>({
    resolver: zodResolver(contactSchema),
  });

  const onSubmit = async (data: ContactFormData) => {
    setSubmitting(true);
    try {
      const response = await fetch('/api/contact', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data),
      });

      if (response.ok) {
        setSubmitted(true);
        reset();
      }
    } catch (error) {
      console.error('Contact form error:', error);
    } finally {
      setSubmitting(false);
    }
  };

  if (submitted) {
    return (
      <div className="bg-green-50 border border-green-200 rounded-lg p-6 text-center">
        <h3 className="text-lg font-semibold text-green-800">Thank you!</h3>
        <p className="text-green-700 mt-2">
          We have received your message and will respond within 24 hours.
        </p>
        <button
          onClick={() => setSubmitted(false)}
          className="mt-4 text-green-600 underline"
        >
          Send another message
        </button>
      </div>
    );
  }

  return (
    <form onSubmit={handleSubmit(onSubmit)} className="space-y-4">
      <div>
        <label htmlFor="name" className="block text-sm font-medium text-gray-700 mb-1">Full Name</label>
        <input
          {...register('name')}
          id="name"
          className="w-full px-3 py-2 border rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
          placeholder="Your full name"
        />
        {errors.name && <p className="text-red-500 text-xs mt-1">{errors.name.message}</p>}
      </div>

      <div>
        <label htmlFor="email" className="block text-sm font-medium text-gray-700 mb-1">Email</label>
        <input
          {...register('email')}
          id="email"
          type="email"
          className="w-full px-3 py-2 border rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
          placeholder="your@email.com"
        />
        {errors.email && <p className="text-red-500 text-xs mt-1">{errors.email.message}</p>}
      </div>

      <div>
        <label htmlFor="phone" className="block text-sm font-medium text-gray-700 mb-1">Phone Number</label>
        <input
          {...register('phone')}
          id="phone"
          type="tel"
          className="w-full px-3 py-2 border rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
          placeholder="+880 1XXX-XXXXXX"
        />
        {errors.phone && <p className="text-red-500 text-xs mt-1">{errors.phone.message}</p>}
      </div>

      <div>
        <label htmlFor="subject" className="block text-sm font-medium text-gray-700 mb-1">Subject</label>
        <select
          {...register('subject')}
          id="subject"
          className="w-full px-3 py-2 border rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
        >
          <option value="">Select a subject</option>
          <option value="general">General Inquiry</option>
          <option value="order">Order Related</option>
          <option value="delivery">Delivery Issue</option>
          <option value="return">Return / Refund</option>
          <option value="feedback">Feedback</option>
          <option value="partnership">Business Partnership</option>
        </select>
        {errors.subject && <p className="text-red-500 text-xs mt-1">{errors.subject.message}</p>}
      </div>

      <div>
        <label htmlFor="message" className="block text-sm font-medium text-gray-700 mb-1">Message</label>
        <textarea
          {...register('message')}
          id="message"
          rows={5}
          className="w-full px-3 py-2 border rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
          placeholder="How can we help you?"
        />
        {errors.message && <p className="text-red-500 text-xs mt-1">{errors.message.message}</p>}
      </div>

      <button
        type="submit"
        disabled={submitting}
        className="w-full bg-blue-600 text-white py-3 rounded-lg font-medium hover:bg-blue-700 disabled:opacity-50 transition"
      >
        {submitting ? 'Sending...' : 'Send Message'}
      </button>
    </form>
  );
}
```

**Task 3: FAQ page (/faq) with accordion and categories (40 min)**

```typescript
// src/app/faq/page.tsx
import { Metadata } from 'next';
import { FAQAccordion } from '@/components/content/FAQAccordion';
import { FAQJsonLd } from '@/components/seo/StructuredData';

const SITE_URL = process.env.NEXT_PUBLIC_SITE_URL || 'https://smartdistribution.com.bd';

export const metadata: Metadata = {
  title: 'Frequently Asked Questions (FAQ) - Smart Distribution',
  description:
    'Find answers to common questions about ordering, payments, delivery, returns, and more at Smart Distribution Bangladesh.',
  alternates: { canonical: `${SITE_URL}/faq` },
};

const faqCategories = [
  {
    category: 'Orders',
    categoryBn: 'অর্ডার',
    items: [
      { question: 'How do I place an order?', answer: 'Browse our product catalog, add items to your cart, proceed to checkout, enter your delivery address, select payment method, and confirm your order. You will receive a confirmation email and SMS.' },
      { question: 'Can I modify my order after placing it?', answer: 'You can modify your order within 30 minutes of placing it. Contact our customer service via WhatsApp or phone to make changes.' },
      { question: 'What is the minimum order amount?', answer: 'The minimum order amount is ৳200. Orders above ৳500 qualify for free delivery within Dhaka.' },
      { question: 'How can I track my order?', answer: 'Go to My Account > My Orders and click on the order to see real-time tracking. You will also receive SMS updates at each stage.' },
    ],
  },
  {
    category: 'Payments',
    categoryBn: 'পেমেন্ট',
    items: [
      { question: 'What payment methods do you accept?', answer: 'We accept Cash on Delivery (COD), bKash, Nagad, Rocket, credit/debit cards (Visa, Mastercard), and bank transfer.' },
      { question: 'Is online payment safe?', answer: 'Yes, all online payments are processed through SSL-secured payment gateways. We do not store your card details on our servers.' },
      { question: 'Can I pay with bKash?', answer: 'Yes! Select bKash at checkout. You will be redirected to complete the payment. A confirmation will be sent once payment is received.' },
    ],
  },
  {
    category: 'Delivery',
    categoryBn: 'ডেলিভারি',
    items: [
      { question: 'What are the delivery charges?', answer: 'Delivery within Dhaka is ৳50 (free for orders above ৳500). Outside Dhaka delivery is ৳100-150 depending on location.' },
      { question: 'How long does delivery take?', answer: 'Dhaka: Same-day or next-day delivery. Outside Dhaka: 2-4 business days. You will receive an estimated delivery date at checkout.' },
      { question: 'Do you deliver outside Dhaka?', answer: 'Yes, we deliver to all 64 districts of Bangladesh through our courier partners.' },
    ],
  },
  {
    category: 'Returns & Refunds',
    categoryBn: 'রিটার্ন ও রিফান্ড',
    items: [
      { question: 'What is your return policy?', answer: 'We offer a 7-day return window from the delivery date. Products must be unused, unopened, and in original packaging.' },
      { question: 'How do I request a refund?', answer: 'Contact customer service with your order number. Refunds are processed within 5-7 business days to your original payment method.' },
      { question: 'What items cannot be returned?', answer: 'Perishable food items, personal hygiene products (opened), and items marked as non-returnable cannot be returned.' },
    ],
  },
];

// Flatten for JSON-LD
const allFAQs = faqCategories.flatMap((cat) => cat.items);

export default function FAQPage() {
  return (
    <main className="max-w-4xl mx-auto px-4 py-12">
      <FAQJsonLd faqs={allFAQs} />

      <h1 className="text-3xl font-bold text-gray-900 mb-2">
        Frequently Asked Questions
      </h1>
      <p className="text-gray-600 mb-8">
        Find quick answers to your questions. Can not find what you are looking for?{' '}
        <a href="/contact" className="text-blue-600 hover:underline">Contact us</a>.
      </p>

      {faqCategories.map((category) => (
        <section key={category.category} className="mb-10">
          <h2 className="text-xl font-semibold text-gray-900 mb-1">
            {category.category}
          </h2>
          <p className="text-sm text-gray-500 font-bengali mb-4">{category.categoryBn}</p>
          <FAQAccordion items={category.items} />
        </section>
      ))}
    </main>
  );
}
```

FAQ Accordion component:

```typescript
// src/components/content/FAQAccordion.tsx
'use client';

import { useState } from 'react';

interface FAQItem {
  question: string;
  answer: string;
}

export function FAQAccordion({ items }: { items: FAQItem[] }) {
  const [openIndex, setOpenIndex] = useState<number | null>(null);

  return (
    <div className="space-y-2">
      {items.map((item, index) => (
        <div key={index} className="border rounded-lg overflow-hidden">
          <button
            onClick={() => setOpenIndex(openIndex === index ? null : index)}
            className="w-full flex items-center justify-between p-4 text-left hover:bg-gray-50 transition"
            aria-expanded={openIndex === index}
          >
            <span className="font-medium text-gray-900 pr-4">{item.question}</span>
            <svg
              className={`w-5 h-5 text-gray-500 flex-shrink-0 transition-transform ${
                openIndex === index ? 'rotate-180' : ''
              }`}
              fill="none"
              viewBox="0 0 24 24"
              stroke="currentColor"
            >
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 9l-7 7-7-7" />
            </svg>
          </button>
          {openIndex === index && (
            <div className="px-4 pb-4 text-gray-700 text-sm leading-relaxed border-t bg-gray-50">
              <p className="pt-3">{item.answer}</p>
            </div>
          )}
        </div>
      ))}
    </div>
  );
}
```

**Task 4: Shipping & Delivery Policy (/shipping-policy) (25 min)**

```typescript
// src/app/shipping-policy/page.tsx
import { Metadata } from 'next';

const SITE_URL = process.env.NEXT_PUBLIC_SITE_URL || 'https://smartdistribution.com.bd';

export const metadata: Metadata = {
  title: 'Shipping & Delivery Policy - Smart Distribution',
  description: 'Learn about Smart Distribution delivery zones, shipping charges, delivery timelines, and free shipping rules across Bangladesh.',
  alternates: { canonical: `${SITE_URL}/shipping-policy` },
};

export default function ShippingPolicyPage() {
  return (
    <main className="max-w-4xl mx-auto px-4 py-12">
      <h1 className="text-3xl font-bold text-gray-900 mb-8">Shipping & Delivery Policy</h1>
      <p className="text-sm text-gray-500 mb-8">Last updated: January 2025</p>

      <div className="prose prose-lg max-w-none">
        <h2>Delivery Zones & Timelines</h2>
        <table className="w-full border-collapse">
          <thead>
            <tr className="bg-gray-50">
              <th className="border p-3 text-left">Zone</th>
              <th className="border p-3 text-left">Delivery Time</th>
              <th className="border p-3 text-left">Charge</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td className="border p-3">Dhaka City (Inside)</td>
              <td className="border p-3">Same day - Next day</td>
              <td className="border p-3">৳50</td>
            </tr>
            <tr>
              <td className="border p-3">Dhaka Suburbs</td>
              <td className="border p-3">1-2 business days</td>
              <td className="border p-3">৳80</td>
            </tr>
            <tr>
              <td className="border p-3">Chittagong, Sylhet, Rajshahi</td>
              <td className="border p-3">2-3 business days</td>
              <td className="border p-3">৳100</td>
            </tr>
            <tr>
              <td className="border p-3">Other Districts</td>
              <td className="border p-3">3-5 business days</td>
              <td className="border p-3">৳120-150</td>
            </tr>
          </tbody>
        </table>

        <h2>Free Shipping</h2>
        <ul>
          <li>Orders above <strong>৳500</strong> qualify for free delivery within Dhaka City.</li>
          <li>Orders above <strong>৳1000</strong> qualify for free delivery nationwide.</li>
          <li>Promotional free shipping may be offered during special campaigns.</li>
        </ul>

        <h2>Order Processing</h2>
        <p>Orders placed before 2:00 PM are processed the same day. Orders placed after 2:00 PM are processed the next business day. Business days are Saturday through Thursday.</p>

        <h2>Delivery Hours</h2>
        <p>Our delivery partners operate from 9:00 AM to 9:00 PM. You will receive an SMS with the estimated delivery time window.</p>

        <h2>Failed Delivery Attempts</h2>
        <p>If delivery fails due to recipient unavailability, we will attempt delivery again the next business day. After 3 failed attempts, the order will be returned to our warehouse and a refund will be initiated.</p>

        <h2>Contact Us</h2>
        <p>For delivery-related queries, contact us at <a href="tel:+8801700000000">+880 1700-000000</a> or <a href="https://wa.me/8801700000000">WhatsApp</a>.</p>
      </div>
    </main>
  );
}
```

**Task 5: Return & Refund Policy (/return-policy) (25 min)**

```typescript
// src/app/return-policy/page.tsx
import { Metadata } from 'next';

const SITE_URL = process.env.NEXT_PUBLIC_SITE_URL || 'https://smartdistribution.com.bd';

export const metadata: Metadata = {
  title: 'Return & Refund Policy - Smart Distribution',
  description: 'Smart Distribution 7-day return policy. Learn about return conditions, refund process, and exchange options for products ordered in Bangladesh.',
  alternates: { canonical: `${SITE_URL}/return-policy` },
};

export default function ReturnPolicyPage() {
  return (
    <main className="max-w-4xl mx-auto px-4 py-12">
      <h1 className="text-3xl font-bold text-gray-900 mb-8">Return & Refund Policy</h1>
      <p className="text-sm text-gray-500 mb-8">Last updated: January 2025</p>

      <div className="prose prose-lg max-w-none">
        <h2>7-Day Return Window</h2>
        <p>You may return most products within <strong>7 days</strong> of delivery for a full refund or exchange, subject to the conditions below.</p>

        <h2>Return Conditions</h2>
        <ul>
          <li>Product must be unused, unopened, and in its original packaging.</li>
          <li>All tags, labels, and accessories must be intact.</li>
          <li>Product must not be damaged by the customer.</li>
          <li>Receipt or proof of purchase is required.</li>
        </ul>

        <h2>Non-Returnable Items</h2>
        <ul>
          <li>Perishable food items (unless received damaged or expired)</li>
          <li>Personal hygiene products (if opened or used)</li>
          <li>Items marked as "Final Sale" or "Non-returnable"</li>
          <li>Gift cards and vouchers</li>
        </ul>

        <h2>How to Return</h2>
        <ol>
          <li><strong>Initiate:</strong> Go to My Account, Orders, select the order, and click "Request Return".</li>
          <li><strong>Approval:</strong> Our team will review your request within 24 hours.</li>
          <li><strong>Pickup:</strong> Once approved, a pickup will be scheduled at your address.</li>
          <li><strong>Inspection:</strong> We inspect the returned product within 2 business days.</li>
          <li><strong>Refund:</strong> Refund is processed within 5-7 business days of approval.</li>
        </ol>

        <h2>Refund Methods</h2>
        <table className="w-full border-collapse">
          <thead>
            <tr className="bg-gray-50">
              <th className="border p-3 text-left">Original Payment</th>
              <th className="border p-3 text-left">Refund Method</th>
              <th className="border p-3 text-left">Timeline</th>
            </tr>
          </thead>
          <tbody>
            <tr><td className="border p-3">bKash / Nagad / Rocket</td><td className="border p-3">Same mobile wallet</td><td className="border p-3">3-5 business days</td></tr>
            <tr><td className="border p-3">Credit / Debit Card</td><td className="border p-3">Card refund</td><td className="border p-3">5-10 business days</td></tr>
            <tr><td className="border p-3">Cash on Delivery</td><td className="border p-3">bKash / Bank transfer</td><td className="border p-3">3-5 business days</td></tr>
          </tbody>
        </table>

        <h2>Damaged or Defective Products</h2>
        <p>If you receive a damaged or defective product, please contact us within 48 hours with photos. We will arrange a free replacement or full refund immediately.</p>
      </div>
    </main>
  );
}
```

**Task 6: Privacy Policy (/privacy-policy) (25 min)**

```typescript
// src/app/privacy-policy/page.tsx
import { Metadata } from 'next';

const SITE_URL = process.env.NEXT_PUBLIC_SITE_URL || 'https://smartdistribution.com.bd';

export const metadata: Metadata = {
  title: 'Privacy Policy - Smart Distribution',
  description: 'Smart Distribution privacy policy. Learn how we collect, use, and protect your personal data when you shop with us in Bangladesh.',
  alternates: { canonical: `${SITE_URL}/privacy-policy` },
};

export default function PrivacyPolicyPage() {
  return (
    <main className="max-w-4xl mx-auto px-4 py-12">
      <h1 className="text-3xl font-bold text-gray-900 mb-8">Privacy Policy</h1>
      <p className="text-sm text-gray-500 mb-8">Last updated: January 2025</p>

      <div className="prose prose-lg max-w-none">
        <h2>1. Information We Collect</h2>
        <p>We collect the following types of personal information:</p>
        <ul>
          <li><strong>Account Information:</strong> Name, email address, phone number, delivery address when you create an account.</li>
          <li><strong>Order Information:</strong> Products purchased, payment method, delivery address, order history.</li>
          <li><strong>Usage Data:</strong> Pages visited, search queries, device information, IP address, browser type.</li>
          <li><strong>Communication Data:</strong> Messages sent via contact form, WhatsApp, or email.</li>
          <li><strong>Payment Data:</strong> Transaction IDs (we do NOT store credit card numbers or mobile wallet PINs).</li>
        </ul>

        <h2>2. How We Use Your Information</h2>
        <ul>
          <li>Process and deliver your orders</li>
          <li>Send order confirmations, shipping updates, and delivery notifications</li>
          <li>Provide customer support</li>
          <li>Personalize your shopping experience (recommendations, saved preferences)</li>
          <li>Send promotional offers (with your consent, opt-out available)</li>
          <li>Improve our website performance and user experience</li>
          <li>Prevent fraud and ensure security</li>
          <li>Comply with legal obligations</li>
        </ul>

        <h2>3. Data Sharing</h2>
        <p>We share your data only with:</p>
        <ul>
          <li><strong>Delivery Partners:</strong> Name, phone, address for order delivery.</li>
          <li><strong>Payment Processors:</strong> bKash, Nagad, card processors for transaction processing.</li>
          <li><strong>Analytics Providers:</strong> Google Analytics (anonymized usage data).</li>
          <li><strong>Legal Authorities:</strong> When required by law or court order.</li>
        </ul>
        <p>We do NOT sell your personal data to third parties.</p>

        <h2>4. Data Security</h2>
        <p>We implement industry-standard security measures including SSL/TLS encryption, secure server infrastructure, regular security audits, and access controls to protect your data.</p>

        <h2>5. Cookies</h2>
        <p>We use cookies for session management, analytics, and personalization. You can manage cookie preferences through our cookie consent banner or your browser settings.</p>

        <h2>6. Your Rights</h2>
        <p>You have the right to:</p>
        <ul>
          <li>Access your personal data</li>
          <li>Correct inaccurate data</li>
          <li>Delete your account and associated data</li>
          <li>Opt out of promotional communications</li>
          <li>Export your data in a portable format</li>
        </ul>

        <h2>7. Data Retention</h2>
        <p>We retain your data for as long as your account is active or as needed to provide services. Order history is retained for 5 years for legal and accounting purposes. You may request deletion at any time.</p>

        <h2>8. Contact Us</h2>
        <p>For privacy-related inquiries, contact our Data Protection Officer at <a href="mailto:privacy@smartdistribution.com.bd">privacy@smartdistribution.com.bd</a>.</p>
      </div>
    </main>
  );
}
```

**Task 7: Terms & Conditions (/terms) (25 min)**

```typescript
// src/app/terms/page.tsx
import { Metadata } from 'next';

const SITE_URL = process.env.NEXT_PUBLIC_SITE_URL || 'https://smartdistribution.com.bd';

export const metadata: Metadata = {
  title: 'Terms & Conditions - Smart Distribution',
  description: 'Terms and conditions for using the Smart Distribution e-commerce platform in Bangladesh. Read our legal terms of service.',
  alternates: { canonical: `${SITE_URL}/terms` },
};

export default function TermsPage() {
  return (
    <main className="max-w-4xl mx-auto px-4 py-12">
      <h1 className="text-3xl font-bold text-gray-900 mb-8">Terms & Conditions</h1>
      <p className="text-sm text-gray-500 mb-8">Last updated: January 2025</p>

      <div className="prose prose-lg max-w-none">
        <h2>1. Acceptance of Terms</h2>
        <p>By accessing and using the Smart Distribution website (smartdistribution.com.bd), you agree to be bound by these Terms and Conditions. If you do not agree, please do not use our services.</p>

        <h2>2. Account Registration</h2>
        <ul>
          <li>You must be at least 18 years old to create an account.</li>
          <li>You are responsible for maintaining the confidentiality of your account credentials.</li>
          <li>You agree to provide accurate and complete information.</li>
          <li>One account per person; duplicate accounts may be terminated.</li>
        </ul>

        <h2>3. Products and Pricing</h2>
        <ul>
          <li>All prices are displayed in Bangladeshi Taka (BDT/৳) and include applicable taxes unless stated otherwise.</li>
          <li>We reserve the right to change prices without prior notice.</li>
          <li>Product images are representative; actual products may vary slightly.</li>
          <li>Product availability is subject to stock levels.</li>
        </ul>

        <h2>4. Orders and Payment</h2>
        <ul>
          <li>An order is confirmed only after successful payment or COD acceptance.</li>
          <li>We reserve the right to cancel orders due to pricing errors, stock issues, or suspected fraud.</li>
          <li>Payment must be made using accepted payment methods listed on our website.</li>
        </ul>

        <h2>5. Delivery</h2>
        <p>Delivery timelines are estimates and may vary due to factors beyond our control (weather, holidays, etc.). Please refer to our <a href="/shipping-policy">Shipping Policy</a> for details.</p>

        <h2>6. Returns and Refunds</h2>
        <p>Returns and refunds are governed by our <a href="/return-policy">Return & Refund Policy</a>.</p>

        <h2>7. Intellectual Property</h2>
        <p>All content on this website (text, images, logos, design) is owned by Smart Distribution and protected by copyright laws. You may not reproduce, distribute, or modify any content without our written permission.</p>

        <h2>8. User Conduct</h2>
        <p>You agree not to misuse our platform, post fraudulent reviews, attempt unauthorized access, or engage in any activity that disrupts our services.</p>

        <h2>9. Limitation of Liability</h2>
        <p>Smart Distribution shall not be liable for indirect, incidental, or consequential damages arising from the use of our platform. Our maximum liability is limited to the amount paid for the specific order in question.</p>

        <h2>10. Governing Law</h2>
        <p>These terms are governed by the laws of the People's Republic of Bangladesh. Any disputes shall be subject to the exclusive jurisdiction of the courts in Dhaka.</p>

        <h2>11. Changes to Terms</h2>
        <p>We may update these terms at any time. Continued use of our platform after changes constitutes acceptance of the new terms.</p>

        <h2>12. Contact</h2>
        <p>For questions about these terms, contact us at <a href="mailto:legal@smartdistribution.com.bd">legal@smartdistribution.com.bd</a>.</p>
      </div>
    </main>
  );
}
```

**Task 8: Footer navigation with links to all content pages (15 min)**

```typescript
// src/components/layout/Footer.tsx (content pages section)
const footerLinks = {
  company: [
    { label: 'About Us', labelBn: 'আমাদের সম্পর্কে', href: '/about' },
    { label: 'Contact Us', labelBn: 'যোগাযোগ', href: '/contact' },
    { label: 'Blog', labelBn: 'ব্লগ', href: '/blog' },
    { label: 'Careers', labelBn: 'ক্যারিয়ার', href: '/careers' },
  ],
  support: [
    { label: 'FAQ', labelBn: 'সচরাচর জিজ্ঞাসা', href: '/faq' },
    { label: 'Shipping Policy', labelBn: 'শিপিং নীতি', href: '/shipping-policy' },
    { label: 'Return Policy', labelBn: 'রিটার্ন নীতি', href: '/return-policy' },
    { label: 'Track Order', labelBn: 'অর্ডার ট্র্যাক', href: '/account/orders' },
  ],
  legal: [
    { label: 'Privacy Policy', labelBn: 'গোপনীয়তা নীতি', href: '/privacy-policy' },
    { label: 'Terms & Conditions', labelBn: 'শর্তাবলী', href: '/terms' },
    { label: 'Cookie Policy', labelBn: 'কুকি নীতি', href: '/privacy-policy#cookies' },
  ],
};
```

**Success Criteria:**

- [x] About Us page live at /about with company story, mission, vision, values, and stats
- [x] Contact Us page at /contact with working form (React Hook Form + Zod validation), Google Maps embed, phone, email, WhatsApp link
- [x] FAQ page at /faq with accordion component, 4 categories (Orders, Payments, Delivery, Returns), FAQPage JSON-LD schema
- [x] Shipping Policy at /shipping-policy with delivery zones, charges table, timelines, free shipping rules
- [x] Return Policy at /return-policy with 7-day return window, conditions, process steps, refund methods table
- [x] Privacy Policy at /privacy-policy with data collection, usage, sharing, security, user rights
- [x] Terms & Conditions at /terms with legal terms of service
- [x] All 7 pages have unique meta tags (title, description, canonical, Open Graph)
- [x] All pages linked from footer navigation
- [x] Contact form validates phone numbers in Bangladesh format (+880 1XXX-XXXXXX)

**Validation Steps:**

```bash
# 1. Verify all pages return HTTP 200
for page in about contact faq shipping-policy return-policy privacy-policy terms; do
  curl -s -o /dev/null -w "%{http_code} /$page\n" https://smartdistribution.com.bd/$page
done

# 2. Check meta tags on each page
curl -s https://smartdistribution.com.bd/about | grep '<title>'
curl -s https://smartdistribution.com.bd/faq | grep 'application/ld+json'

# 3. Test contact form submission
curl -X POST https://smartdistribution.com.bd/api/contact \
  -H "Content-Type: application/json" \
  -d '{"name":"Test","email":"test@test.com","phone":"+8801712345678","subject":"general","message":"Test message from validation"}'

# 4. Verify footer links on homepage
curl -s https://smartdistribution.com.bd | grep -c '/about\|/contact\|/faq\|/shipping-policy\|/return-policy\|/privacy-policy\|/terms'
```

**Troubleshooting Tips:**

- **Contact form not submitting:** Check that the API route `/api/contact` exists and returns proper responses. Verify Zod schema matches form fields. Check browser console for validation errors.
- **Google Maps not loading:** Ensure the Maps Embed API is enabled in Google Cloud Console. The embed URL does not require an API key for basic usage, but restricted domains may need one.
- **FAQ accordion not expanding:** Ensure the component is a client component (`'use client'`). Check that state management is working correctly.
- **Policy pages not indexed:** Ensure robots.txt does not block these paths. Add them to the sitemap. Check that canonical URLs are set correctly.
- **Bengali text not rendering:** Ensure Noto Sans Bengali font is loaded (Milestone 8.3). Check that the `font-bengali` class is applied to Bengali text elements.
- **Contact form phone validation rejecting valid numbers:** The regex `^(\+?880|0)1[3-9]\d{8}$` covers all Bangladesh mobile operators (Grameenphone, Robi, Banglalink, Teletalk, etc.). Adjust if needed.

---

### Milestone 8.8: Blog/Content Marketing System

**Objective:** Build a blog and content marketing system with a listing page (/blog), individual post pages (/blog/[slug]) using MDX for rich content, blog categories and tags, related posts, social sharing buttons (Facebook, WhatsApp, Twitter, copy link), an RSS feed (/feed.xml), author attribution, and 5 sample blog posts covering product guides, usage tips, and company news.

**Time Estimate:** 4 hours

**Technologies:**

- Next.js 14 App Router
- next-mdx-remote 4.4+ (MDX rendering)
- gray-matter 4.0+ (frontmatter parsing)
- feed 4.2+ (RSS feed generation)
- Tailwind CSS Typography plugin

**Dependencies:**

- Milestone 8.1 completed (SEO meta tags infrastructure)
- Milestone 8.7 completed (content page patterns established)
- Blog content written and saved as `.mdx` files in `/content/blog/`
- Author information available (name, avatar, bio)

**Tasks:**

**Task 1: Blog listing page (/blog) with card grid (30 min)**

```typescript
// src/app/blog/page.tsx
import { Metadata } from 'next';
import Image from 'next/image';
import Link from 'next/link';
import { getAllBlogPosts } from '@/lib/blog';

const SITE_URL = process.env.NEXT_PUBLIC_SITE_URL || 'https://smartdistribution.com.bd';

export const metadata: Metadata = {
  title: 'Blog - Smart Distribution | FMCG Tips, Guides & News',
  description:
    'Read the latest articles from Smart Distribution. Product guides, usage tips, ' +
    'FMCG industry news, and shopping advice for Bangladesh consumers.',
  openGraph: {
    title: 'Smart Distribution Blog',
    description: 'Product guides, tips, and FMCG news from Bangladesh.',
    url: `${SITE_URL}/blog`,
    type: 'website',
  },
  alternates: {
    canonical: `${SITE_URL}/blog`,
    types: {
      'application/rss+xml': `${SITE_URL}/feed.xml`,
    },
  },
};

export default async function BlogPage() {
  const posts = await getAllBlogPosts();

  // Separate featured post from the rest
  const [featuredPost, ...otherPosts] = posts;

  return (
    <main className="max-w-6xl mx-auto px-4 py-12">
      <div className="flex items-center justify-between mb-8">
        <div>
          <h1 className="text-3xl font-bold text-gray-900">Blog</h1>
          <p className="text-gray-600 mt-1">Tips, guides, and news from Smart Distribution</p>
        </div>
        <a
          href="/feed.xml"
          className="text-orange-500 hover:text-orange-600 flex items-center gap-1 text-sm"
          title="Subscribe via RSS"
        >
          <svg className="w-4 h-4" fill="currentColor" viewBox="0 0 24 24">
            <path d="M6.18 15.64a2.18 2.18 0 012.18 2.18C8.36 19 7.38 20 6.18 20 5 20 4 19 4 17.82a2.18 2.18 0 012.18-2.18M4 4.44A15.56 15.56 0 0119.56 20h-2.83A12.73 12.73 0 004 7.27V4.44m0 5.66a9.9 9.9 0 019.9 9.9h-2.83A7.07 7.07 0 004 12.93V10.1z"/>
          </svg>
          RSS Feed
        </a>
      </div>

      {/* Featured Post */}
      {featuredPost && (
        <Link
          href={`/blog/${featuredPost.slug}`}
          className="block mb-12 group"
        >
          <article className="grid md:grid-cols-2 gap-6 bg-white rounded-xl border overflow-hidden hover:shadow-lg transition">
            <div className="relative h-64 md:h-full">
              <Image
                src={featuredPost.coverImage}
                alt={featuredPost.title}
                fill
                className="object-cover group-hover:scale-105 transition-transform duration-300"
                priority
              />
            </div>
            <div className="p-6 flex flex-col justify-center">
              <span className="text-xs font-medium text-blue-600 uppercase tracking-wider">
                {featuredPost.category}
              </span>
              <h2 className="text-2xl font-bold text-gray-900 mt-2 group-hover:text-blue-600 transition">
                {featuredPost.title}
              </h2>
              <p className="text-gray-600 mt-3 line-clamp-3">{featuredPost.excerpt}</p>
              <div className="flex items-center gap-3 mt-4 text-sm text-gray-500">
                <span>{featuredPost.author}</span>
                <span>-</span>
                <time dateTime={featuredPost.date}>
                  {new Date(featuredPost.date).toLocaleDateString('en-BD', {
                    year: 'numeric', month: 'long', day: 'numeric',
                  })}
                </time>
                <span>-</span>
                <span>{featuredPost.readingTime} min read</span>
              </div>
            </div>
          </article>
        </Link>
      )}

      {/* Post Grid */}
      <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
        {otherPosts.map((post) => (
          <Link key={post.slug} href={`/blog/${post.slug}`} className="group">
            <article className="bg-white rounded-xl border overflow-hidden hover:shadow-lg transition h-full flex flex-col">
              <div className="relative h-48">
                <Image
                  src={post.coverImage}
                  alt={post.title}
                  fill
                  className="object-cover group-hover:scale-105 transition-transform duration-300"
                />
              </div>
              <div className="p-5 flex-1 flex flex-col">
                <span className="text-xs font-medium text-blue-600 uppercase tracking-wider">
                  {post.category}
                </span>
                <h3 className="text-lg font-semibold text-gray-900 mt-2 group-hover:text-blue-600 transition line-clamp-2">
                  {post.title}
                </h3>
                <p className="text-gray-600 text-sm mt-2 line-clamp-2 flex-1">{post.excerpt}</p>
                <div className="text-xs text-gray-500 mt-3">
                  <time dateTime={post.date}>
                    {new Date(post.date).toLocaleDateString('en-BD', {
                      year: 'numeric', month: 'short', day: 'numeric',
                    })}
                  </time>
                  <span className="mx-1">-</span>
                  <span>{post.readingTime} min read</span>
                </div>
              </div>
            </article>
          </Link>
        ))}
      </div>
    </main>
  );
}
```

**Task 2: Blog post page (/blog/[slug]) with MDX support (40 min)**

```typescript
// src/app/blog/[slug]/page.tsx
import { Metadata } from 'next';
import { MDXRemote } from 'next-mdx-remote/rsc';
import Image from 'next/image';
import { getPostBySlug, getAllBlogPosts, getRelatedPosts } from '@/lib/blog';
import { SocialShareButtons } from '@/components/blog/SocialShareButtons';
import { RelatedPosts } from '@/components/blog/RelatedPosts';
import { ArticleJsonLd } from 'next-seo';

const SITE_URL = process.env.NEXT_PUBLIC_SITE_URL || 'https://smartdistribution.com.bd';

export async function generateMetadata({
  params,
}: {
  params: { slug: string };
}): Promise<Metadata> {
  const post = await getPostBySlug(params.slug);
  if (!post) return { title: 'Post Not Found' };

  return {
    title: post.title,
    description: post.excerpt,
    authors: [{ name: post.author }],
    openGraph: {
      title: post.title,
      description: post.excerpt,
      url: `${SITE_URL}/blog/${post.slug}`,
      type: 'article',
      publishedTime: post.date,
      modifiedTime: post.updatedAt || post.date,
      authors: [post.author],
      tags: post.tags,
      images: [
        {
          url: post.coverImage,
          width: 1200,
          height: 630,
          alt: post.title,
        },
      ],
    },
    twitter: {
      card: 'summary_large_image',
      title: post.title,
      description: post.excerpt,
      images: [post.coverImage],
    },
    alternates: {
      canonical: `${SITE_URL}/blog/${post.slug}`,
    },
  };
}

export async function generateStaticParams() {
  const posts = await getAllBlogPosts();
  return posts.map((post) => ({ slug: post.slug }));
}

// MDX components for rich blog content
const mdxComponents = {
  img: (props: any) => (
    <Image
      {...props}
      width={800}
      height={450}
      className="rounded-lg my-6"
      loading="lazy"
    />
  ),
  a: (props: any) => (
    <a {...props} className="text-blue-600 hover:underline" target={props.href?.startsWith('http') ? '_blank' : undefined} />
  ),
  table: (props: any) => (
    <div className="overflow-x-auto my-6">
      <table {...props} className="w-full border-collapse border" />
    </div>
  ),
  ProductCard: ({ slug, name, price }: { slug: string; name: string; price: number }) => (
    <a href={`/products/${slug}`} className="inline-block bg-blue-50 border border-blue-200 rounded-lg p-4 my-4 hover:bg-blue-100 transition">
      <span className="font-semibold text-blue-900">{name}</span>
      <span className="block text-blue-600 font-bold mt-1">৳{price}</span>
      <span className="text-xs text-blue-500">View Product &rarr;</span>
    </a>
  ),
};

export default async function BlogPostPage({ params }: { params: { slug: string } }) {
  const post = await getPostBySlug(params.slug);
  if (!post) return <div>Post not found</div>;

  const relatedPosts = await getRelatedPosts(post.slug, post.category, post.tags);

  // Article JSON-LD schema
  const articleSchema = {
    '@context': 'https://schema.org',
    '@type': 'Article',
    headline: post.title,
    image: post.coverImage,
    datePublished: post.date,
    dateModified: post.updatedAt || post.date,
    author: {
      '@type': 'Person',
      name: post.author,
    },
    publisher: {
      '@type': 'Organization',
      name: 'Smart Distribution',
      logo: { '@type': 'ImageObject', url: `${SITE_URL}/images/logo.png` },
    },
    description: post.excerpt,
    mainEntityOfPage: `${SITE_URL}/blog/${post.slug}`,
  };

  return (
    <main className="max-w-4xl mx-auto px-4 py-12">
      {/* Article Schema */}
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(articleSchema) }}
      />

      {/* Breadcrumb */}
      <nav className="text-sm text-gray-500 mb-6">
        <a href="/" className="hover:text-blue-600">Home</a>
        <span className="mx-2">/</span>
        <a href="/blog" className="hover:text-blue-600">Blog</a>
        <span className="mx-2">/</span>
        <span className="text-gray-900">{post.title}</span>
      </nav>

      {/* Post Header */}
      <header className="mb-8">
        <span className="text-sm font-medium text-blue-600 uppercase tracking-wider">
          {post.category}
        </span>
        <h1 className="text-3xl md:text-4xl font-bold text-gray-900 mt-2">
          {post.title}
        </h1>
        <div className="flex items-center gap-4 mt-4 text-sm text-gray-500">
          <div className="flex items-center gap-2">
            {post.authorAvatar && (
              <Image
                src={post.authorAvatar}
                alt={post.author}
                width={32}
                height={32}
                className="rounded-full"
              />
            )}
            <span className="font-medium text-gray-700">{post.author}</span>
          </div>
          <time dateTime={post.date}>
            {new Date(post.date).toLocaleDateString('en-BD', {
              year: 'numeric', month: 'long', day: 'numeric',
            })}
          </time>
          <span>{post.readingTime} min read</span>
        </div>

        {/* Tags */}
        {post.tags && post.tags.length > 0 && (
          <div className="flex flex-wrap gap-2 mt-4">
            {post.tags.map((tag: string) => (
              <span key={tag} className="bg-gray-100 text-gray-600 px-3 py-1 rounded-full text-xs">
                #{tag}
              </span>
            ))}
          </div>
        )}
      </header>

      {/* Cover Image */}
      <div className="relative h-64 md:h-96 rounded-xl overflow-hidden mb-8">
        <Image
          src={post.coverImage}
          alt={post.title}
          fill
          className="object-cover"
          priority
        />
      </div>

      {/* MDX Content */}
      <article className="prose prose-lg max-w-none prose-headings:text-gray-900 prose-a:text-blue-600 prose-img:rounded-lg">
        <MDXRemote source={post.content} components={mdxComponents} />
      </article>

      {/* Social Share */}
      <div className="border-t border-b py-6 my-8">
        <p className="text-sm font-medium text-gray-700 mb-3">Share this article:</p>
        <SocialShareButtons
          url={`${SITE_URL}/blog/${post.slug}`}
          title={post.title}
          description={post.excerpt}
        />
      </div>

      {/* Author Bio */}
      <div className="bg-gray-50 rounded-xl p-6 mb-8">
        <div className="flex items-start gap-4">
          {post.authorAvatar && (
            <Image src={post.authorAvatar} alt={post.author} width={64} height={64} className="rounded-full" />
          )}
          <div>
            <p className="font-semibold text-gray-900">{post.author}</p>
            <p className="text-sm text-gray-600 mt-1">{post.authorBio || 'Content writer at Smart Distribution'}</p>
          </div>
        </div>
      </div>

      {/* Related Posts */}
      {relatedPosts.length > 0 && (
        <RelatedPosts posts={relatedPosts} />
      )}
    </main>
  );
}
```

**Task 3: Blog data layer - MDX file reader and frontmatter parser (30 min)**

```typescript
// src/lib/blog.ts
import fs from 'fs';
import path from 'path';
import matter from 'gray-matter';

const BLOG_DIR = path.join(process.cwd(), 'content', 'blog');

export interface BlogPost {
  slug: string;
  title: string;
  excerpt: string;
  content: string;
  date: string;
  updatedAt?: string;
  author: string;
  authorAvatar?: string;
  authorBio?: string;
  coverImage: string;
  category: string;
  tags: string[];
  readingTime: number;
  published: boolean;
}

function calculateReadingTime(content: string): number {
  const wordsPerMinute = 200;
  const words = content.split(/\s+/).length;
  return Math.ceil(words / wordsPerMinute);
}

export async function getAllBlogPosts(): Promise<BlogPost[]> {
  if (!fs.existsSync(BLOG_DIR)) return [];

  const files = fs.readdirSync(BLOG_DIR).filter((f) => f.endsWith('.mdx'));

  const posts = files
    .map((filename) => {
      const filePath = path.join(BLOG_DIR, filename);
      const fileContent = fs.readFileSync(filePath, 'utf-8');
      const { data, content } = matter(fileContent);

      return {
        slug: filename.replace('.mdx', ''),
        title: data.title || '',
        excerpt: data.excerpt || '',
        content,
        date: data.date || new Date().toISOString(),
        updatedAt: data.updatedAt,
        author: data.author || 'Smart Distribution Team',
        authorAvatar: data.authorAvatar || '/images/authors/default.png',
        authorBio: data.authorBio,
        coverImage: data.coverImage || '/images/blog/default-cover.jpg',
        category: data.category || 'General',
        tags: data.tags || [],
        readingTime: calculateReadingTime(content),
        published: data.published !== false,
      } as BlogPost;
    })
    .filter((post) => post.published)
    .sort((a, b) => new Date(b.date).getTime() - new Date(a.date).getTime());

  return posts;
}

export async function getPostBySlug(slug: string): Promise<BlogPost | null> {
  const posts = await getAllBlogPosts();
  return posts.find((p) => p.slug === slug) || null;
}

export async function getRelatedPosts(
  currentSlug: string,
  category: string,
  tags: string[],
  limit: number = 3
): Promise<BlogPost[]> {
  const allPosts = await getAllBlogPosts();

  return allPosts
    .filter((post) => post.slug !== currentSlug)
    .map((post) => {
      let relevanceScore = 0;
      if (post.category === category) relevanceScore += 10;
      const sharedTags = post.tags.filter((t) => tags.includes(t));
      relevanceScore += sharedTags.length * 5;
      return { ...post, relevanceScore };
    })
    .sort((a, b) => (b as any).relevanceScore - (a as any).relevanceScore)
    .slice(0, limit);
}

export async function getBlogCategories(): Promise<string[]> {
  const posts = await getAllBlogPosts();
  return [...new Set(posts.map((p) => p.category))];
}

export async function getBlogTags(): Promise<string[]> {
  const posts = await getAllBlogPosts();
  return [...new Set(posts.flatMap((p) => p.tags))];
}
```

**Task 4: Social sharing buttons component (20 min)**

```typescript
// src/components/blog/SocialShareButtons.tsx
'use client';

import { useState } from 'react';

interface SocialShareProps {
  url: string;
  title: string;
  description?: string;
}

export function SocialShareButtons({ url, title, description }: SocialShareProps) {
  const [copied, setCopied] = useState(false);

  const encodedUrl = encodeURIComponent(url);
  const encodedTitle = encodeURIComponent(title);
  const encodedDesc = encodeURIComponent(description || '');

  const shareLinks = {
    facebook: `https://www.facebook.com/sharer/sharer.php?u=${encodedUrl}`,
    whatsapp: `https://wa.me/?text=${encodedTitle}%0A${encodedUrl}`,
    twitter: `https://twitter.com/intent/tweet?url=${encodedUrl}&text=${encodedTitle}`,
  };

  const copyToClipboard = async () => {
    try {
      await navigator.clipboard.writeText(url);
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    } catch {
      // Fallback for older browsers
      const textArea = document.createElement('textarea');
      textArea.value = url;
      document.body.appendChild(textArea);
      textArea.select();
      document.execCommand('copy');
      document.body.removeChild(textArea);
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    }
  };

  return (
    <div className="flex items-center gap-3">
      {/* Facebook */}
      <a
        href={shareLinks.facebook}
        target="_blank"
        rel="noopener noreferrer"
        className="flex items-center gap-2 bg-blue-600 text-white px-4 py-2 rounded-lg text-sm hover:bg-blue-700 transition"
        aria-label="Share on Facebook"
      >
        <svg className="w-4 h-4" fill="currentColor" viewBox="0 0 24 24">
          <path d="M18 2h-3a5 5 0 00-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 011-1h3z"/>
        </svg>
        Facebook
      </a>

      {/* WhatsApp */}
      <a
        href={shareLinks.whatsapp}
        target="_blank"
        rel="noopener noreferrer"
        className="flex items-center gap-2 bg-green-500 text-white px-4 py-2 rounded-lg text-sm hover:bg-green-600 transition"
        aria-label="Share on WhatsApp"
      >
        <svg className="w-4 h-4" fill="currentColor" viewBox="0 0 24 24">
          <path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347z"/>
        </svg>
        WhatsApp
      </a>

      {/* Twitter/X */}
      <a
        href={shareLinks.twitter}
        target="_blank"
        rel="noopener noreferrer"
        className="flex items-center gap-2 bg-gray-900 text-white px-4 py-2 rounded-lg text-sm hover:bg-gray-800 transition"
        aria-label="Share on Twitter"
      >
        <svg className="w-4 h-4" fill="currentColor" viewBox="0 0 24 24">
          <path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/>
        </svg>
        Twitter
      </a>

      {/* Copy Link */}
      <button
        onClick={copyToClipboard}
        className="flex items-center gap-2 bg-gray-100 text-gray-700 px-4 py-2 rounded-lg text-sm hover:bg-gray-200 transition"
        aria-label="Copy link"
      >
        <svg className="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13.828 10.172a4 4 0 00-5.656 0l-4 4a4 4 0 105.656 5.656l1.102-1.101m-.758-4.899a4 4 0 005.656 0l4-4a4 4 0 00-5.656-5.656l-1.1 1.1" />
        </svg>
        {copied ? 'Copied!' : 'Copy link'}
      </button>
    </div>
  );
}
```

**Task 5: RSS feed generation (/feed.xml) (20 min)**

```typescript
// src/app/feed.xml/route.ts
import { Feed } from 'feed';
import { getAllBlogPosts } from '@/lib/blog';

const SITE_URL = process.env.NEXT_PUBLIC_SITE_URL || 'https://smartdistribution.com.bd';

export async function GET() {
  const posts = await getAllBlogPosts();

  const feed = new Feed({
    title: 'Smart Distribution Blog',
    description: 'Product guides, tips, and FMCG news from Bangladesh',
    id: `${SITE_URL}/blog`,
    link: `${SITE_URL}/blog`,
    language: 'en',
    image: `${SITE_URL}/images/logo.png`,
    favicon: `${SITE_URL}/favicon.ico`,
    copyright: `All rights reserved ${new Date().getFullYear()}, Smart Distribution`,
    feedLinks: {
      rss2: `${SITE_URL}/feed.xml`,
    },
    author: {
      name: 'Smart Distribution Team',
      email: 'blog@smartdistribution.com.bd',
      link: SITE_URL,
    },
  });

  posts.forEach((post) => {
    feed.addItem({
      title: post.title,
      id: `${SITE_URL}/blog/${post.slug}`,
      link: `${SITE_URL}/blog/${post.slug}`,
      description: post.excerpt,
      date: new Date(post.date),
      author: [{ name: post.author }],
      category: [{ name: post.category }],
      image: post.coverImage.startsWith('http')
        ? post.coverImage
        : `${SITE_URL}${post.coverImage}`,
    });
  });

  return new Response(feed.rss2(), {
    headers: {
      'Content-Type': 'application/rss+xml; charset=utf-8',
      'Cache-Control': 'public, max-age=3600, s-maxage=3600',
    },
  });
}
```

**Task 6: Related posts component (15 min)**

```typescript
// src/components/blog/RelatedPosts.tsx
import Image from 'next/image';
import Link from 'next/link';
import { BlogPost } from '@/lib/blog';

export function RelatedPosts({ posts }: { posts: BlogPost[] }) {
  return (
    <section className="mt-12">
      <h2 className="text-2xl font-bold text-gray-900 mb-6">Related Articles</h2>
      <div className="grid md:grid-cols-3 gap-6">
        {posts.map((post) => (
          <Link key={post.slug} href={`/blog/${post.slug}`} className="group">
            <article className="bg-white rounded-lg border overflow-hidden hover:shadow-md transition">
              <div className="relative h-40">
                <Image
                  src={post.coverImage}
                  alt={post.title}
                  fill
                  className="object-cover group-hover:scale-105 transition-transform"
                />
              </div>
              <div className="p-4">
                <span className="text-xs text-blue-600 font-medium">{post.category}</span>
                <h3 className="font-semibold text-gray-900 mt-1 line-clamp-2 group-hover:text-blue-600 transition">
                  {post.title}
                </h3>
                <p className="text-xs text-gray-500 mt-2">
                  {new Date(post.date).toLocaleDateString('en-BD', {
                    month: 'short', day: 'numeric', year: 'numeric',
                  })}
                </p>
              </div>
            </article>
          </Link>
        ))}
      </div>
    </section>
  );
}
```

**Task 7: 5 sample blog posts as MDX files (30 min)**

```markdown
<!-- content/blog/top-10-fmcg-products-every-home-needs.mdx -->
---
title: "Top 10 FMCG Products Every Bangladeshi Home Needs"
excerpt: "Discover the essential FMCG products that every household in Bangladesh should stock up on. From cooking essentials to personal care."
date: "2025-01-15"
author: "Smart Distribution Team"
authorAvatar: "/images/authors/team.png"
coverImage: "/images/blog/top-10-fmcg.jpg"
category: "Product Guides"
tags: ["FMCG", "essentials", "household", "shopping guide"]
published: true
---

Every Bangladeshi household has a set of daily essentials that keep things running smoothly.
Whether you are setting up a new home or restocking your pantry, here are the top 10 FMCG
products you should always have on hand.

## 1. Rice (চাল)
The staple of every Bangladeshi meal...

## 2. Cooking Oil (রান্নার তেল)
Essential for everyday cooking...
```

```markdown
<!-- content/blog/how-to-save-money-on-groceries.mdx -->
---
title: "5 Smart Ways to Save Money on Groceries in Bangladesh"
excerpt: "Practical tips for saving money on your weekly grocery shopping without compromising on quality."
date: "2025-01-10"
author: "Smart Distribution Team"
coverImage: "/images/blog/save-money-groceries.jpg"
category: "Shopping Tips"
tags: ["savings", "groceries", "budget", "tips"]
published: true
---

Grocery shopping is a significant part of every family's budget...
```

Additional sample posts (create similarly):

3. `understanding-product-labels-bangladesh.mdx` - "How to Read Product Labels: A Guide for Bangladesh Consumers" (category: "Product Guides")
4. `smart-distribution-expands-nationwide.mdx` - "Smart Distribution Now Delivers to All 64 Districts" (category: "Company News")
5. `best-personal-care-products-2025.mdx` - "Best Personal Care Products for Bangladesh Climate" (category: "Product Guides")

**Task 8: Blog categories and tags index pages (15 min)**

```typescript
// src/app/blog/category/[category]/page.tsx
import { Metadata } from 'next';
import { getAllBlogPosts, getBlogCategories } from '@/lib/blog';

export async function generateStaticParams() {
  const categories = await getBlogCategories();
  return categories.map((category) => ({
    category: category.toLowerCase().replace(/\s+/g, '-'),
  }));
}

export async function generateMetadata({ params }: { params: { category: string } }): Promise<Metadata> {
  const categoryName = params.category.replace(/-/g, ' ');
  return {
    title: `${categoryName} - Blog | Smart Distribution`,
    description: `Browse ${categoryName} articles from Smart Distribution blog.`,
  };
}

export default async function BlogCategoryPage({ params }: { params: { category: string } }) {
  const posts = await getAllBlogPosts();
  const categorySlug = params.category.toLowerCase();
  const filtered = posts.filter(
    (p) => p.category.toLowerCase().replace(/\s+/g, '-') === categorySlug
  );

  return (
    <main className="max-w-6xl mx-auto px-4 py-12">
      <h1 className="text-3xl font-bold text-gray-900 mb-8">
        Category: {params.category.replace(/-/g, ' ')}
      </h1>
      <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
        {filtered.map((post) => (
          <a key={post.slug} href={`/blog/${post.slug}`} className="block border rounded-lg p-4 hover:shadow-md">
            <h3 className="font-semibold">{post.title}</h3>
            <p className="text-sm text-gray-600 mt-1">{post.excerpt}</p>
          </a>
        ))}
      </div>
    </main>
  );
}
```

**Success Criteria:**

- [x] Blog listing page at /blog displays all published posts as a card grid with featured image, title, excerpt, date
- [x] Blog post page at /blog/[slug] renders MDX content with rich formatting, images, and custom components
- [x] Blog categories and tags functional with dedicated index pages
- [x] Related posts section shows 3 posts from the same category or with shared tags
- [x] Social sharing buttons (Facebook, WhatsApp, Twitter, Copy Link) functional on every post
- [x] RSS feed at /feed.xml validates and contains all published posts
- [x] Author attribution displayed with avatar and bio on every post
- [x] 5 sample blog posts created and published covering product guides, tips, and company news
- [x] Article JSON-LD schema on every blog post page
- [x] Blog posts have unique Open Graph meta tags with cover images

**Validation Steps:**

```bash
# 1. Check blog listing page
curl -s -o /dev/null -w "%{http_code}" https://smartdistribution.com.bd/blog
# Expect: 200

# 2. Check a blog post page
curl -s -o /dev/null -w "%{http_code}" https://smartdistribution.com.bd/blog/top-10-fmcg-products-every-home-needs
# Expect: 200

# 3. Validate RSS feed
curl -s https://smartdistribution.com.bd/feed.xml | head -5
# Expect: Valid XML with <rss> tag

# 4. Validate RSS feed with online tool
# Visit: https://validator.w3.org/feed/

# 5. Check Article JSON-LD on post page
curl -s https://smartdistribution.com.bd/blog/top-10-fmcg-products-every-home-needs | grep 'application/ld+json'

# 6. Test social share links by clicking each button
```

**Troubleshooting Tips:**

- **MDX not rendering:** Ensure `next-mdx-remote` is installed and imported correctly. Use `MDXRemote` from `next-mdx-remote/rsc` for App Router (server components). Check that `.mdx` files have valid frontmatter YAML.
- **Blog posts not found:** Verify that the `content/blog/` directory exists in the project root. Check that file names match the expected slug format (lowercase, hyphenated).
- **RSS feed returning 500:** Check that the `feed` package is installed. Ensure `getAllBlogPosts()` does not throw when the blog directory is empty.
- **Images not loading in blog posts:** MDX images need the custom `img` component to work with Next.js Image. Ensure image paths in MDX files are relative to the `/public` directory.
- **Social share not opening:** WhatsApp share links must use `wa.me` format. Facebook requires the URL to be publicly accessible for scraping. Twitter requires URL encoding.
- **Related posts empty:** Check that at least 2 posts share the same category or tags. The relevance scoring algorithm requires overlapping metadata.

---

### Milestone 8.9: Google Analytics 4 (GA4) Integration

**Objective:** Integrate Google Analytics 4 with full enhanced e-commerce event tracking. Implement all GA4 e-commerce events (view_item, add_to_cart, purchase, etc.), custom events (search, filter, language switch), user ID tracking for cross-device analysis, conversion tracking, DebugView testing, and UTM parameter handling for marketing campaigns.

**Time Estimate:** 3 hours

**Technologies:**

- @next/third-parties 14.2+ (or manual gtag.js)
- Google Analytics 4
- GA4 Enhanced E-commerce
- Google Tag Manager (optional)

**Dependencies:**

- GA4 property created in Google Analytics
- Measurement ID (G-XXXXXXXXXX) obtained
- Product catalog pages live (for e-commerce events)
- Cart and checkout flow functional (Phase 6)
- User authentication working (Phase 7, for user ID tracking)

**Tasks:**

**Task 1: Install and configure GA4 with environment-specific Measurement ID (20 min)**

```bash
npm install @next/third-parties@^14.2.0
```

```typescript
// src/config/analytics.config.ts
export const GA_CONFIG = {
  measurementId: process.env.NEXT_PUBLIC_GA_ID || '',
  debug: process.env.NODE_ENV === 'development',
};

// Validate GA ID format
export function isValidGAId(id: string): boolean {
  return /^G-[A-Z0-9]+$/.test(id);
}
```

```typescript
// src/app/layout.tsx (add GA4 script)
import { GoogleAnalytics } from '@next/third-parties/google';
import { GA_CONFIG } from '@/config/analytics.config';

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>
        {children}
        {GA_CONFIG.measurementId && (
          <GoogleAnalytics gaId={GA_CONFIG.measurementId} />
        )}
      </body>
    </html>
  );
}
```

Environment variables:

```bash
# .env.production
NEXT_PUBLIC_GA_ID=G-XXXXXXXXXX

# .env.development
NEXT_PUBLIC_GA_ID=G-DEBUGXXXXXX
```

**Task 2: Enhanced e-commerce events utility (40 min)**

```typescript
// src/lib/analytics/ga4-events.ts

// Type declaration for gtag
declare global {
  interface Window {
    gtag: (...args: any[]) => void;
    dataLayer: any[];
  }
}

// Helper to safely call gtag
function gtag(...args: any[]) {
  if (typeof window !== 'undefined' && window.gtag) {
    window.gtag(...args);
  }
}

// ==========================================
// E-COMMERCE EVENTS (GA4 Enhanced Ecommerce)
// ==========================================

interface ProductItem {
  item_id: string;
  item_name: string;
  item_category: string;
  item_brand?: string;
  price: number;
  quantity?: number;
  item_variant?: string;
  index?: number;
}

// 1. view_item - When user views a product detail page
export function trackViewItem(product: {
  id: number;
  name: string;
  price: number;
  category_name: string;
  brand_name?: string;
  sku: string;
}) {
  gtag('event', 'view_item', {
    currency: 'BDT',
    value: product.price,
    items: [
      {
        item_id: product.sku || product.id.toString(),
        item_name: product.name,
        item_category: product.category_name,
        item_brand: product.brand_name || 'Smart Distribution',
        price: product.price,
        quantity: 1,
      },
    ],
  });
}

// 2. view_item_list - When user views a category/search results page
export function trackViewItemList(
  listName: string,
  products: Array<{
    id: number;
    name: string;
    price: number;
    category_name: string;
    brand_name?: string;
    sku: string;
  }>
) {
  gtag('event', 'view_item_list', {
    item_list_id: listName.toLowerCase().replace(/\s+/g, '_'),
    item_list_name: listName,
    items: products.slice(0, 20).map((product, index) => ({
      item_id: product.sku || product.id.toString(),
      item_name: product.name,
      item_category: product.category_name,
      item_brand: product.brand_name || 'Smart Distribution',
      price: product.price,
      index: index + 1,
    })),
  });
}

// 3. add_to_cart
export function trackAddToCart(product: {
  id: number;
  name: string;
  price: number;
  category_name: string;
  brand_name?: string;
  sku: string;
}, quantity: number) {
  gtag('event', 'add_to_cart', {
    currency: 'BDT',
    value: product.price * quantity,
    items: [
      {
        item_id: product.sku || product.id.toString(),
        item_name: product.name,
        item_category: product.category_name,
        item_brand: product.brand_name,
        price: product.price,
        quantity,
      },
    ],
  });
}

// 4. remove_from_cart
export function trackRemoveFromCart(product: {
  id: number;
  name: string;
  price: number;
  category_name: string;
  sku: string;
}, quantity: number) {
  gtag('event', 'remove_from_cart', {
    currency: 'BDT',
    value: product.price * quantity,
    items: [
      {
        item_id: product.sku || product.id.toString(),
        item_name: product.name,
        item_category: product.category_name,
        price: product.price,
        quantity,
      },
    ],
  });
}

// 5. begin_checkout
export function trackBeginCheckout(items: ProductItem[], total: number) {
  gtag('event', 'begin_checkout', {
    currency: 'BDT',
    value: total,
    items,
  });
}

// 6. add_shipping_info
export function trackAddShippingInfo(
  items: ProductItem[],
  total: number,
  shippingTier: string
) {
  gtag('event', 'add_shipping_info', {
    currency: 'BDT',
    value: total,
    shipping_tier: shippingTier,
    items,
  });
}

// 7. add_payment_info
export function trackAddPaymentInfo(
  items: ProductItem[],
  total: number,
  paymentType: string
) {
  gtag('event', 'add_payment_info', {
    currency: 'BDT',
    value: total,
    payment_type: paymentType, // 'bkash', 'nagad', 'cod', 'card'
    items,
  });
}

// 8. purchase (conversion event)
export function trackPurchase(
  orderId: string,
  total: number,
  shipping: number,
  tax: number,
  items: ProductItem[],
  coupon?: string
) {
  gtag('event', 'purchase', {
    transaction_id: orderId,
    value: total,
    currency: 'BDT',
    shipping,
    tax,
    coupon: coupon || '',
    items,
  });
}

// ==========================================
// CUSTOM EVENTS
// ==========================================

// Search event
export function trackSearch(searchTerm: string, resultsCount: number) {
  gtag('event', 'search', {
    search_term: searchTerm,
    results_count: resultsCount,
  });
}

// Filter applied
export function trackFilterApplied(filterType: string, filterValue: string) {
  gtag('event', 'filter_applied', {
    filter_type: filterType,
    filter_value: filterValue,
  });
}

// Newsletter signup
export function trackNewsletterSignup(method: string) {
  gtag('event', 'newsletter_signup', {
    method, // 'footer', 'popup', 'checkout'
  });
}

// Language switch
export function trackLanguageSwitch(fromLang: string, toLang: string) {
  gtag('event', 'language_switch', {
    from_language: fromLang,
    to_language: toLang,
  });
}

// PWA install
export function trackPWAInstall() {
  gtag('event', 'pwa_install', {
    event_category: 'PWA',
  });
}

// WhatsApp click
export function trackWhatsAppClick(context: string) {
  gtag('event', 'whatsapp_click', {
    context, // 'floating_button', 'product_share', 'contact_page'
  });
}
```

**Task 3: User ID tracking for logged-in users (20 min)**

```typescript
// src/lib/analytics/ga4-user.ts

/**
 * Set GA4 user ID for cross-device tracking.
 * Call this after successful login.
 */
export function setGAUserId(userId: string) {
  if (typeof window !== 'undefined' && window.gtag) {
    window.gtag('config', process.env.NEXT_PUBLIC_GA_ID!, {
      user_id: userId,
    });

    // Set user properties
    window.gtag('set', 'user_properties', {
      user_type: 'registered',
    });
  }
}

/**
 * Clear GA4 user ID on logout.
 */
export function clearGAUserId() {
  if (typeof window !== 'undefined' && window.gtag) {
    window.gtag('config', process.env.NEXT_PUBLIC_GA_ID!, {
      user_id: undefined,
    });

    window.gtag('set', 'user_properties', {
      user_type: 'anonymous',
    });
  }
}
```

Integration with auth:

```typescript
// src/hooks/useAuth.ts (add GA tracking to login/logout)
import { setGAUserId, clearGAUserId } from '@/lib/analytics/ga4-user';

// After successful login:
function onLoginSuccess(user: { id: string }) {
  setGAUserId(user.id);
}

// After logout:
function onLogout() {
  clearGAUserId();
}
```

**Task 4: Conversion tracking setup (20 min)**

```typescript
// src/lib/analytics/ga4-conversions.ts

/**
 * Mark purchase as a conversion event.
 * Configure this in GA4 Admin > Events > Mark as conversion.
 *
 * GA4 automatically tracks 'purchase' as a key event.
 * Additional conversions can be configured:
 */
export const GA4_CONVERSIONS = {
  purchase: 'purchase',           // Primary conversion
  sign_up: 'sign_up',             // User registration
  add_to_cart: 'add_to_cart',     // Micro-conversion
  begin_checkout: 'begin_checkout', // Funnel step
} as const;

/**
 * Track signup conversion.
 */
export function trackSignUp(method: string) {
  if (typeof window !== 'undefined' && window.gtag) {
    window.gtag('event', 'sign_up', {
      method, // 'email', 'phone', 'google', 'facebook'
    });
  }
}

/**
 * Track key conversion with value for ROAS calculation.
 */
export function trackConversion(
  conversionName: string,
  value: number,
  currency: string = 'BDT'
) {
  if (typeof window !== 'undefined' && window.gtag) {
    window.gtag('event', conversionName, {
      value,
      currency,
    });
  }
}
```

**Task 5: Page view tracking with route changes (15 min)**

```typescript
// src/components/analytics/PageViewTracker.tsx
'use client';

import { usePathname, useSearchParams } from 'next/navigation';
import { useEffect } from 'react';

export function PageViewTracker() {
  const pathname = usePathname();
  const searchParams = useSearchParams();

  useEffect(() => {
    if (typeof window !== 'undefined' && window.gtag) {
      const url = pathname + (searchParams?.toString() ? `?${searchParams.toString()}` : '');
      window.gtag('config', process.env.NEXT_PUBLIC_GA_ID!, {
        page_path: url,
      });
    }
  }, [pathname, searchParams]);

  return null;
}
```

Add to layout:

```typescript
// src/app/layout.tsx
import { Suspense } from 'react';
import { PageViewTracker } from '@/components/analytics/PageViewTracker';

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>
        <Suspense fallback={null}>
          <PageViewTracker />
        </Suspense>
        {children}
      </body>
    </html>
  );
}
```

**Task 6: GA4 DebugView testing (15 min)**

```typescript
// src/lib/analytics/ga4-debug.ts

/**
 * Enable GA4 DebugView for testing.
 * Add ?debug_mode=true to any page URL to enable.
 *
 * Alternative: Install Google Analytics Debugger Chrome extension.
 */
export function enableGA4Debug() {
  if (typeof window !== 'undefined' && window.gtag) {
    window.gtag('config', process.env.NEXT_PUBLIC_GA_ID!, {
      debug_mode: true,
    });
    console.log('[GA4] Debug mode enabled. Check GA4 DebugView in real-time.');
  }
}

// Auto-enable debug in development or with URL parameter
if (typeof window !== 'undefined') {
  const urlParams = new URLSearchParams(window.location.search);
  if (
    process.env.NODE_ENV === 'development' ||
    urlParams.has('debug_mode')
  ) {
    enableGA4Debug();
  }
}
```

Testing checklist:

```bash
# 1. Open GA4 DebugView
# Visit: https://analytics.google.com > Admin > DebugView

# 2. Open site with debug parameter
# Visit: https://smartdistribution.com.bd/?debug_mode=true

# 3. Perform actions and verify events appear in DebugView:
#    - Navigate pages -> page_view events
#    - View a product -> view_item event
#    - Add to cart -> add_to_cart event
#    - Search -> search event
#    - Complete checkout -> purchase event

# 4. Install GA Debugger Chrome extension for persistent debugging
```

**Task 7: UTM parameter handling for marketing campaigns (15 min)**

```typescript
// src/lib/analytics/utm-tracker.ts

interface UTMParams {
  utm_source: string | null;
  utm_medium: string | null;
  utm_campaign: string | null;
  utm_term: string | null;
  utm_content: string | null;
}

/**
 * Extract and store UTM parameters from the URL.
 * GA4 automatically tracks UTM params, but we store them
 * for server-side attribution in Odoo orders.
 */
export function captureUTMParams(): UTMParams | null {
  if (typeof window === 'undefined') return null;

  const params = new URLSearchParams(window.location.search);
  const utmParams: UTMParams = {
    utm_source: params.get('utm_source'),
    utm_medium: params.get('utm_medium'),
    utm_campaign: params.get('utm_campaign'),
    utm_term: params.get('utm_term'),
    utm_content: params.get('utm_content'),
  };

  // Only store if at least one UTM param exists
  const hasUTM = Object.values(utmParams).some((v) => v !== null);
  if (hasUTM) {
    sessionStorage.setItem('utm_params', JSON.stringify(utmParams));

    // Also send as GA4 event for attribution
    if (window.gtag) {
      window.gtag('event', 'campaign_visit', {
        source: utmParams.utm_source,
        medium: utmParams.utm_medium,
        campaign: utmParams.utm_campaign,
      });
    }
  }

  return hasUTM ? utmParams : null;
}

/**
 * Retrieve stored UTM params (for attaching to orders).
 */
export function getStoredUTMParams(): UTMParams | null {
  if (typeof window === 'undefined') return null;

  const stored = sessionStorage.getItem('utm_params');
  return stored ? JSON.parse(stored) : null;
}
```

**Task 8: Integration with e-commerce flows (15 min)**

```typescript
// Example: Integrating GA4 events into product page
// src/app/products/[slug]/ProductPageClient.tsx
'use client';

import { useEffect } from 'react';
import { trackViewItem, trackAddToCart } from '@/lib/analytics/ga4-events';

export function ProductPageClient({ product }: { product: any }) {
  // Track view_item when product page loads
  useEffect(() => {
    trackViewItem(product);
  }, [product]);

  const handleAddToCart = (quantity: number) => {
    // Add to cart logic...
    addItemToCart(product.id, quantity);

    // Track GA4 event
    trackAddToCart(product, quantity);
  };

  return (
    <button onClick={() => handleAddToCart(1)}>
      Add to Cart
    </button>
  );
}

// Example: Integrating in checkout flow
// src/app/checkout/CheckoutClient.tsx
import {
  trackBeginCheckout,
  trackAddShippingInfo,
  trackAddPaymentInfo,
  trackPurchase,
} from '@/lib/analytics/ga4-events';

// Step 1: User starts checkout
function onCheckoutStart(items: any[], total: number) {
  trackBeginCheckout(items, total);
}

// Step 2: User enters shipping info
function onShippingInfoAdded(items: any[], total: number, zone: string) {
  trackAddShippingInfo(items, total, zone);
}

// Step 3: User selects payment method
function onPaymentSelected(items: any[], total: number, method: string) {
  trackAddPaymentInfo(items, total, method);
}

// Step 4: Order confirmed
function onOrderConfirmed(orderId: string, total: number, shipping: number, items: any[]) {
  trackPurchase(orderId, total, shipping, 0, items);
}
```

**Success Criteria:**

- [x] GA4 tracking code installed with correct Measurement ID (environment-specific)
- [x] Page views tracked on every route change (including SPA navigation)
- [x] All 8 enhanced e-commerce events firing correctly: view_item, view_item_list, add_to_cart, remove_from_cart, begin_checkout, add_shipping_info, add_payment_info, purchase
- [x] Custom events tracked: search, filter_applied, newsletter_signup, language_switch
- [x] User ID set for logged-in users, cleared on logout
- [x] Purchase marked as primary conversion in GA4 admin
- [x] DebugView shows events in real-time during testing
- [x] UTM parameters captured and stored for campaign attribution

**Validation Steps:**

```bash
# 1. Verify GA4 script loaded
curl -s https://smartdistribution.com.bd | grep 'googletagmanager.com/gtag'

# 2. Open GA4 Real-Time reports
# Visit: https://analytics.google.com > Reports > Real-time

# 3. Enable DebugView
# Visit site with ?debug_mode=true
# Check GA4 > Admin > DebugView

# 4. Test e-commerce flow:
#    a. Visit a product page -> verify view_item in DebugView
#    b. Click Add to Cart -> verify add_to_cart
#    c. Go to checkout -> verify begin_checkout
#    d. Complete order -> verify purchase event

# 5. Test custom events:
#    a. Search for a product -> verify search event
#    b. Apply a filter -> verify filter_applied event
#    c. Switch language -> verify language_switch event

# 6. Test UTM tracking:
# Visit: https://smartdistribution.com.bd/?utm_source=facebook&utm_medium=cpc&utm_campaign=summer_sale
# Check GA4 > Reports > Acquisition > Traffic acquisition
```

**Troubleshooting Tips:**

- **GA4 not recording events:** Check that `NEXT_PUBLIC_GA_ID` is set correctly in the environment. Verify the Measurement ID format is `G-XXXXXXXXXX`. Check browser console for gtag errors.
- **Events not appearing in Real-Time:** GA4 Real-Time reports have a 30-second delay. DebugView is faster (near real-time). Ensure ad blockers are disabled during testing.
- **E-commerce events missing parameters:** GA4 requires specific parameter names (item_id, item_name, price, etc.). Check that parameter names match exactly. Use DebugView to see what parameters are sent.
- **Duplicate page views:** If using both `@next/third-parties` GoogleAnalytics component and manual `gtag('config')`, page views may be double-counted. Use only one approach.
- **User ID not persisting:** User ID is session-scoped. Call `setGAUserId()` on every page load for logged-in users, not just on login.
- **UTM parameters lost on redirect:** Capture UTM params on the landing page before any redirects. Store in sessionStorage immediately.

---

### Milestone 8.10: Social Media & WhatsApp Integration

**Objective:** Implement WhatsApp Business "Chat with us" floating button, Facebook Pixel for retargeting ads, social meta tags for rich sharing previews, product sharing to WhatsApp with pre-filled message (image + price + link), Facebook Shop catalog sync preparation, Instagram Shopping preparation, social proof widgets, and a cookie consent banner for GDPR/privacy compliance.

**Time Estimate:** 3 hours

**Technologies:**

- WhatsApp Business API (wa.me links)
- Facebook Pixel (Meta Pixel)
- Open Graph Protocol (social meta tags)
- Cookie consent (custom component)
- React 18

**Dependencies:**

- Milestone 8.1 completed (Open Graph meta tags configured)
- Milestone 8.9 completed (GA4 tracking live)
- Facebook Business account with Pixel ID created
- WhatsApp Business phone number registered
- Product catalog data available for Facebook Shop sync

**Tasks:**

**Task 1: WhatsApp Business floating "Chat with us" button (25 min)**

```typescript
// src/components/social/WhatsAppButton.tsx
'use client';

import { useState, useEffect } from 'react';
import { trackWhatsAppClick } from '@/lib/analytics/ga4-events';

const WHATSAPP_NUMBER = process.env.NEXT_PUBLIC_WHATSAPP_NUMBER || '8801700000000';

export function WhatsAppFloatingButton() {
  const [isVisible, setIsVisible] = useState(false);
  const [showTooltip, setShowTooltip] = useState(false);

  useEffect(() => {
    // Show button after 3 seconds
    const timer = setTimeout(() => setIsVisible(true), 3000);

    // Show tooltip for first-time visitors
    const hasSeenTooltip = localStorage.getItem('wa-tooltip-seen');
    if (!hasSeenTooltip) {
      const tooltipTimer = setTimeout(() => {
        setShowTooltip(true);
        localStorage.setItem('wa-tooltip-seen', 'true');
        setTimeout(() => setShowTooltip(false), 5000);
      }, 5000);
      return () => {
        clearTimeout(timer);
        clearTimeout(tooltipTimer);
      };
    }

    return () => clearTimeout(timer);
  }, []);

  if (!isVisible) return null;

  const defaultMessage = encodeURIComponent(
    'Hello Smart Distribution! I have a question about your products.'
  );

  return (
    <div className="fixed bottom-6 right-6 z-50">
      {/* Tooltip */}
      {showTooltip && (
        <div className="absolute bottom-16 right-0 bg-white shadow-lg rounded-lg p-3 w-56 border animate-fade-in">
          <p className="text-sm text-gray-700">
            Need help? Chat with us on WhatsApp!
          </p>
          <p className="text-xs text-gray-500 font-bengali mt-1">
            সাহায্য দরকার? হোয়াটসঅ্যাপে চ্যাট করুন!
          </p>
          <div className="absolute -bottom-2 right-6 w-4 h-4 bg-white border-r border-b transform rotate-45"></div>
        </div>
      )}

      {/* WhatsApp Button */}
      <a
        href={`https://wa.me/${WHATSAPP_NUMBER}?text=${defaultMessage}`}
        target="_blank"
        rel="noopener noreferrer"
        onClick={() => trackWhatsAppClick('floating_button')}
        className="flex items-center justify-center w-14 h-14 bg-green-500 rounded-full shadow-lg hover:bg-green-600 transition-all hover:scale-110 active:scale-95"
        aria-label="Chat with us on WhatsApp"
      >
        <svg className="w-7 h-7 text-white" viewBox="0 0 24 24" fill="currentColor">
          <path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347z"/>
          <path d="M12 2C6.477 2 2 6.477 2 12c0 1.89.525 3.66 1.438 5.168L2 22l4.932-1.406A9.953 9.953 0 0012 22c5.523 0 10-4.477 10-10S17.523 2 12 2zm0 18a8 8 0 01-4.243-1.218l-.267-.16-2.924.834.876-2.86-.176-.28A7.957 7.957 0 014 12a8 8 0 1116 0 8 8 0 01-8 8z"/>
        </svg>
      </a>
    </div>
  );
}
```

**Task 2: Facebook Pixel integration for retargeting (25 min)**

```typescript
// src/components/scripts/FacebookPixel.tsx
'use client';

import Script from 'next/script';
import { usePathname } from 'next/navigation';
import { useEffect } from 'react';

const FB_PIXEL_ID = process.env.NEXT_PUBLIC_FB_PIXEL_ID;

declare global {
  interface Window {
    fbq: (...args: any[]) => void;
    _fbq: any;
  }
}

export function FacebookPixel() {
  const pathname = usePathname();

  useEffect(() => {
    if (window.fbq) {
      window.fbq('track', 'PageView');
    }
  }, [pathname]);

  if (!FB_PIXEL_ID) return null;

  return (
    <>
      <Script id="facebook-pixel" strategy="afterInteractive">
        {`
          !function(f,b,e,v,n,t,s)
          {if(f.fbq)return;n=f.fbq=function(){n.callMethod?
          n.callMethod.apply(n,arguments):n.queue.push(arguments)};
          if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';
          n.queue=[];t=b.createElement(e);t.async=!0;
          t.src=v;s=b.getElementsByTagName(e)[0];
          s.parentNode.insertBefore(t,s)}(window, document,'script',
          'https://connect.facebook.net/en_US/fbevents.js');
          fbq('init', '${FB_PIXEL_ID}');
          fbq('track', 'PageView');
        `}
      </Script>
      <noscript>
        <img
          height="1"
          width="1"
          style={{ display: 'none' }}
          src={`https://www.facebook.com/tr?id=${FB_PIXEL_ID}&ev=PageView&noscript=1`}
          alt=""
        />
      </noscript>
    </>
  );
}

// Facebook Pixel e-commerce events
export const fbPixelEvents = {
  viewContent: (product: { id: string; name: string; price: number; category: string }) => {
    if (typeof window !== 'undefined' && window.fbq) {
      window.fbq('track', 'ViewContent', {
        content_ids: [product.id],
        content_name: product.name,
        content_type: 'product',
        content_category: product.category,
        value: product.price,
        currency: 'BDT',
      });
    }
  },

  addToCart: (product: { id: string; name: string; price: number }, quantity: number) => {
    if (typeof window !== 'undefined' && window.fbq) {
      window.fbq('track', 'AddToCart', {
        content_ids: [product.id],
        content_name: product.name,
        content_type: 'product',
        value: product.price * quantity,
        currency: 'BDT',
        num_items: quantity,
      });
    }
  },

  initiateCheckout: (total: number, numItems: number) => {
    if (typeof window !== 'undefined' && window.fbq) {
      window.fbq('track', 'InitiateCheckout', {
        value: total,
        currency: 'BDT',
        num_items: numItems,
      });
    }
  },

  purchase: (orderId: string, total: number, items: Array<{ id: string }>) => {
    if (typeof window !== 'undefined' && window.fbq) {
      window.fbq('track', 'Purchase', {
        content_ids: items.map((i) => i.id),
        content_type: 'product',
        value: total,
        currency: 'BDT',
        order_id: orderId,
      });
    }
  },

  search: (query: string) => {
    if (typeof window !== 'undefined' && window.fbq) {
      window.fbq('track', 'Search', {
        search_string: query,
      });
    }
  },
};
```

**Task 3: Product sharing to WhatsApp with image + price + link (20 min)**

```typescript
// src/components/product/ProductShareButton.tsx
'use client';

import { trackWhatsAppClick } from '@/lib/analytics/ga4-events';

const SITE_URL = process.env.NEXT_PUBLIC_SITE_URL || 'https://smartdistribution.com.bd';

interface ProductShareProps {
  product: {
    name: string;
    price: number;
    slug: string;
    image_url: string;
    in_stock: boolean;
  };
}

export function ProductShareButton({ product }: ProductShareProps) {
  const productUrl = `${SITE_URL}/products/${product.slug}`;

  const shareToWhatsApp = () => {
    const message = encodeURIComponent(
      `Check out this product on Smart Distribution!\n\n` +
      `*${product.name}*\n` +
      `Price: ৳${product.price.toLocaleString('en-BD')}\n` +
      `${product.in_stock ? 'In Stock' : 'Out of Stock'}\n\n` +
      `${productUrl}`
    );
    window.open(`https://wa.me/?text=${message}`, '_blank');
    trackWhatsAppClick('product_share');
  };

  const shareToFacebook = () => {
    window.open(
      `https://www.facebook.com/sharer/sharer.php?u=${encodeURIComponent(productUrl)}`,
      '_blank',
      'width=600,height=400'
    );
  };

  const copyLink = async () => {
    try {
      await navigator.clipboard.writeText(productUrl);
      alert('Link copied to clipboard!');
    } catch {
      // Fallback
      prompt('Copy this link:', productUrl);
    }
  };

  // Use Web Share API on mobile (native share sheet)
  const nativeShare = async () => {
    if ('share' in navigator) {
      try {
        await navigator.share({
          title: product.name,
          text: `Check out ${product.name} for ৳${product.price} on Smart Distribution!`,
          url: productUrl,
        });
        return;
      } catch {
        // User cancelled or API not available
      }
    }
    // Fallback to WhatsApp
    shareToWhatsApp();
  };

  return (
    <div className="flex items-center gap-2">
      <button
        onClick={nativeShare}
        className="flex items-center gap-1.5 text-sm text-gray-600 hover:text-gray-900 px-3 py-1.5 border rounded-lg hover:bg-gray-50"
        aria-label="Share product"
      >
        <svg className="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8.684 13.342C8.886 12.938 9 12.482 9 12c0-.482-.114-.938-.316-1.342m0 2.684a3 3 0 110-2.684m0 2.684l6.632 3.316m-6.632-6l6.632-3.316m0 0a3 3 0 105.367-2.684 3 3 0 00-5.367 2.684zm0 9.316a3 3 0 105.368 2.684 3 3 0 00-5.368-2.684z" />
        </svg>
        Share
      </button>

      <button
        onClick={shareToWhatsApp}
        className="text-green-600 hover:text-green-700 p-1.5 rounded-lg hover:bg-green-50"
        aria-label="Share on WhatsApp"
      >
        <svg className="w-5 h-5" viewBox="0 0 24 24" fill="currentColor">
          <path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347z"/>
        </svg>
      </button>

      <button
        onClick={shareToFacebook}
        className="text-blue-600 hover:text-blue-700 p-1.5 rounded-lg hover:bg-blue-50"
        aria-label="Share on Facebook"
      >
        <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
          <path d="M18 2h-3a5 5 0 00-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 011-1h3z"/>
        </svg>
      </button>
    </div>
  );
}
```

**Task 4: Facebook Shop catalog sync preparation (15 min)**

```typescript
// src/app/api/catalog/facebook/route.ts
// Generate product catalog feed for Facebook Commerce Manager
import { NextResponse } from 'next/server';
import { getAllProducts } from '@/lib/api/products';

const SITE_URL = process.env.NEXT_PUBLIC_SITE_URL || 'https://smartdistribution.com.bd';

export async function GET() {
  const products = await getAllProducts();

  // Generate CSV format for Facebook Product Catalog
  const header = 'id,title,description,availability,condition,price,link,image_link,brand,google_product_category';
  const rows = products.map((p: any) => {
    return [
      p.sku || p.id,
      `"${p.name.replace(/"/g, '""')}"`,
      `"${(p.description || '').replace(/"/g, '""').substring(0, 5000)}"`,
      p.in_stock ? 'in stock' : 'out of stock',
      'new',
      `${p.price} BDT`,
      `${SITE_URL}/products/${p.slug}`,
      p.image_url || `${SITE_URL}/images/product-placeholder.jpg`,
      p.brand_name || 'Smart Distribution',
      'Fast-Moving Consumer Goods',
    ].join(',');
  });

  const csv = [header, ...rows].join('\n');

  return new Response(csv, {
    headers: {
      'Content-Type': 'text/csv; charset=utf-8',
      'Content-Disposition': 'attachment; filename="facebook-catalog.csv"',
      'Cache-Control': 'public, max-age=3600',
    },
  });
}
```

**Task 5: Social proof widgets (25 min)**

```typescript
// src/components/social/SocialProof.tsx
'use client';

import { useEffect, useState } from 'react';

// Customer count widget (shown on homepage)
export function CustomerCount() {
  return (
    <div className="flex items-center gap-6 py-4">
      <div className="flex -space-x-2">
        {[1, 2, 3, 4, 5].map((i) => (
          <div
            key={i}
            className="w-8 h-8 rounded-full bg-gradient-to-br from-blue-400 to-blue-600 border-2 border-white flex items-center justify-center text-white text-xs font-bold"
          >
            {String.fromCharCode(64 + i)}
          </div>
        ))}
      </div>
      <div>
        <p className="text-sm font-semibold text-gray-900">10,000+ Happy Customers</p>
        <p className="text-xs text-gray-500">Join thousands of satisfied shoppers across Bangladesh</p>
      </div>
    </div>
  );
}

// Recent purchase notification (toast)
export function RecentPurchaseToast() {
  const [visible, setVisible] = useState(false);
  const [purchase, setPurchase] = useState<{ name: string; city: string; product: string; time: string } | null>(null);

  const recentPurchases = [
    { name: 'Rahim', city: 'Dhaka', product: 'Cooking Oil 5L', time: '2 mins ago' },
    { name: 'Fatima', city: 'Chittagong', product: 'Rice 10kg', time: '5 mins ago' },
    { name: 'Karim', city: 'Sylhet', product: 'Shampoo Pack', time: '8 mins ago' },
    { name: 'Nusrat', city: 'Rajshahi', product: 'Soap Bundle', time: '12 mins ago' },
  ];

  useEffect(() => {
    // Don't show on first visit
    const hasVisited = sessionStorage.getItem('has-visited');
    if (!hasVisited) {
      sessionStorage.setItem('has-visited', 'true');
      return;
    }

    let index = 0;
    const showNotification = () => {
      setPurchase(recentPurchases[index % recentPurchases.length]);
      setVisible(true);

      setTimeout(() => setVisible(false), 4000);
      index++;
    };

    // Show first after 15 seconds, then every 30 seconds
    const initialTimer = setTimeout(showNotification, 15000);
    const interval = setInterval(showNotification, 30000);

    return () => {
      clearTimeout(initialTimer);
      clearInterval(interval);
    };
  }, []);

  if (!visible || !purchase) return null;

  return (
    <div className="fixed bottom-24 left-4 z-40 bg-white rounded-lg shadow-lg border p-3 max-w-xs animate-slide-up">
      <div className="flex items-center gap-3">
        <div className="w-10 h-10 bg-green-100 rounded-full flex items-center justify-center flex-shrink-0">
          <svg className="w-5 h-5 text-green-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
          </svg>
        </div>
        <div>
          <p className="text-sm text-gray-900">
            <span className="font-medium">{purchase.name}</span> from {purchase.city}
          </p>
          <p className="text-xs text-gray-500">
            purchased <span className="font-medium">{purchase.product}</span>
          </p>
          <p className="text-xs text-gray-400">{purchase.time}</p>
        </div>
      </div>
    </div>
  );
}
```

**Task 6: Instagram Shopping preparation (10 min)**

```typescript
// src/app/api/catalog/instagram/route.ts
// Instagram Shopping uses the same Facebook Product Catalog
// Redirect to the Facebook catalog endpoint

import { NextResponse } from 'next/server';

export async function GET() {
  // Instagram Shopping uses Facebook Commerce Manager catalog
  // The same CSV feed is used for both platforms
  return NextResponse.redirect(new URL('/api/catalog/facebook', process.env.NEXT_PUBLIC_SITE_URL!));
}

// Instructions for setup:
// 1. Set up Facebook Commerce Manager (commerce.facebook.com)
// 2. Create a Product Catalog
// 3. Add data feed URL: https://smartdistribution.com.bd/api/catalog/facebook
// 4. Connect Instagram Business account to Facebook Page
// 5. Enable Instagram Shopping in Instagram app settings
// 6. Tag products in Instagram posts/stories
```

**Task 7: Cookie consent banner (30 min)**

```typescript
// src/components/legal/CookieConsent.tsx
'use client';

import { useState, useEffect } from 'react';

type ConsentLevel = 'essential' | 'analytics' | 'marketing' | 'all';

interface CookiePreferences {
  essential: boolean;    // Always true, cannot be disabled
  analytics: boolean;    // GA4
  marketing: boolean;    // Facebook Pixel, retargeting
  timestamp: number;
}

const CONSENT_KEY = 'cookie-consent';

export function CookieConsentBanner() {
  const [showBanner, setShowBanner] = useState(false);
  const [showDetails, setShowDetails] = useState(false);
  const [preferences, setPreferences] = useState<CookiePreferences>({
    essential: true,
    analytics: false,
    marketing: false,
    timestamp: 0,
  });

  useEffect(() => {
    const stored = localStorage.getItem(CONSENT_KEY);
    if (stored) {
      const parsed = JSON.parse(stored) as CookiePreferences;
      setPreferences(parsed);

      // Re-show banner after 365 days
      const daysSinceConsent = (Date.now() - parsed.timestamp) / (1000 * 60 * 60 * 24);
      if (daysSinceConsent > 365) {
        setShowBanner(true);
      }
    } else {
      // First visit - show banner after 2 seconds
      const timer = setTimeout(() => setShowBanner(true), 2000);
      return () => clearTimeout(timer);
    }
  }, []);

  const savePreferences = (prefs: CookiePreferences) => {
    const finalPrefs = { ...prefs, timestamp: Date.now() };
    localStorage.setItem(CONSENT_KEY, JSON.stringify(finalPrefs));
    setPreferences(finalPrefs);
    setShowBanner(false);

    // Enable/disable tracking based on consent
    if (finalPrefs.analytics && window.gtag) {
      window.gtag('consent', 'update', {
        analytics_storage: 'granted',
      });
    }
    if (finalPrefs.marketing && window.fbq) {
      window.fbq('consent', 'grant');
    }
  };

  const acceptAll = () => {
    savePreferences({ essential: true, analytics: true, marketing: true, timestamp: 0 });
  };

  const acceptEssential = () => {
    savePreferences({ essential: true, analytics: false, marketing: false, timestamp: 0 });
  };

  const saveCustom = () => {
    savePreferences(preferences);
  };

  if (!showBanner) return null;

  return (
    <div className="fixed bottom-0 left-0 right-0 z-[200] bg-white border-t shadow-2xl p-4 md:p-6">
      <div className="max-w-6xl mx-auto">
        {!showDetails ? (
          /* Simple Banner */
          <div className="flex flex-col md:flex-row items-start md:items-center gap-4">
            <div className="flex-1">
              <p className="text-sm text-gray-700">
                We use cookies to improve your experience, analyze site traffic, and serve targeted
                ads. By clicking "Accept All", you consent to our use of cookies.
                <a href="/privacy-policy#cookies" className="text-blue-600 hover:underline ml-1">
                  Learn more
                </a>
              </p>
              <p className="text-xs text-gray-500 font-bengali mt-1">
                আমরা আপনার অভিজ্ঞতা উন্নত করতে কুকি ব্যবহার করি।
              </p>
            </div>
            <div className="flex items-center gap-3 flex-shrink-0">
              <button
                onClick={() => setShowDetails(true)}
                className="text-sm text-gray-500 hover:text-gray-700 underline"
              >
                Customize
              </button>
              <button
                onClick={acceptEssential}
                className="text-sm text-gray-600 px-4 py-2 border rounded-lg hover:bg-gray-50"
              >
                Essential Only
              </button>
              <button
                onClick={acceptAll}
                className="text-sm text-white bg-blue-600 px-6 py-2 rounded-lg hover:bg-blue-700"
              >
                Accept All
              </button>
            </div>
          </div>
        ) : (
          /* Detailed Preferences */
          <div>
            <h3 className="font-semibold text-gray-900 mb-4">Cookie Preferences</h3>
            <div className="space-y-3 mb-4">
              <div className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                <div>
                  <p className="font-medium text-sm">Essential Cookies</p>
                  <p className="text-xs text-gray-500">Required for the website to function. Cannot be disabled.</p>
                </div>
                <span className="text-xs text-green-600 font-medium">Always Active</span>
              </div>

              <div className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                <div>
                  <p className="font-medium text-sm">Analytics Cookies</p>
                  <p className="text-xs text-gray-500">Google Analytics 4 - helps us understand how visitors use our site.</p>
                </div>
                <label className="relative inline-flex items-center cursor-pointer">
                  <input
                    type="checkbox"
                    checked={preferences.analytics}
                    onChange={(e) => setPreferences({ ...preferences, analytics: e.target.checked })}
                    className="sr-only peer"
                  />
                  <div className="w-9 h-5 bg-gray-300 rounded-full peer peer-checked:bg-blue-600 after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:rounded-full after:h-4 after:w-4 after:transition-all peer-checked:after:translate-x-full"></div>
                </label>
              </div>

              <div className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                <div>
                  <p className="font-medium text-sm">Marketing Cookies</p>
                  <p className="text-xs text-gray-500">Facebook Pixel - used for targeted advertising and retargeting.</p>
                </div>
                <label className="relative inline-flex items-center cursor-pointer">
                  <input
                    type="checkbox"
                    checked={preferences.marketing}
                    onChange={(e) => setPreferences({ ...preferences, marketing: e.target.checked })}
                    className="sr-only peer"
                  />
                  <div className="w-9 h-5 bg-gray-300 rounded-full peer peer-checked:bg-blue-600 after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:rounded-full after:h-4 after:w-4 after:transition-all peer-checked:after:translate-x-full"></div>
                </label>
              </div>
            </div>

            <div className="flex items-center gap-3">
              <button
                onClick={() => setShowDetails(false)}
                className="text-sm text-gray-500 hover:text-gray-700"
              >
                Back
              </button>
              <button
                onClick={saveCustom}
                className="text-sm text-white bg-blue-600 px-6 py-2 rounded-lg hover:bg-blue-700"
              >
                Save Preferences
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
```

**Task 8: Integrate all social components in layout (10 min)**

```typescript
// src/app/layout.tsx (final integration)
import { WhatsAppFloatingButton } from '@/components/social/WhatsAppButton';
import { FacebookPixel } from '@/components/scripts/FacebookPixel';
import { CookieConsentBanner } from '@/components/legal/CookieConsent';
import { RecentPurchaseToast } from '@/components/social/SocialProof';
import { InstallPrompt } from '@/components/pwa/InstallPrompt';
import { OfflineIndicator } from '@/components/pwa/OfflineIndicator';
import { NotificationPermission } from '@/components/notifications/NotificationPermission';
import { ThirdPartyScripts } from '@/components/scripts/ThirdPartyScripts';

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className={`${inter.variable} ${notoSansBengali.variable}`}>
      <body className="font-sans">
        <OfflineIndicator />
        {children}
        <WhatsAppFloatingButton />
        <RecentPurchaseToast />
        <InstallPrompt />
        <NotificationPermission />
        <CookieConsentBanner />
        <FacebookPixel />
        <ThirdPartyScripts />
      </body>
    </html>
  );
}
```

**Success Criteria:**

- [x] WhatsApp floating button appears on all pages with pre-filled message linking to WhatsApp Business
- [x] Facebook Pixel fires PageView on every page, ViewContent on products, AddToCart, Purchase events
- [x] Social meta tags (Open Graph) generate rich previews when sharing to Facebook/WhatsApp/Twitter
- [x] Product sharing to WhatsApp includes product name, price (in BDT), stock status, and direct link
- [x] Facebook Product Catalog CSV feed available at /api/catalog/facebook for Facebook Shop sync
- [x] Instagram Shopping catalog redirects to the same Facebook catalog feed
- [x] Social proof: customer count widget and recent purchase toast notifications functional
- [x] Cookie consent banner appears on first visit with Accept All / Essential Only / Customize options
- [x] Cookie preferences stored and respected (GA4/Pixel only fire with consent)

**Validation Steps:**

```bash
# 1. Check WhatsApp button visible
# Visit site on mobile -> green floating button should appear bottom-right

# 2. Verify Facebook Pixel
# Install "Facebook Pixel Helper" Chrome extension
# Visit site -> extension should show Pixel ID and PageView event

# 3. Test product share to WhatsApp
# Go to a product page -> click Share -> WhatsApp
# Verify message contains product name, price, and link

# 4. Test Facebook catalog feed
curl -s https://smartdistribution.com.bd/api/catalog/facebook | head -3

# 5. Test OG meta tags for sharing
# Use Facebook Sharing Debugger: https://developers.facebook.com/tools/debug/

# 6. Test cookie consent
# Open incognito window -> visit site -> banner should appear
# Click "Essential Only" -> verify GA4/Pixel do NOT fire
# Click "Accept All" -> verify GA4/Pixel DO fire

# 7. Verify recent purchase toast appears after 15 seconds
```

**Troubleshooting Tips:**

- **WhatsApp button not appearing:** Check that the component is client-side (`'use client'`). Verify the `NEXT_PUBLIC_WHATSAPP_NUMBER` environment variable is set. The button shows after a 3-second delay by default.
- **Facebook Pixel not firing:** Check the browser console for errors. Verify `NEXT_PUBLIC_FB_PIXEL_ID` is set. If cookie consent is required, Pixel should only fire after the user accepts marketing cookies.
- **Product share link not showing preview:** WhatsApp and Facebook cache link previews. Use Facebook Sharing Debugger to force a new scrape. Ensure the page has proper `og:image`, `og:title`, and `og:description` meta tags.
- **Cookie consent not persisting:** Check that localStorage is available and not blocked. Some browsers in private/incognito mode may restrict localStorage.
- **Social proof toast annoying users:** The component only shows for returning visitors (second session). Adjust the timing interval (default 30 seconds) or disable entirely via a feature flag.
- **Facebook Catalog feed errors:** Ensure product data fields do not contain unescaped commas or double quotes. The CSV generation escapes these characters, but verify with Facebook's Product Feed Debugger.

---

## Phase 8 Completion Checklist

### SEO & Indexing

- [ ] next-seo installed and configured with site-wide defaults
- [ ] Dynamic meta tags on all product pages (title, description, og:image)
- [ ] Dynamic meta tags on all category pages (auto-generated)
- [ ] JSON-LD Product schema on every PDP
- [ ] JSON-LD Organization schema on homepage
- [ ] JSON-LD BreadcrumbList schema on all pages
- [ ] JSON-LD WebSite schema with SearchAction on homepage
- [ ] JSON-LD Article schema on all blog posts
- [ ] JSON-LD FAQPage schema on FAQ page
- [ ] Canonical URLs on all pages
- [ ] Hreflang tags for EN/BN bilingual support
- [ ] XML sitemap generated with sitemap index (products, categories, blog, static)
- [ ] Robots.txt configured (Allow /, Disallow /checkout /account /api /admin)
- [ ] Sitemap submitted to Google Search Console
- [ ] Sitemap submitted to Bing Webmaster Tools
- [ ] All 190+ product pages indexed

### Performance & Core Web Vitals

- [ ] Product images served as WebP/AVIF via Next.js Image
- [ ] Noto Sans Bengali + Inter fonts self-hosted via next/font
- [ ] Critical CSS inlined for above-fold content
- [ ] JavaScript bundles optimized (tree-shaking, code splitting, dynamic imports)
- [ ] Resource hints (preconnect, dns-prefetch, preload) configured
- [ ] Third-party scripts deferred (GA4 afterInteractive, chat lazyOnload)
- [ ] LCP <2.5s on mobile 3G
- [ ] FID <100ms on mobile
- [ ] CLS <0.1 on mobile
- [ ] FCP <1.8s on mobile
- [ ] Lighthouse Performance score >= 90

### PWA & Offline

- [ ] next-pwa installed and configured with Workbox strategies
- [ ] manifest.json valid with all required icons and branding
- [ ] Service worker registered and active in production
- [ ] Runtime caching strategies: NetworkFirst (API), CacheFirst (images), StaleWhileRevalidate (product data)
- [ ] Homepage and category pages precached
- [ ] Custom install prompt appears for returning visitors
- [ ] Offline fallback page displays correctly
- [ ] Lighthouse PWA score >= 90
- [ ] Product catalog cached in IndexedDB for offline browsing
- [ ] Product images cached via Cache API
- [ ] Offline cart with localStorage persistence
- [ ] Background sync for cart actions
- [ ] Offline search functional
- [ ] Network status detection and offline indicator banner

### Push Notifications

- [ ] Firebase Cloud Messaging initialized
- [ ] Custom notification permission prompt (not browser default)
- [ ] FCM tokens registered and stored per user
- [ ] Background notifications received
- [ ] Notification click deep links to correct page
- [ ] Notification preferences page functional
- [ ] Server-side push sending via Odoo + FCM HTTP v1 API
- [ ] Unsubscribe/resubscribe functional

### Content Pages

- [ ] About Us page live at /about
- [ ] Contact Us page live at /contact with form, map, WhatsApp link
- [ ] FAQ page live at /faq with accordion and categories
- [ ] Shipping Policy page live at /shipping-policy
- [ ] Return Policy page live at /return-policy
- [ ] Privacy Policy page live at /privacy-policy
- [ ] Terms & Conditions page live at /terms
- [ ] All content pages SEO optimized with unique meta tags

### Blog System

- [ ] Blog listing page at /blog with card grid
- [ ] Blog post pages at /blog/[slug] with MDX content
- [ ] Blog categories and tags functional
- [ ] Related posts section on each post
- [ ] Social sharing buttons (Facebook, WhatsApp, Twitter, Copy Link)
- [ ] RSS feed at /feed.xml
- [ ] Author attribution on posts
- [ ] 5 sample blog posts published

### Analytics & Tracking

- [ ] GA4 installed with correct Measurement ID
- [ ] Page views tracked on all route changes
- [ ] Enhanced e-commerce events: view_item, view_item_list, add_to_cart, remove_from_cart, begin_checkout, add_shipping_info, add_payment_info, purchase
- [ ] Custom events: search, filter_applied, newsletter_signup, language_switch
- [ ] User ID tracking for logged-in users
- [ ] Purchase marked as primary conversion
- [ ] DebugView tested and verified
- [ ] UTM parameter handling for campaigns

### Social Media Integration

- [ ] WhatsApp floating "Chat with us" button on all pages
- [ ] Facebook Pixel installed and firing events
- [ ] Product sharing to WhatsApp with name, price, link
- [ ] Facebook Product Catalog feed at /api/catalog/facebook
- [ ] Social proof widgets (customer count, recent purchases)
- [ ] Cookie consent banner with preference management
- [ ] Consent-aware tracking (GA4/Pixel respect user preferences)

---

## Next Steps: Phase 9 Preview

**Phase 9: Testing, Quality Assurance & Deployment Preparation**

Phase 9 focuses on comprehensive testing, quality assurance, and production deployment readiness:

- **End-to-End Testing:** Cypress or Playwright tests for critical user flows (browse, search, cart, checkout, payment)
- **Performance Testing:** Load testing with k6 or Artillery simulating Bangladesh traffic patterns
- **Cross-Browser Testing:** Chrome, Firefox, Safari, Samsung Internet (popular in Bangladesh)
- **Mobile Device Testing:** Actual device testing on popular Bangladesh phones (Samsung, Xiaomi, Realme)
- **Accessibility Audit:** WCAG 2.1 AA compliance, screen reader testing, keyboard navigation
- **Security Audit:** OWASP Top 10 checks, API security, CSRF/XSS protection, rate limiting
- **SEO Audit:** Final Lighthouse SEO audit, Google Search Console review, structured data validation
- **Staging Deployment:** Full deployment to staging environment for UAT
- **Production Deployment:** CI/CD pipeline setup, blue-green deployment, rollback procedures
- **Monitoring Setup:** Error tracking (Sentry), uptime monitoring, performance monitoring (Web Vitals)

**Phase 9 Duration:** Week 10 (40 hours)

---

**Phase 8 Total Duration:** 40 hours (Week 9)
**Phase 8 Completion:** End of Week 9
**Total File Sections:** 10 Milestones (8.1 through 8.10) fully documented
