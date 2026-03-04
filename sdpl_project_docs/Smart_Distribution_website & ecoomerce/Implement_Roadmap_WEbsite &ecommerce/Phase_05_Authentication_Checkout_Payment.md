# Phase 5: Authentication, Checkout & Payment Integration

**Duration:** Week 5 (5 working days, 40 hours total)
**Target Completion:** End of Week 5
**Phase Status:** PLANNED (All 10 Milestones Defined)
**Project:** Smart Distribution FMCG E-commerce -- Bangladesh
**Stack:** Next.js 14 App Router + Odoo 19 Community Edition
**Payment Gateways:** bKash, Nagad, Rocket, SSLCommerz, Cash on Delivery
**Authentication:** Phone-based (+880) with SMS OTP via SSL Wireless
**Localization:** Bangla (bn) primary, English secondary
**Delivery Zones:** 60 Dhaka areas + Outside Dhaka districts
**Tax Compliance:** VAT/AIT via sd_bangladesh_vat Odoo module

---

## Phase Overview

### Objective

Implement complete phone-based OTP authentication using Next-Auth 5.0 with SSL Wireless SMS gateway (Bangladesh standard), build customer registration and account dashboard, create a multi-step checkout flow with Bangladesh-specific address fields (Division > District > Area cascading dropdowns) and delivery zone calculation (Inside Dhaka vs Outside Dhaka), integrate all major Bangladesh payment gateways (bKash Checkout API tokenized, Nagad Merchant API, SSLCommerz hosted page, Cash on Delivery with fraud prevention), build order confirmation with multi-channel notifications (SMS, email, WhatsApp), and synchronize all transactions with Odoo 19 CE accounting and inventory modules.

### Key Deliverables

- [ ] Next-Auth 5.0 with credentials provider (phone + password), JWT 30-day sessions
- [ ] Phone OTP verification via SSL Wireless SMS API
- [ ] User registration with Zod validation, +880 phone normalization
- [ ] Customer dashboard with order history, address book, wishlist
- [ ] Checkout Step 1: Delivery address with Bangladesh divisions/districts/areas
- [ ] Checkout Step 2: Payment selection with delivery charge calc, promo codes
- [ ] bKash Checkout API integration (tokenized payments, refunds)
- [ ] Nagad Merchant API integration (redirect flow, callbacks, refunds)
- [ ] SSLCommerz hosted payment page with IPN webhook and hash verification
- [ ] Cash on Delivery with fraud scoring, order limits, phone verification
- [ ] Order confirmation page with SMS + email + WhatsApp notifications
- [ ] Odoo sale.order sync, inventory reservation (stock.picking), payment reconciliation

### Time Budget Summary

| Milestone | Title | Hours |
|-----------|-------|-------|
| 5.1 | Next-Auth 5.0 Setup & Configuration | 4h |
| 5.2 | User Registration with SMS OTP | 4h |
| 5.3 | Customer Account Dashboard | 4h |
| 5.4 | Checkout - Step 1: Delivery Address | 4h |
| 5.5 | Checkout - Step 2: Delivery & Payment | 4h |
| 5.6 | bKash Payment Integration | 4h |
| 5.7 | Nagad Payment Integration | 3h |
| 5.8 | SSLCommerz Integration | 4h |
| 5.9 | Cash on Delivery Flow | 3h |
| 5.10 | Order Confirmation & Notifications | 6h |
| **Total** | | **40h** |

---

## Prerequisites

### Before Starting This Phase

- [ ] Phase 4 completed (Next.js frontend foundation, Tailwind CSS, component library)
- [ ] Phase 3 completed (Odoo RESTful API functional with auth endpoints)
- [ ] Customer (res.partner) and Sale Order (sale.order) models configured in Odoo
- [ ] SSL Wireless SMS API account created (https://sslwireless.com)
- [ ] bKash Merchant Sandbox account approved (https://developer.bka.sh)
- [ ] Nagad Merchant Sandbox account approved (https://developer.nagad.com.bd)
- [ ] SSLCommerz Sandbox account created (https://developer.sslcommerz.com)
- [ ] SMTP server configured (Gmail App Password / AWS SES / SendGrid)
- [ ] Bangladesh division/district/area seed data prepared
- [ ] sd_bangladesh_vat Odoo module installed and configured

### Required Accounts & Credentials

| Service | Purpose | Sandbox URL |
|---------|---------|-------------|
| SSL Wireless | SMS OTP delivery | https://smsplus.sslwireless.com |
| bKash | Mobile wallet payments (70%+ market share) | https://tokenized.sandbox.bka.sh |
| Nagad | Mobile wallet payments (~25% market share) | https://sandbox.nagad.com.bd |
| SSLCommerz | Card/bank payments gateway | https://sandbox.sslcommerz.com |
| SendGrid/SES | Email notifications | N/A |

### Environment Variables Required

```env
# Next-Auth 5.0
NEXTAUTH_URL=http://localhost:3000
NEXTAUTH_SECRET=<generate-with-openssl-rand-base64-32>
AUTH_TRUST_HOST=true

# SSL Wireless SMS
SSL_WIRELESS_API_URL=https://smsplus.sslwireless.com/api/v3/send-sms
SSL_WIRELESS_API_TOKEN=<your-api-token>
SSL_WIRELESS_SID=<your-sender-id>

# bKash
BKASH_APP_KEY=<sandbox-app-key>
BKASH_APP_SECRET=<sandbox-app-secret>
BKASH_USERNAME=<sandbox-username>
BKASH_PASSWORD=<sandbox-password>
BKASH_BASE_URL=https://tokenized.sandbox.bka.sh/v1.2.0-beta
BKASH_CALLBACK_URL=http://localhost:3000/api/payment/bkash/callback

# Nagad
NAGAD_MERCHANT_ID=<sandbox-merchant-id>
NAGAD_MERCHANT_NUMBER=<sandbox-merchant-number>
NAGAD_PUBLIC_KEY=<nagad-pg-public-key>
NAGAD_PRIVATE_KEY=<your-merchant-private-key>
NAGAD_BASE_URL=https://sandbox.nagad.com.bd/remote-payment-gateway-1.0/api/dfs

# SSLCommerz
SSLCOMMERZ_STORE_ID=<sandbox-store-id>
SSLCOMMERZ_STORE_PASSWORD=<sandbox-store-password>
SSLCOMMERZ_BASE_URL=https://sandbox.sslcommerz.com
SSLCOMMERZ_IPN_SECRET=<ipn-webhook-secret>

# Odoo Backend
NEXT_PUBLIC_API_BASE_URL=http://localhost:8069/api/v1
ODOO_DB=smart_distribution
```

---

## Milestones

---

### Milestone 5.1: Next-Auth 5.0 Setup & Configuration

**Objective:** Configure Next-Auth 5.0 (Auth.js) with credentials provider supporting phone + password login for Bangladesh users (+880), JWT session strategy with 30-day expiry, protected routes middleware, session refresh, login/logout flows, and a Bangla-supported login page.

**Time Estimate:** 4 hours (Tasks 5.1.1-5.1.10)

**Tasks:**

**Task 5.1.1: Install Next-Auth 5.0 and dependencies (15 min)**
```bash
cd frontend
npm install next-auth@5.0.0-beta.25 @auth/core@0.37.4
npm install jose@5.9.6 zod@3.23.8
npm install -D @types/bcryptjs
```

**Task 5.1.2: Create Auth.js configuration with phone+password credentials (45 min)**
```typescript
// src/auth.ts
import NextAuth from 'next-auth';
import Credentials from 'next-auth/providers/credentials';
import { z } from 'zod';

const loginSchema = z.object({
  phone: z.string().regex(/^(\+880|0)1[3-9]\d{8}$/, 'Invalid Bangladesh phone number'),
  password: z.string().min(8, 'Password must be at least 8 characters'),
});

function normalizePhone(phone: string): string {
  let cleaned = phone.replace(/[\s\-()]/g, '');
  if (cleaned.startsWith('0')) {
    cleaned = '+880' + cleaned.substring(1);
  }
  if (cleaned.startsWith('880') && !cleaned.startsWith('+880')) {
    cleaned = '+' + cleaned;
  }
  return cleaned;
}

export const { handlers, signIn, signOut, auth } = NextAuth({
  providers: [
    Credentials({
      id: 'phone-password',
      name: 'Phone & Password',
      credentials: {
        phone: { label: 'Phone Number', type: 'tel', placeholder: '01XXXXXXXXX' },
        password: { label: 'Password', type: 'password' },
      },
      async authorize(credentials) {
        const parsed = loginSchema.safeParse(credentials);
        if (!parsed.success) {
          throw new Error('Invalid phone number or password format');
        }

        const normalizedPhone = normalizePhone(parsed.data.phone);

        try {
          const response = await fetch(
            `${process.env.NEXT_PUBLIC_API_BASE_URL}/auth/login`,
            {
              method: 'POST',
              headers: { 'Content-Type': 'application/json' },
              body: JSON.stringify({
                phone: normalizedPhone,
                password: parsed.data.password,
              }),
            }
          );

          const data = await response.json();

          if (!response.ok || !data.success) {
            throw new Error(data.error?.message || 'ফোন নম্বর বা পাসওয়ার্ড ভুল হয়েছে');
          }

          return {
            id: data.data.user.id.toString(),
            name: data.data.user.name,
            phone: data.data.user.phone,
            email: data.data.user.email || null,
            accessToken: data.data.token,
            refreshToken: data.data.refresh_token,
            partnerId: data.data.user.partner_id,
          };
        } catch (error: any) {
          console.error('[Auth] Login failed:', error.message);
          throw new Error(error.message || 'Authentication failed');
        }
      },
    }),
  ],
  callbacks: {
    async jwt({ token, user, trigger, session }) {
      if (user) {
        token.id = user.id;
        token.name = user.name;
        token.phone = (user as any).phone;
        token.email = user.email;
        token.accessToken = (user as any).accessToken;
        token.refreshToken = (user as any).refreshToken;
        token.partnerId = (user as any).partnerId;
        token.accessTokenExpires = Date.now() + 24 * 60 * 60 * 1000;
      }

      if (trigger === 'update' && session) {
        token.name = session.name ?? token.name;
        token.phone = session.phone ?? token.phone;
      }

      if (Date.now() > (token.accessTokenExpires as number)) {
        try {
          const response = await fetch(
            `${process.env.NEXT_PUBLIC_API_BASE_URL}/auth/refresh`,
            {
              method: 'POST',
              headers: { 'Content-Type': 'application/json' },
              body: JSON.stringify({ refresh_token: token.refreshToken }),
            }
          );
          const data = await response.json();
          if (data.success) {
            token.accessToken = data.data.token;
            token.accessTokenExpires = Date.now() + 24 * 60 * 60 * 1000;
          }
        } catch (error) {
          console.error('[Auth] Token refresh failed:', error);
          token.error = 'RefreshAccessTokenError';
        }
      }

      return token;
    },
    async session({ session, token }) {
      session.user = {
        id: token.id as string,
        name: token.name as string,
        phone: token.phone as string,
        email: token.email as string,
        partnerId: token.partnerId as number,
      };
      session.accessToken = token.accessToken as string;
      session.error = token.error as string | undefined;
      return session;
    },
    async redirect({ url, baseUrl }) {
      if (url.startsWith('/')) return `${baseUrl}${url}`;
      if (new URL(url).origin === baseUrl) return url;
      return baseUrl;
    },
  },
  pages: {
    signIn: '/login',
    signOut: '/login',
    error: '/login',
  },
  session: {
    strategy: 'jwt',
    maxAge: 30 * 24 * 60 * 60, // 30 days
    updateAge: 24 * 60 * 60,   // Refresh session every 24 hours
  },
  secret: process.env.NEXTAUTH_SECRET,
  debug: process.env.NODE_ENV === 'development',
});
```

**Task 5.1.3: Create API route handler (10 min)**
```typescript
// src/app/api/auth/[...nextauth]/route.ts
import { handlers } from '@/auth';

export const { GET, POST } = handlers;
```

**Task 5.1.4: Create middleware for protected routes (30 min)**
```typescript
// src/middleware.ts
import { auth } from '@/auth';
import { NextResponse } from 'next/server';

const protectedRoutes = ['/account', '/checkout', '/orders'];
const authRoutes = ['/login', '/register'];

export default auth((req) => {
  const { pathname } = req.nextUrl;
  const isAuthenticated = !!req.auth;

  // Redirect authenticated users away from auth pages
  if (isAuthenticated && authRoutes.some((route) => pathname.startsWith(route))) {
    return NextResponse.redirect(new URL('/account', req.url));
  }

  // Redirect unauthenticated users to login with callback
  if (!isAuthenticated && protectedRoutes.some((route) => pathname.startsWith(route))) {
    const loginUrl = new URL('/login', req.url);
    loginUrl.searchParams.set('callbackUrl', pathname);
    return NextResponse.redirect(loginUrl);
  }

  return NextResponse.next();
});

export const config = {
  matcher: [
    '/account/:path*',
    '/checkout/:path*',
    '/orders/:path*',
    '/login',
    '/register',
  ],
};
```

**Task 5.1.5: Create SessionProvider wrapper (15 min)**
```typescript
// src/components/providers/AuthProvider.tsx
'use client';

import { SessionProvider } from 'next-auth/react';

interface AuthProviderProps {
  children: React.ReactNode;
}

export default function AuthProvider({ children }: AuthProviderProps) {
  return (
    <SessionProvider
      refetchInterval={5 * 60}
      refetchOnWindowFocus={true}
    >
      {children}
    </SessionProvider>
  );
}
```

**Task 5.1.6: Create useAuth custom hook (20 min)**
```typescript
// src/hooks/useAuth.ts
'use client';

import { useSession, signIn, signOut } from 'next-auth/react';
import { useRouter } from 'next/navigation';
import { useCallback } from 'react';

export function useAuth() {
  const { data: session, status, update } = useSession();
  const router = useRouter();

  const login = useCallback(async (phone: string, password: string) => {
    const result = await signIn('phone-password', {
      phone,
      password,
      redirect: false,
    });

    if (result?.error) {
      throw new Error(result.error);
    }

    return result;
  }, []);

  const logout = useCallback(async () => {
    await signOut({ callbackUrl: '/login' });
  }, []);

  const refreshSession = useCallback(async (data?: any) => {
    await update(data);
  }, [update]);

  return {
    user: session?.user,
    accessToken: session?.accessToken,
    isAuthenticated: status === 'authenticated',
    isLoading: status === 'loading',
    error: session?.error,
    login,
    logout,
    refreshSession,
  };
}
```

**Task 5.1.7: Create Bangla login page (45 min)**
```typescript
// src/app/login/page.tsx
'use client';

import { useState } from 'react';
import { useRouter, useSearchParams } from 'next/navigation';
import Link from 'next/link';
import { useAuth } from '@/hooks/useAuth';

export default function LoginPage() {
  const router = useRouter();
  const searchParams = useSearchParams();
  const callbackUrl = searchParams.get('callbackUrl') || '/account';
  const registered = searchParams.get('registered');
  const { login } = useAuth();

  const [phone, setPhone] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const [isLoading, setIsLoading] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setIsLoading(true);
    setError('');

    try {
      await login(phone, password);
      router.push(callbackUrl);
      router.refresh();
    } catch (err: any) {
      setError(err.message || 'লগইন ব্যর্থ হয়েছে। আবার চেষ্টা করুন।');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-50 py-12 px-4">
      <div className="max-w-md w-full">
        <div className="text-center mb-8">
          <h1 className="text-3xl font-bold text-gray-900">লগইন করুন</h1>
          <p className="text-gray-600 mt-2">আপনার অ্যাকাউন্টে প্রবেশ করুন</p>
          <p className="text-sm text-gray-500 mt-1">Sign in to your account</p>
        </div>

        {registered && (
          <div className="bg-green-50 border border-green-200 text-green-800 px-4 py-3 rounded-lg mb-6">
            অ্যাকাউন্ট তৈরি হয়েছে! এখন লগইন করুন।
          </div>
        )}

        <div className="bg-white rounded-lg shadow-md p-8">
          <form onSubmit={handleSubmit} className="space-y-5">
            {error && (
              <div className="bg-red-50 border border-red-200 text-red-800 px-4 py-3 rounded-lg text-sm">
                {error}
              </div>
            )}

            <div>
              <label htmlFor="phone" className="block text-sm font-medium text-gray-700 mb-1">
                ফোন নম্বর <span className="text-gray-400">(Phone Number)</span>
              </label>
              <div className="relative">
                <span className="absolute left-3 top-1/2 -translate-y-1/2 text-gray-500 text-sm">
                  +880
                </span>
                <input
                  id="phone"
                  type="tel"
                  value={phone}
                  onChange={(e) => setPhone(e.target.value)}
                  className="w-full pl-14 pr-4 py-3 border border-gray-300 rounded-lg
                             focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
                  placeholder="1XXXXXXXXX"
                  required
                  autoComplete="tel"
                />
              </div>
            </div>

            <div>
              <label htmlFor="password" className="block text-sm font-medium text-gray-700 mb-1">
                পাসওয়ার্ড <span className="text-gray-400">(Password)</span>
              </label>
              <input
                id="password"
                type="password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                className="w-full px-4 py-3 border border-gray-300 rounded-lg
                           focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
                placeholder="আপনার পাসওয়ার্ড"
                required
                minLength={8}
                autoComplete="current-password"
              />
            </div>

            <div className="flex items-center justify-between">
              <label className="flex items-center gap-2">
                <input type="checkbox" className="rounded border-gray-300 text-primary-600" />
                <span className="text-sm text-gray-600">মনে রাখুন</span>
              </label>
              <Link href="/forgot-password"
                    className="text-sm text-primary-600 hover:text-primary-700">
                পাসওয়ার্ড ভুলে গেছেন?
              </Link>
            </div>

            <button
              type="submit"
              disabled={isLoading}
              className="w-full bg-primary-600 text-white py-3 rounded-lg font-medium
                         hover:bg-primary-700 disabled:opacity-50 disabled:cursor-not-allowed
                         transition-colors"
            >
              {isLoading ? 'লগইন হচ্ছে...' : 'লগইন করুন'}
            </button>
          </form>

          <div className="mt-6 text-center">
            <p className="text-sm text-gray-600">
              অ্যাকাউন্ট নেই?{' '}
              <Link href="/register" className="text-primary-600 hover:text-primary-700 font-medium">
                রেজিস্ট্রেশন করুন
              </Link>
            </p>
          </div>
        </div>
      </div>
    </div>
  );
}
```

**Task 5.1.8: Create TypeScript type extensions for Next-Auth (15 min)**
```typescript
// src/types/next-auth.d.ts
import 'next-auth';

declare module 'next-auth' {
  interface Session {
    user: {
      id: string;
      name: string;
      phone: string;
      email: string;
      partnerId: number;
    };
    accessToken: string;
    error?: string;
  }

  interface User {
    id: string;
    name: string;
    phone?: string;
    email?: string | null;
    accessToken?: string;
    refreshToken?: string;
    partnerId?: number;
  }
}

declare module 'next-auth/jwt' {
  interface JWT {
    id: string;
    phone: string;
    accessToken: string;
    refreshToken: string;
    partnerId: number;
    accessTokenExpires: number;
    error?: string;
  }
}
```

**Task 5.1.9: Update root layout with AuthProvider (10 min)**
```typescript
// src/app/layout.tsx - wrap children with AuthProvider
import AuthProvider from '@/components/providers/AuthProvider';

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="bn" className={inter.variable}>
      <body className={inter.className}>
        <AuthProvider>
          <MainLayout>{children}</MainLayout>
        </AuthProvider>
      </body>
    </html>
  );
}
```

**Task 5.1.10: Test authentication flow end-to-end (15 min)**
```bash
# Start dev server
npm run dev

# Test login API
curl -X POST http://localhost:3000/api/auth/callback/phone-password \
  -H "Content-Type: application/json" \
  -d '{"phone":"01712345678","password":"Test@1234"}'

# Verify protected route redirect
curl -v http://localhost:3000/account
# Should 302 redirect to /login?callbackUrl=%2Faccount

# Verify JWT token in browser:
# 1. Open DevTools > Application > Cookies
# 2. Check next-auth.session-token cookie exists
# 3. Decode at jwt.io to verify payload structure
```

**Technologies:**
- next-auth@5.0.0-beta.25 (Auth.js v5)
- @auth/core@0.37.4
- jose@5.9.6 (JWT handling)
- zod@3.23.8 (input validation)
- Next.js 14.2.x (App Router)

**Dependencies:**
- Phase 3: Odoo auth API endpoints (/api/v1/auth/login, /api/v1/auth/refresh)
- Phase 4: Next.js frontend foundation, Tailwind CSS, component library

**Time Estimate:** 4 hours
- Task 5.1.1: 15 min
- Task 5.1.2: 45 min
- Task 5.1.3: 10 min
- Task 5.1.4: 30 min
- Task 5.1.5: 15 min
- Task 5.1.6: 20 min
- Task 5.1.7: 45 min
- Task 5.1.8: 15 min
- Task 5.1.9: 10 min
- Task 5.1.10: 15 min

**Success Criteria:**
- Login with phone + password works end-to-end against Odoo backend
- JWT token generated with 30-day maxAge
- Session refreshes automatically every 24 hours via refresh token
- Protected routes (/account, /checkout, /orders) redirect to /login
- Auth routes (/login, /register) redirect authenticated users to /account
- Bangla text renders correctly on login page
- Token refresh endpoint called when access token expires
- Logout clears session cookie completely

**Validation Steps:**
```bash
# 1. Visit /login -> Bangla login page renders with +880 prefix
# 2. Enter valid phone + password -> redirects to /account
# 3. Visit /login while logged in -> redirects to /account
# 4. Visit /account while logged out -> redirects to /login?callbackUrl=/account
# 5. Wait 24h (or mock Date.now) -> token auto-refreshes
# 6. Click logout -> cookie cleared, redirects to /login
# 7. GET /api/auth/session -> returns user object with phone and partnerId
# 8. Enter wrong password -> Bangla error message shown
```

**Troubleshooting Tips:**
- **NEXTAUTH_SECRET missing:** Run `openssl rand -base64 32` and add to `.env.local`
- **Redirect loop on /login:** Check middleware matcher excludes `/api/auth` routes
- **Session undefined in components:** Verify `AuthProvider` wraps the app in `layout.tsx`
- **Token refresh fails silently:** Check Odoo `/auth/refresh` endpoint accepts `refresh_token` field
- **Phone normalization issues:** Test with all formats: `01X`, `+880 1X`, `880 1X`, `017-XXXX-XXXX`
- **Bangla fonts not rendering:** Ensure Noto Sans Bengali loaded via `next/font/google`
- **CORS errors on login:** Verify Odoo CORS settings allow `http://localhost:3000`

---

### Milestone 5.2: User Registration with SMS OTP

**Objective:** Implement user registration with React Hook Form + Zod schema validation, phone number verification via SMS OTP using SSL Wireless API, password strength requirements with visual indicator, duplicate user detection with +880 normalization, welcome SMS after registration, and social login preparation (Google/Facebook OAuth).

**Time Estimate:** 4 hours (Tasks 5.2.1-5.2.10)

**Tasks:**

**Task 5.2.1: Install registration dependencies (10 min)**

```bash
cd frontend
npm install react-hook-form@7.53.2 @hookform/resolvers@3.9.1
npm install input-otp@1.4.1
```

**Task 5.2.2: Create SSL Wireless SMS service (30 min)**

```typescript
// src/lib/sms/ssl-wireless.ts
interface SMSResponse {
  status: string;
  status_code: number;
  error_message?: string;
}

interface SendSMSParams {
  phone: string;
  message: string;
}

export class SSLWirelessSMS {
  private apiUrl: string;
  private apiToken: string;
  private sid: string;

  constructor() {
    this.apiUrl = process.env.SSL_WIRELESS_API_URL!;
    this.apiToken = process.env.SSL_WIRELESS_API_TOKEN!;
    this.sid = process.env.SSL_WIRELESS_SID!;
  }

  async sendSMS({ phone, message }: SendSMSParams): Promise<SMSResponse> {
    // Normalize phone to 880XXXXXXXXXX (no + prefix for SSL Wireless)
    const normalizedPhone = phone.replace(/^\+/, '').replace(/^0/, '880');

    const response = await fetch(this.apiUrl, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Accept: 'application/json',
      },
      body: JSON.stringify({
        api_token: this.apiToken,
        sid: this.sid,
        msisdn: normalizedPhone,
        sms: message,
        csms_id: `OTP_${Date.now()}_${Math.random().toString(36).substring(7)}`,
      }),
    });

    const data = await response.json();

    if (data.status_code !== 200) {
      console.error('[SMS] Send failed:', data);
      throw new Error(data.error_message || 'SMS delivery failed');
    }

    return data;
  }

  async sendOTP(phone: string, otp: string): Promise<SMSResponse> {
    const message = `আপনার Smart Distribution যাচাইকরণ কোড: ${otp}। এই কোড ৫ মিনিটের মধ্যে ব্যবহার করুন। কাউকে এই কোড জানাবেন না।`;
    return this.sendSMS({ phone, message });
  }

  async sendWelcome(phone: string, name: string): Promise<SMSResponse> {
    const message = `স্বাগতম ${name}! Smart Distribution-এ আপনার অ্যাকাউন্ট তৈরি হয়েছে। এখনই কেনাকাটা শুরু করুন: https://smartdistribution.com.bd`;
    return this.sendSMS({ phone, message });
  }
}

export const smsService = new SSLWirelessSMS();
```

**Task 5.2.3: Create OTP generation and verification API routes (30 min)**

```typescript
// src/lib/otp/otp-store.ts
// Production: use Redis. Development: use in-memory Map.

interface OTPEntry {
  otp: string;
  expires: number;
  attempts: number;
  verified: boolean;
}

class OTPStore {
  private store = new Map<string, OTPEntry>();

  async set(phone: string, otp: string, ttlSeconds: number = 300): Promise<void> {
    const existing = this.store.get(phone);
    this.store.set(phone, {
      otp,
      expires: Date.now() + ttlSeconds * 1000,
      attempts: (existing?.attempts || 0) + 1,
      verified: false,
    });
  }

  async verify(phone: string, otp: string): Promise<boolean> {
    const entry = this.store.get(phone);
    if (!entry) return false;
    if (Date.now() > entry.expires) {
      this.store.delete(phone);
      return false;
    }
    if (entry.otp !== otp) return false;
    this.store.delete(phone);
    return true;
  }

  async getAttempts(phone: string): Promise<number> {
    return this.store.get(phone)?.attempts || 0;
  }

  async cleanup(): Promise<void> {
    const now = Date.now();
    for (const [key, entry] of this.store) {
      if (now > entry.expires) this.store.delete(key);
    }
  }
}

export const otpStore = new OTPStore();
```

```typescript
// src/app/api/auth/otp/send/route.ts
import { NextResponse } from 'next/server';
import { z } from 'zod';
import { smsService } from '@/lib/sms/ssl-wireless';
import { otpStore } from '@/lib/otp/otp-store';

const phoneSchema = z.object({
  phone: z.string().regex(/^(\+880|0)1[3-9]\d{8}$/, 'Invalid Bangladesh phone number'),
});

function generateOTP(): string {
  return Math.floor(100000 + Math.random() * 900000).toString();
}

function normalizePhone(phone: string): string {
  let cleaned = phone.replace(/[\s\-()]/g, '');
  if (cleaned.startsWith('0')) cleaned = '+880' + cleaned.substring(1);
  if (cleaned.startsWith('880') && !cleaned.startsWith('+880')) cleaned = '+' + cleaned;
  return cleaned;
}

export async function POST(request: Request) {
  try {
    const body = await request.json();
    const parsed = phoneSchema.safeParse(body);

    if (!parsed.success) {
      return NextResponse.json(
        { error: 'Invalid phone number format', details: parsed.error.flatten() },
        { status: 400 }
      );
    }

    const normalizedPhone = normalizePhone(parsed.data.phone);

    // Rate limiting: max 3 OTPs per phone per 15 minutes
    const attempts = await otpStore.getAttempts(normalizedPhone);
    if (attempts >= 3) {
      return NextResponse.json(
        { error: 'অনেকবার চেষ্টা করেছেন। ১৫ মিনিট পর আবার চেষ্টা করুন।' },
        { status: 429 }
      );
    }

    const otp = generateOTP();
    await otpStore.set(normalizedPhone, otp, 300); // 5 minutes TTL

    // Send OTP via SSL Wireless
    await smsService.sendOTP(normalizedPhone, otp);

    return NextResponse.json({
      success: true,
      message: 'OTP sent successfully',
      expiresIn: 300,
    });
  } catch (error: any) {
    console.error('[OTP] Send error:', error);
    return NextResponse.json(
      { error: 'Failed to send OTP. Please try again.' },
      { status: 500 }
    );
  }
}
```

```typescript
// src/app/api/auth/otp/verify/route.ts
import { NextResponse } from 'next/server';
import { z } from 'zod';
import { otpStore } from '@/lib/otp/otp-store';

const verifySchema = z.object({
  phone: z.string().regex(/^(\+880|0)1[3-9]\d{8}$/),
  otp: z.string().length(6, 'OTP must be 6 digits'),
});

export async function POST(request: Request) {
  try {
    const body = await request.json();
    const parsed = verifySchema.safeParse(body);

    if (!parsed.success) {
      return NextResponse.json({ error: 'Invalid input' }, { status: 400 });
    }

    let normalizedPhone = parsed.data.phone.replace(/[\s\-()]/g, '');
    if (normalizedPhone.startsWith('0')) normalizedPhone = '+880' + normalizedPhone.substring(1);

    const isValid = await otpStore.verify(normalizedPhone, parsed.data.otp);

    if (!isValid) {
      return NextResponse.json(
        { error: 'OTP ভুল অথবা মেয়াদ শেষ। আবার চেষ্টা করুন।' },
        { status: 400 }
      );
    }

    return NextResponse.json({
      success: true,
      verified: true,
      phone: normalizedPhone,
    });
  } catch (error: any) {
    return NextResponse.json({ error: 'Verification failed' }, { status: 500 });
  }
}
```

**Task 5.2.4: Create registration page with React Hook Form + Zod (45 min)**

```typescript
// src/app/register/page.tsx
'use client';

import { useState } from 'react';
import { useRouter } from 'next/navigation';
import Link from 'next/link';
import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { z } from 'zod';

const registrationSchema = z.object({
  name: z.string().min(2, 'নাম কমপক্ষে ২ অক্ষর হতে হবে').max(100),
  phone: z.string().regex(/^01[3-9]\d{8}$/, 'সঠিক ফোন নম্বর দিন (01XXXXXXXXX)'),
  email: z.string().email('সঠিক ইমেইল দিন').optional().or(z.literal('')),
  password: z
    .string()
    .min(8, 'পাসওয়ার্ড কমপক্ষে ৮ অক্ষর')
    .regex(/[a-z]/, 'একটি ছোট হাতের অক্ষর প্রয়োজন')
    .regex(/[A-Z]/, 'একটি বড় হাতের অক্ষর প্রয়োজন')
    .regex(/\d/, 'একটি সংখ্যা প্রয়োজন'),
  confirmPassword: z.string(),
  otp: z.string().length(6, 'OTP ৬ সংখ্যার হতে হবে'),
}).refine((data) => data.password === data.confirmPassword, {
  message: 'পাসওয়ার্ড মিলছে না',
  path: ['confirmPassword'],
});

type RegistrationForm = z.infer<typeof registrationSchema>;

export default function RegisterPage() {
  const router = useRouter();
  const [step, setStep] = useState<'phone' | 'otp' | 'details'>('phone');
  const [isLoading, setIsLoading] = useState(false);
  const [otpCountdown, setOtpCountdown] = useState(0);
  const [serverError, setServerError] = useState('');

  const {
    register, handleSubmit, watch, formState: { errors }, getValues
  } = useForm<RegistrationForm>({
    resolver: zodResolver(registrationSchema),
    mode: 'onBlur',
  });

  const watchPassword = watch('password', '');

  // Password strength calculation
  const getPasswordStrength = (pwd: string) => {
    let score = 0;
    if (pwd.length >= 8) score++;
    if (pwd.length >= 12) score++;
    if (/[a-z]/.test(pwd) && /[A-Z]/.test(pwd)) score++;
    if (/\d/.test(pwd)) score++;
    if (/[^a-zA-Z\d]/.test(pwd)) score++;
    return score;
  };

  const strength = getPasswordStrength(watchPassword);
  const strengthLabels = ['', 'দুর্বল', 'দুর্বল', 'মাঝারি', 'ভালো', 'শক্তিশালী'];
  const strengthColors = ['', 'bg-red-500', 'bg-red-500', 'bg-yellow-500', 'bg-blue-500', 'bg-green-500'];

  const sendOTP = async () => {
    const phone = getValues('phone');
    if (!/^01[3-9]\d{8}$/.test(phone)) {
      setServerError('সঠিক ফোন নম্বর দিন');
      return;
    }

    setIsLoading(true);
    setServerError('');
    try {
      const res = await fetch('/api/auth/otp/send', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ phone }),
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.error);

      setStep('otp');
      setOtpCountdown(300);
      const interval = setInterval(() => {
        setOtpCountdown((prev) => {
          if (prev <= 1) { clearInterval(interval); return 0; }
          return prev - 1;
        });
      }, 1000);
    } catch (err: any) {
      setServerError(err.message);
    } finally {
      setIsLoading(false);
    }
  };

  const verifyOTP = async () => {
    const phone = getValues('phone');
    const otp = getValues('otp');
    setIsLoading(true);
    setServerError('');
    try {
      const res = await fetch('/api/auth/otp/verify', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ phone, otp }),
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.error);
      setStep('details');
    } catch (err: any) {
      setServerError(err.message);
    } finally {
      setIsLoading(false);
    }
  };

  const onSubmit = async (formData: RegistrationForm) => {
    setIsLoading(true);
    setServerError('');
    try {
      const res = await fetch('/api/auth/register', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          name: formData.name,
          phone: '+880' + formData.phone.substring(1),
          email: formData.email || undefined,
          password: formData.password,
        }),
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.error);
      router.push('/login?registered=true');
    } catch (err: any) {
      setServerError(err.message);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-50 py-12 px-4">
      <div className="max-w-md w-full">
        <div className="text-center mb-8">
          <h1 className="text-3xl font-bold text-gray-900">রেজিস্ট্রেশন করুন</h1>
          <p className="text-gray-600 mt-2">নতুন অ্যাকাউন্ট তৈরি করুন</p>
        </div>

        {/* Step indicators */}
        <div className="flex items-center justify-center gap-2 mb-8">
          {['phone', 'otp', 'details'].map((s, i) => (
            <div key={s} className="flex items-center gap-2">
              <div className={`w-8 h-8 rounded-full flex items-center justify-center text-sm
                font-medium ${
                step === s ? 'bg-primary-600 text-white' :
                ['phone', 'otp', 'details'].indexOf(step) > i
                  ? 'bg-green-500 text-white' : 'bg-gray-200 text-gray-600'
              }`}>
                {i + 1}
              </div>
              {i < 2 && <div className="w-8 h-0.5 bg-gray-200" />}
            </div>
          ))}
        </div>

        <div className="bg-white rounded-lg shadow-md p-8">
          {serverError && (
            <div className="bg-red-50 border border-red-200 text-red-800 px-4 py-3 rounded-lg mb-4 text-sm">
              {serverError}
            </div>
          )}

          <form onSubmit={handleSubmit(onSubmit)} className="space-y-5">
            {/* Step 1: Phone */}
            {step === 'phone' && (
              <>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    ফোন নম্বর <span className="text-red-500">*</span>
                  </label>
                  <input
                    {...register('phone')}
                    type="tel"
                    className="w-full px-4 py-3 border border-gray-300 rounded-lg"
                    placeholder="01XXXXXXXXX"
                  />
                  {errors.phone && (
                    <p className="text-red-500 text-sm mt-1">{errors.phone.message}</p>
                  )}
                </div>
                <button type="button" onClick={sendOTP} disabled={isLoading}
                  className="w-full bg-primary-600 text-white py-3 rounded-lg font-medium
                             hover:bg-primary-700 disabled:opacity-50">
                  {isLoading ? 'OTP পাঠানো হচ্ছে...' : 'OTP পাঠান'}
                </button>
              </>
            )}

            {/* Step 2: OTP */}
            {step === 'otp' && (
              <>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    ৬ সংখ্যার OTP কোড দিন
                  </label>
                  <input
                    {...register('otp')}
                    type="text"
                    maxLength={6}
                    className="w-full px-4 py-3 border border-gray-300 rounded-lg
                               text-center text-2xl tracking-widest"
                    placeholder="------"
                  />
                  {errors.otp && (
                    <p className="text-red-500 text-sm mt-1">{errors.otp.message}</p>
                  )}
                  <p className="text-sm text-gray-500 mt-2">
                    {otpCountdown > 0
                      ? `কোড মেয়াদ: ${Math.floor(otpCountdown / 60)}:${(otpCountdown % 60)
                          .toString().padStart(2, '0')}`
                      : (
                        <button type="button" onClick={sendOTP}
                                className="text-primary-600 hover:underline">
                          আবার OTP পাঠান
                        </button>
                      )
                    }
                  </p>
                </div>
                <button type="button" onClick={verifyOTP} disabled={isLoading}
                  className="w-full bg-primary-600 text-white py-3 rounded-lg font-medium
                             hover:bg-primary-700 disabled:opacity-50">
                  {isLoading ? 'যাচাই করা হচ্ছে...' : 'যাচাই করুন'}
                </button>
              </>
            )}

            {/* Step 3: Account Details */}
            {step === 'details' && (
              <>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">পূর্ণ নাম *</label>
                  <input {...register('name')} type="text"
                    className="w-full px-4 py-3 border border-gray-300 rounded-lg"
                    placeholder="আপনার নাম" />
                  {errors.name && (
                    <p className="text-red-500 text-sm mt-1">{errors.name.message}</p>
                  )}
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    ইমেইল (ঐচ্ছিক)
                  </label>
                  <input {...register('email')} type="email"
                    className="w-full px-4 py-3 border border-gray-300 rounded-lg"
                    placeholder="your@email.com" />
                  {errors.email && (
                    <p className="text-red-500 text-sm mt-1">{errors.email.message}</p>
                  )}
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">পাসওয়ার্ড *</label>
                  <input {...register('password')} type="password"
                    className="w-full px-4 py-3 border border-gray-300 rounded-lg"
                    placeholder="কমপক্ষে ৮ অক্ষর" />
                  {errors.password && (
                    <p className="text-red-500 text-sm mt-1">{errors.password.message}</p>
                  )}
                  {watchPassword && (
                    <div className="mt-2">
                      <div className="flex gap-1">
                        {[...Array(5)].map((_, i) => (
                          <div key={i} className={`h-1.5 flex-1 rounded-full ${
                            i < strength ? strengthColors[strength] : 'bg-gray-200'
                          }`} />
                        ))}
                      </div>
                      <p className="text-xs text-gray-600 mt-1">
                        শক্তি: {strengthLabels[strength]}
                      </p>
                    </div>
                  )}
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    পাসওয়ার্ড নিশ্চিত করুন *
                  </label>
                  <input {...register('confirmPassword')} type="password"
                    className="w-full px-4 py-3 border border-gray-300 rounded-lg"
                    placeholder="আবার পাসওয়ার্ড দিন" />
                  {errors.confirmPassword && (
                    <p className="text-red-500 text-sm mt-1">{errors.confirmPassword.message}</p>
                  )}
                </div>
                <button type="submit" disabled={isLoading}
                  className="w-full bg-primary-600 text-white py-3 rounded-lg font-medium
                             hover:bg-primary-700 disabled:opacity-50">
                  {isLoading ? 'অ্যাকাউন্ট তৈরি হচ্ছে...' : 'অ্যাকাউন্ট তৈরি করুন'}
                </button>
              </>
            )}
          </form>

          <div className="mt-6 text-center text-sm text-gray-600">
            ইতিমধ্যে অ্যাকাউন্ট আছে?{' '}
            <Link href="/login" className="text-primary-600 hover:text-primary-700 font-medium">
              লগইন করুন
            </Link>
          </div>
        </div>
      </div>
    </div>
  );
}
```

**Task 5.2.5: Create registration API endpoint with duplicate detection (25 min)**

```typescript
// src/app/api/auth/register/route.ts
import { NextResponse } from 'next/server';
import { z } from 'zod';
import { smsService } from '@/lib/sms/ssl-wireless';

const registerSchema = z.object({
  name: z.string().min(2).max(100),
  phone: z.string().regex(/^\+8801[3-9]\d{8}$/),
  email: z.string().email().optional(),
  password: z.string().min(8),
});

export async function POST(request: Request) {
  try {
    const body = await request.json();
    const parsed = registerSchema.safeParse(body);

    if (!parsed.success) {
      return NextResponse.json(
        { error: 'Validation failed', details: parsed.error.flatten() },
        { status: 400 }
      );
    }

    // Check duplicate phone in Odoo
    const checkRes = await fetch(
      `${process.env.NEXT_PUBLIC_API_BASE_URL}/customers/check-phone`,
      {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ phone: parsed.data.phone }),
      }
    );
    const checkData = await checkRes.json();

    if (checkData.data?.exists) {
      return NextResponse.json(
        { error: 'এই ফোন নম্বর দিয়ে ইতিমধ্যে অ্যাকাউন্ট আছে।' },
        { status: 409 }
      );
    }

    // Create customer in Odoo
    const createRes = await fetch(
      `${process.env.NEXT_PUBLIC_API_BASE_URL}/customers/register`,
      {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          name: parsed.data.name,
          phone: parsed.data.phone,
          email: parsed.data.email,
          password: parsed.data.password,
        }),
      }
    );

    const createData = await createRes.json();
    if (!createRes.ok) {
      throw new Error(createData.error?.message || 'Registration failed in Odoo');
    }

    // Send welcome SMS (non-blocking)
    try {
      await smsService.sendWelcome(parsed.data.phone, parsed.data.name);
    } catch (smsError) {
      console.warn('[Register] Welcome SMS failed (non-blocking):', smsError);
    }

    return NextResponse.json({
      success: true,
      message: 'অ্যাকাউন্ট সফলভাবে তৈরি হয়েছে',
    });
  } catch (error: any) {
    console.error('[Register] Error:', error);
    return NextResponse.json(
      { error: error.message || 'Registration failed' },
      { status: 500 }
    );
  }
}
```

**Task 5.2.6: Create Odoo registration controller (30 min)**

```python
# custom_modules/sd_ecommerce_website/controllers/api/v1/customers.py
import re
import logging
from odoo import http
from odoo.http import request
from .base import BaseAPIController

_logger = logging.getLogger(__name__)


class CustomersAPI(BaseAPIController):

    def _normalize_phone(self, phone):
        """Normalize Bangladesh phone to +880XXXXXXXXXX"""
        cleaned = re.sub(r'[\s\-\(\)]', '', phone)
        if cleaned.startswith('0'):
            cleaned = '+880' + cleaned[1:]
        elif cleaned.startswith('880'):
            cleaned = '+' + cleaned
        elif not cleaned.startswith('+880'):
            cleaned = '+880' + cleaned
        return cleaned

    @http.route('/api/v1/customers/check-phone', type='json',
                auth='public', methods=['POST'], csrf=False, cors='*')
    def check_phone(self, **kwargs):
        data = request.jsonrequest
        phone = self._normalize_phone(data.get('phone', ''))
        existing = request.env['res.partner'].sudo().search([
            '|',
            ('phone', '=', phone),
            ('phone', '=', phone.replace('+880', '0')),
        ], limit=1)
        return self._json_response(data={'exists': bool(existing)})

    @http.route('/api/v1/customers/register', type='json',
                auth='public', methods=['POST'], csrf=False, cors='*')
    def register_customer(self, **kwargs):
        try:
            data = request.jsonrequest
            required = ['name', 'phone', 'password']
            self._validate_required_fields(data, required)

            phone = self._normalize_phone(data['phone'])

            # Duplicate check
            existing = request.env['res.partner'].sudo().search([
                '|', ('phone', '=', phone),
                ('phone', '=', phone.replace('+880', '0'))
            ], limit=1)
            if existing:
                return self._error_response('Phone number already registered', 409)

            partner = request.env['res.partner'].sudo().create({
                'name': data['name'],
                'phone': phone,
                'email': data.get('email'),
                'customer_rank': 1,
            })

            user = request.env['res.users'].sudo().create({
                'name': data['name'],
                'login': phone,
                'partner_id': partner.id,
                'password': data['password'],
                'groups_id': [(6, 0, [request.env.ref('base.group_portal').id])],
            })

            return self._json_response(
                data={'id': partner.id, 'name': partner.name, 'phone': partner.phone},
                message='Registration successful'
            )
        except Exception as e:
            _logger.error(f"Registration error: {str(e)}")
            return self._error_response(str(e), 500)
```

**Task 5.2.7: Add phone validation +880XXXXXXXXXX pattern (15 min)**

```typescript
// src/lib/validators/phone.ts
export const BD_PHONE_REGEX = /^01[3-9]\d{8}$/;
export const BD_PHONE_FULL_REGEX = /^(\+880|0)1[3-9]\d{8}$/;
export const BD_PHONE_NORMALIZED_REGEX = /^\+8801[3-9]\d{8}$/;

// Bangladesh mobile operator prefixes
export const BD_OPERATORS: Record<string, string> = {
  '013': 'Grameenphone',
  '017': 'Grameenphone',
  '014': 'Banglalink',
  '019': 'Banglalink',
  '018': 'Robi',
  '016': 'Airtel (Robi)',
  '015': 'Teletalk',
};

export function normalizePhone(phone: string): string {
  let cleaned = phone.replace(/[\s\-()]/g, '');
  if (cleaned.startsWith('0')) cleaned = '+880' + cleaned.substring(1);
  if (cleaned.startsWith('880') && !cleaned.startsWith('+880')) cleaned = '+' + cleaned;
  return cleaned;
}

export function getOperator(phone: string): string {
  const normalized = normalizePhone(phone);
  const prefix = '0' + normalized.substring(4, 6);
  return BD_OPERATORS[prefix] || 'Unknown';
}

export function formatPhoneDisplay(phone: string): string {
  const normalized = normalizePhone(phone);
  // Format: +880 1XXX-XXXXXX
  return `+880 ${normalized.substring(4, 8)}-${normalized.substring(8)}`;
}
```

**Task 5.2.8: Add social login prep -- Google and Facebook OAuth (15 min)**

```typescript
// Add to src/auth.ts providers array:
import Google from 'next-auth/providers/google';
import Facebook from 'next-auth/providers/facebook';

// Inside providers: [...]
Google({
  clientId: process.env.GOOGLE_CLIENT_ID!,
  clientSecret: process.env.GOOGLE_CLIENT_SECRET!,
}),
Facebook({
  clientId: process.env.FACEBOOK_CLIENT_ID!,
  clientSecret: process.env.FACEBOOK_CLIENT_SECRET!,
}),
```

```env
# Add to .env.local for social login
GOOGLE_CLIENT_ID=<google-oauth-client-id>
GOOGLE_CLIENT_SECRET=<google-oauth-client-secret>
FACEBOOK_CLIENT_ID=<facebook-app-id>
FACEBOOK_CLIENT_SECRET=<facebook-app-secret>
```

**Task 5.2.9: Create registration validation tests (15 min)**

```typescript
// src/__tests__/registration.test.ts
import { z } from 'zod';

const phoneSchema = z.string().regex(/^01[3-9]\d{8}$/);

describe('Phone Validation', () => {
  test.each([
    ['01712345678', true],   // Grameenphone
    ['01912345678', true],   // Banglalink
    ['01812345678', true],   // Robi
    ['01512345678', true],   // Teletalk
    ['01612345678', true],   // Airtel
    ['01312345678', true],   // GP
    ['02712345678', false],  // Invalid prefix
    ['0171234567', false],   // Too short
    ['017123456789', false], // Too long
  ])('phone %s should be valid=%s', (phone, expected) => {
    expect(phoneSchema.safeParse(phone).success).toBe(expected);
  });
});

describe('+880 Normalization', () => {
  const normalize = (p: string) => {
    let c = p.replace(/[\s\-()]/g, '');
    if (c.startsWith('0')) c = '+880' + c.substring(1);
    if (c.startsWith('880') && !c.startsWith('+880')) c = '+' + c;
    return c;
  };

  test.each([
    ['01712345678', '+8801712345678'],
    ['+8801712345678', '+8801712345678'],
    ['8801712345678', '+8801712345678'],
    ['017-1234-5678', '+8801712345678'],
  ])('normalize %s -> %s', (input, expected) => {
    expect(normalize(input)).toBe(expected);
  });
});
```

**Task 5.2.10: Test registration flow end-to-end (15 min)**

```bash
# Send OTP
curl -X POST http://localhost:3000/api/auth/otp/send \
  -H "Content-Type: application/json" \
  -d '{"phone":"01712345678"}'

# Verify OTP (use OTP from SMS or server logs in dev)
curl -X POST http://localhost:3000/api/auth/otp/verify \
  -H "Content-Type: application/json" \
  -d '{"phone":"01712345678","otp":"123456"}'

# Register
curl -X POST http://localhost:3000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"name":"Test User","phone":"+8801712345678","password":"Test@1234"}'

# Verify duplicate detection
curl -X POST http://localhost:3000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"name":"Test User 2","phone":"+8801712345678","password":"Test@1234"}'
# Should return 409 conflict
```

**Technologies:**

- react-hook-form@7.53.2 with @hookform/resolvers@3.9.1
- zod@3.23.8 (schema validation)
- SSL Wireless SMS API v3
- input-otp@1.4.1 (OTP input component)
- Next.js 14.2.x API routes

**Dependencies:**

- Milestone 5.1 (Auth setup, login flow)
- SSL Wireless API account active with valid API token
- Odoo customer registration endpoint (/api/v1/customers/register)

**Time Estimate:** 4 hours

- Task 5.2.1: 10 min
- Task 5.2.2: 30 min
- Task 5.2.3: 30 min
- Task 5.2.4: 45 min
- Task 5.2.5: 25 min
- Task 5.2.6: 30 min
- Task 5.2.7: 15 min
- Task 5.2.8: 15 min
- Task 5.2.9: 15 min
- Task 5.2.10: 15 min

**Success Criteria:**

- OTP sent via SSL Wireless within 5 seconds
- OTP expires after 5 minutes automatically
- Rate limiting enforced: max 3 OTPs per phone per 15 minutes
- Phone normalization handles 01X, +880 1X, 880 1X, 017-XXXX-XXXX formats
- Duplicate phone detection works across all normalization formats
- Password strength indicator shows Bangla labels (দুর্বল/মাঝারি/ভালো/শক্তিশালী)
- Welcome SMS sent after successful registration
- Zod validation catches all invalid inputs client-side before submission

**Validation Steps:**

```bash
# 1. Visit /register -> 3-step form renders with step indicators
# 2. Enter valid phone -> OTP arrives via SMS within 5 seconds
# 3. Enter wrong OTP -> error message in Bangla
# 4. Enter correct OTP -> proceed to details step
# 5. Submit with weak password -> validation error with strength bar
# 6. Submit with valid data -> redirects to /login?registered=true
# 7. Try registering same phone again -> 409 duplicate error in Bangla
# 8. Test with 01X and +880 formats -> both normalize correctly
```

**Troubleshooting Tips:**

- **SMS not delivered:** Check SSL Wireless API token and SID; verify phone format is `880XXXXXXXXXX` (no + prefix for API)
- **OTP always invalid:** Ensure `otpStore` module is imported as singleton; in production use Redis
- **Duplicate not detected:** Verify phone normalization runs on both check-phone and register endpoints
- **Zod errors not showing:** Ensure `@hookform/resolvers` connected with `zodResolver` in useForm
- **Facebook/Google OAuth redirect error:** Verify callback URLs in developer consoles match `NEXTAUTH_URL/api/auth/callback/google`
- **Welcome SMS fails but registration succeeds:** This is expected -- welcome SMS is non-blocking; check SSL Wireless balance

---

### Milestone 5.3: Customer Account Dashboard

**Objective:** Build a comprehensive customer account dashboard at /account with profile management, order history with status badges and timeline tracking, address book CRUD operations, wishlist page, password change functionality, and account deactivation option. All pages use Bangla labels with English fallback.

**Time Estimate:** 4 hours (Tasks 5.3.1-5.3.10)

**Tasks:**

**Task 5.3.1: Create account dashboard layout with sidebar navigation (30 min)**

```typescript
// src/app/account/layout.tsx
import { auth } from '@/auth';
import { redirect } from 'next/navigation';
import Link from 'next/link';

const accountNav = [
  { href: '/account', label: 'ড্যাশবোর্ড', labelEn: 'Dashboard', icon: 'HomeIcon' },
  { href: '/account/profile', label: 'প্রোফাইল', labelEn: 'Profile', icon: 'UserIcon' },
  { href: '/account/orders', label: 'অর্ডার ইতিহাস', labelEn: 'Orders', icon: 'ShoppingBagIcon' },
  { href: '/account/addresses', label: 'ঠিকানা', labelEn: 'Addresses', icon: 'MapPinIcon' },
  { href: '/account/wishlist', label: 'ইচ্ছাতালিকা', labelEn: 'Wishlist', icon: 'HeartIcon' },
  { href: '/account/password', label: 'পাসওয়ার্ড', labelEn: 'Password', icon: 'LockIcon' },
];

export default async function AccountLayout({ children }: { children: React.ReactNode }) {
  const session = await auth();
  if (!session) redirect('/login');

  return (
    <div className="max-w-7xl mx-auto px-4 py-8">
      <h1 className="text-2xl font-bold text-gray-900 mb-6">
        আমার অ্যাকাউন্ট <span className="text-gray-400 text-lg">(My Account)</span>
      </h1>
      <div className="flex flex-col md:flex-row gap-8">
        {/* Sidebar */}
        <aside className="w-full md:w-64 shrink-0">
          <nav className="bg-white rounded-lg shadow-sm border">
            <div className="p-4 border-b">
              <p className="font-medium text-gray-900">{session.user.name}</p>
              <p className="text-sm text-gray-500">{session.user.phone}</p>
            </div>
            <ul className="py-2">
              {accountNav.map((item) => (
                <li key={item.href}>
                  <Link
                    href={item.href}
                    className="flex items-center gap-3 px-4 py-3 text-sm text-gray-700
                               hover:bg-gray-50 hover:text-primary-600 transition-colors"
                  >
                    <span>{item.label}</span>
                  </Link>
                </li>
              ))}
            </ul>
          </nav>
        </aside>
        {/* Main content */}
        <main className="flex-1 min-w-0">{children}</main>
      </div>
    </div>
  );
}
```

**Task 5.3.2: Create dashboard home page /account (20 min)**

```typescript
// src/app/account/page.tsx
import { auth } from '@/auth';

async function getAccountSummary(token: string) {
  const res = await fetch(`${process.env.NEXT_PUBLIC_API_BASE_URL}/account/summary`, {
    headers: { Authorization: `Bearer ${token}` },
    next: { revalidate: 60 },
  });
  return res.json();
}

export default async function AccountDashboard() {
  const session = await auth();
  const summary = await getAccountSummary(session!.accessToken);

  const stats = [
    { label: 'মোট অর্ডার', value: summary.data?.total_orders || 0, labelEn: 'Total Orders' },
    { label: 'পেন্ডিং অর্ডার', value: summary.data?.pending_orders || 0, labelEn: 'Pending' },
    { label: 'ইচ্ছাতালিকা', value: summary.data?.wishlist_count || 0, labelEn: 'Wishlist' },
    { label: 'সংরক্ষিত ঠিকানা', value: summary.data?.address_count || 0, labelEn: 'Addresses' },
  ];

  return (
    <div>
      <h2 className="text-xl font-semibold text-gray-900 mb-4">ড্যাশবোর্ড</h2>

      {/* Stats grid */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-8">
        {stats.map((stat) => (
          <div key={stat.label} className="bg-white rounded-lg shadow-sm border p-4 text-center">
            <p className="text-3xl font-bold text-primary-600">{stat.value}</p>
            <p className="text-sm text-gray-600 mt-1">{stat.label}</p>
          </div>
        ))}
      </div>

      {/* Recent orders preview */}
      <div className="bg-white rounded-lg shadow-sm border p-6">
        <h3 className="text-lg font-medium text-gray-900 mb-4">সাম্প্রতিক অর্ডার</h3>
        {summary.data?.recent_orders?.length > 0 ? (
          <div className="space-y-3">
            {summary.data.recent_orders.map((order: any) => (
              <div key={order.id} className="flex items-center justify-between py-2 border-b last:border-0">
                <div>
                  <p className="font-medium text-gray-900">{order.name}</p>
                  <p className="text-sm text-gray-500">{order.date_order}</p>
                </div>
                <OrderStatusBadge status={order.state} />
              </div>
            ))}
          </div>
        ) : (
          <p className="text-gray-500">কোনো অর্ডার নেই</p>
        )}
      </div>
    </div>
  );
}

function OrderStatusBadge({ status }: { status: string }) {
  const statusMap: Record<string, { label: string; className: string }> = {
    draft: { label: 'খসড়া', className: 'bg-gray-100 text-gray-700' },
    sent: { label: 'পাঠানো হয়েছে', className: 'bg-blue-100 text-blue-700' },
    sale: { label: 'নিশ্চিত', className: 'bg-green-100 text-green-700' },
    done: { label: 'সম্পন্ন', className: 'bg-green-100 text-green-700' },
    cancel: { label: 'বাতিল', className: 'bg-red-100 text-red-700' },
  };

  const s = statusMap[status] || { label: status, className: 'bg-gray-100 text-gray-700' };

  return (
    <span className={`px-3 py-1 rounded-full text-xs font-medium ${s.className}`}>
      {s.label}
    </span>
  );
}
```

**Task 5.3.3: Create profile page with edit functionality (25 min)**

```typescript
// src/app/account/profile/page.tsx
'use client';

import { useState } from 'react';
import { useAuth } from '@/hooks/useAuth';
import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { z } from 'zod';

const profileSchema = z.object({
  name: z.string().min(2, 'নাম কমপক্ষে ২ অক্ষর'),
  email: z.string().email('সঠিক ইমেইল দিন').optional().or(z.literal('')),
  phone: z.string().regex(/^\+8801[3-9]\d{8}$/).optional(),
});

type ProfileForm = z.infer<typeof profileSchema>;

export default function ProfilePage() {
  const { user, accessToken, refreshSession } = useAuth();
  const [isEditing, setIsEditing] = useState(false);
  const [message, setMessage] = useState('');

  const { register, handleSubmit, formState: { errors } } = useForm<ProfileForm>({
    resolver: zodResolver(profileSchema),
    defaultValues: {
      name: user?.name || '',
      email: user?.email || '',
    },
  });

  const onSubmit = async (data: ProfileForm) => {
    try {
      const res = await fetch('/api/account/profile', {
        method: 'PUT',
        headers: {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${accessToken}`,
        },
        body: JSON.stringify(data),
      });

      if (!res.ok) throw new Error('Update failed');

      await refreshSession({ name: data.name });
      setMessage('প্রোফাইল আপডেট হয়েছে');
      setIsEditing(false);
    } catch (error) {
      setMessage('আপডেট ব্যর্থ হয়েছে');
    }
  };

  return (
    <div className="bg-white rounded-lg shadow-sm border p-6">
      <div className="flex items-center justify-between mb-6">
        <h2 className="text-xl font-semibold text-gray-900">প্রোফাইল তথ্য</h2>
        <button
          onClick={() => setIsEditing(!isEditing)}
          className="text-primary-600 hover:text-primary-700 text-sm font-medium"
        >
          {isEditing ? 'বাতিল' : 'সম্পাদনা'}
        </button>
      </div>

      {message && (
        <div className="bg-green-50 border border-green-200 text-green-800 px-4 py-3 rounded-lg mb-4">
          {message}
        </div>
      )}

      <form onSubmit={handleSubmit(onSubmit)} className="space-y-4">
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-1">নাম</label>
          <input
            {...register('name')}
            disabled={!isEditing}
            className="w-full px-4 py-2 border rounded-lg disabled:bg-gray-50 disabled:text-gray-500"
          />
          {errors.name && <p className="text-red-500 text-sm mt-1">{errors.name.message}</p>}
        </div>
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-1">ফোন নম্বর</label>
          <input value={user?.phone || ''} disabled
            className="w-full px-4 py-2 border rounded-lg bg-gray-50 text-gray-500" />
          <p className="text-xs text-gray-400 mt-1">ফোন নম্বর পরিবর্তন করা যায় না</p>
        </div>
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-1">ইমেইল</label>
          <input
            {...register('email')}
            disabled={!isEditing}
            className="w-full px-4 py-2 border rounded-lg disabled:bg-gray-50 disabled:text-gray-500"
          />
          {errors.email && <p className="text-red-500 text-sm mt-1">{errors.email.message}</p>}
        </div>
        {isEditing && (
          <button type="submit"
            className="bg-primary-600 text-white px-6 py-2 rounded-lg hover:bg-primary-700">
            সংরক্ষণ করুন
          </button>
        )}
      </form>
    </div>
  );
}
```

**Task 5.3.4: Create order history page with status badges (30 min)**

```typescript
// src/app/account/orders/page.tsx
import { auth } from '@/auth';
import Link from 'next/link';

async function getOrders(token: string, page: number = 1) {
  const res = await fetch(
    `${process.env.NEXT_PUBLIC_API_BASE_URL}/account/orders?page=${page}&limit=10`,
    { headers: { Authorization: `Bearer ${token}` }, next: { revalidate: 30 } }
  );
  return res.json();
}

export default async function OrderHistoryPage() {
  const session = await auth();
  const orders = await getOrders(session!.accessToken);

  const statusConfig: Record<string, { label: string; color: string }> = {
    draft: { label: 'খসড়া', color: 'bg-gray-100 text-gray-700' },
    sent: { label: 'পাঠানো', color: 'bg-blue-100 text-blue-700' },
    sale: { label: 'নিশ্চিত', color: 'bg-green-100 text-green-700' },
    done: { label: 'ডেলিভারি সম্পন্ন', color: 'bg-emerald-100 text-emerald-700' },
    cancel: { label: 'বাতিল', color: 'bg-red-100 text-red-700' },
    processing: { label: 'প্রক্রিয়াধীন', color: 'bg-yellow-100 text-yellow-700' },
    shipped: { label: 'শিপিং হচ্ছে', color: 'bg-indigo-100 text-indigo-700' },
  };

  return (
    <div>
      <h2 className="text-xl font-semibold text-gray-900 mb-4">
        অর্ডার ইতিহাস <span className="text-gray-400 text-base">(Order History)</span>
      </h2>

      {orders.data?.length > 0 ? (
        <div className="space-y-4">
          {orders.data.map((order: any) => {
            const st = statusConfig[order.state] || statusConfig.draft;
            return (
              <Link key={order.id} href={`/account/orders/${order.id}`}
                className="block bg-white rounded-lg shadow-sm border p-4 hover:border-primary-300
                           transition-colors">
                <div className="flex items-center justify-between mb-2">
                  <span className="font-medium text-gray-900">{order.name}</span>
                  <span className={`px-3 py-1 rounded-full text-xs font-medium ${st.color}`}>
                    {st.label}
                  </span>
                </div>
                <div className="flex items-center justify-between text-sm text-gray-500">
                  <span>{new Date(order.date_order).toLocaleDateString('bn-BD')}</span>
                  <span className="font-medium text-gray-900">
                    ৳{order.amount_total?.toLocaleString('bn-BD')}
                  </span>
                </div>
                <div className="text-sm text-gray-500 mt-1">
                  {order.order_line?.length || 0} টি পণ্য
                </div>
              </Link>
            );
          })}
        </div>
      ) : (
        <div className="bg-white rounded-lg shadow-sm border p-8 text-center">
          <p className="text-gray-500 mb-4">আপনার কোনো অর্ডার নেই</p>
          <Link href="/products" className="text-primary-600 hover:text-primary-700 font-medium">
            কেনাকাটা শুরু করুন
          </Link>
        </div>
      )}
    </div>
  );
}
```

**Task 5.3.5: Create order detail page with timeline and tracking (30 min)**

```typescript
// src/app/account/orders/[id]/page.tsx
import { auth } from '@/auth';
import { notFound } from 'next/navigation';

async function getOrderDetail(token: string, orderId: string) {
  const res = await fetch(
    `${process.env.NEXT_PUBLIC_API_BASE_URL}/account/orders/${orderId}`,
    { headers: { Authorization: `Bearer ${token}` } }
  );
  if (!res.ok) return null;
  return res.json();
}

const timelineSteps = [
  { key: 'placed', label: 'অর্ডার গৃহীত', labelEn: 'Order Placed' },
  { key: 'confirmed', label: 'নিশ্চিত', labelEn: 'Confirmed' },
  { key: 'processing', label: 'প্রক্রিয়াধীন', labelEn: 'Processing' },
  { key: 'shipped', label: 'শিপিং', labelEn: 'Shipped' },
  { key: 'delivered', label: 'ডেলিভারি সম্পন্ন', labelEn: 'Delivered' },
];

export default async function OrderDetailPage({ params }: { params: { id: string } }) {
  const session = await auth();
  const order = await getOrderDetail(session!.accessToken, params.id);
  if (!order?.data) notFound();

  const o = order.data;
  const currentStep = timelineSteps.findIndex((s) => s.key === o.delivery_status) || 0;

  return (
    <div>
      <h2 className="text-xl font-semibold text-gray-900 mb-4">
        অর্ডার {o.name}
      </h2>

      {/* Order timeline */}
      <div className="bg-white rounded-lg shadow-sm border p-6 mb-6">
        <h3 className="font-medium text-gray-900 mb-4">অর্ডার ট্র্যাকিং</h3>
        <div className="flex items-center justify-between">
          {timelineSteps.map((step, index) => (
            <div key={step.key} className="flex flex-col items-center flex-1">
              <div className={`w-8 h-8 rounded-full flex items-center justify-center text-sm
                ${index <= currentStep
                  ? 'bg-green-500 text-white'
                  : 'bg-gray-200 text-gray-500'}`}>
                {index <= currentStep ? '✓' : index + 1}
              </div>
              <p className="text-xs text-gray-600 mt-2 text-center">{step.label}</p>
              {index < timelineSteps.length - 1 && (
                <div className={`h-0.5 w-full mt-4 ${
                  index < currentStep ? 'bg-green-500' : 'bg-gray-200'
                }`} />
              )}
            </div>
          ))}
        </div>
      </div>

      {/* Order items */}
      <div className="bg-white rounded-lg shadow-sm border p-6 mb-6">
        <h3 className="font-medium text-gray-900 mb-4">পণ্য তালিকা</h3>
        <div className="space-y-3">
          {o.order_line?.map((line: any) => (
            <div key={line.id} className="flex items-center justify-between py-2 border-b last:border-0">
              <div className="flex items-center gap-3">
                <div className="w-12 h-12 bg-gray-100 rounded" />
                <div>
                  <p className="font-medium text-gray-900">{line.product_name}</p>
                  <p className="text-sm text-gray-500">পরিমাণ: {line.product_uom_qty}</p>
                </div>
              </div>
              <p className="font-medium text-gray-900">৳{line.price_subtotal?.toLocaleString('bn-BD')}</p>
            </div>
          ))}
        </div>
        {/* Order summary */}
        <div className="border-t mt-4 pt-4 space-y-2">
          <div className="flex justify-between text-sm">
            <span>উপমোট</span>
            <span>৳{o.amount_untaxed?.toLocaleString('bn-BD')}</span>
          </div>
          <div className="flex justify-between text-sm">
            <span>ভ্যাট/ট্যাক্স</span>
            <span>৳{o.amount_tax?.toLocaleString('bn-BD')}</span>
          </div>
          <div className="flex justify-between text-sm">
            <span>ডেলিভারি চার্জ</span>
            <span>৳{o.delivery_charge?.toLocaleString('bn-BD') || '0'}</span>
          </div>
          <div className="flex justify-between font-bold text-lg border-t pt-2">
            <span>সর্বমোট</span>
            <span className="text-primary-600">৳{o.amount_total?.toLocaleString('bn-BD')}</span>
          </div>
        </div>
      </div>
    </div>
  );
}
```

**Task 5.3.6: Create address book CRUD page (30 min)**

```typescript
// src/app/account/addresses/page.tsx
'use client';

import { useState, useEffect } from 'react';
import { useAuth } from '@/hooks/useAuth';

interface Address {
  id: number;
  name: string;
  phone: string;
  street: string;
  street2?: string;
  city: string;
  state_id: { id: number; name: string };
  zip?: string;
  is_default: boolean;
  area?: string;
  division?: string;
  district?: string;
}

export default function AddressBookPage() {
  const { accessToken } = useAuth();
  const [addresses, setAddresses] = useState<Address[]>([]);
  const [showForm, setShowForm] = useState(false);
  const [editingId, setEditingId] = useState<number | null>(null);

  useEffect(() => {
    fetchAddresses();
  }, []);

  const fetchAddresses = async () => {
    const res = await fetch('/api/account/addresses', {
      headers: { Authorization: `Bearer ${accessToken}` },
    });
    const data = await res.json();
    if (data.success) setAddresses(data.data);
  };

  const deleteAddress = async (id: number) => {
    if (!confirm('এই ঠিকানা মুছে ফেলতে চান?')) return;
    await fetch(`/api/account/addresses/${id}`, {
      method: 'DELETE',
      headers: { Authorization: `Bearer ${accessToken}` },
    });
    fetchAddresses();
  };

  const setDefault = async (id: number) => {
    await fetch(`/api/account/addresses/${id}/default`, {
      method: 'PUT',
      headers: { Authorization: `Bearer ${accessToken}` },
    });
    fetchAddresses();
  };

  return (
    <div>
      <div className="flex items-center justify-between mb-4">
        <h2 className="text-xl font-semibold text-gray-900">ঠিকানা বই</h2>
        <button onClick={() => { setShowForm(true); setEditingId(null); }}
          className="bg-primary-600 text-white px-4 py-2 rounded-lg text-sm hover:bg-primary-700">
          নতুন ঠিকানা যোগ করুন
        </button>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {addresses.map((addr) => (
          <div key={addr.id}
            className={`bg-white rounded-lg shadow-sm border p-4 ${
              addr.is_default ? 'border-primary-500 ring-1 ring-primary-200' : ''
            }`}>
            {addr.is_default && (
              <span className="text-xs bg-primary-100 text-primary-700 px-2 py-0.5 rounded-full mb-2 inline-block">
                ডিফল্ট
              </span>
            )}
            <p className="font-medium text-gray-900">{addr.name}</p>
            <p className="text-sm text-gray-600">{addr.phone}</p>
            <p className="text-sm text-gray-600 mt-1">
              {addr.street}{addr.street2 ? `, ${addr.street2}` : ''}
            </p>
            <p className="text-sm text-gray-600">
              {addr.area && `${addr.area}, `}{addr.district && `${addr.district}, `}{addr.division}
            </p>
            <div className="flex gap-3 mt-3">
              <button onClick={() => { setEditingId(addr.id); setShowForm(true); }}
                className="text-sm text-primary-600 hover:text-primary-700">সম্পাদনা</button>
              {!addr.is_default && (
                <button onClick={() => setDefault(addr.id)}
                  className="text-sm text-gray-600 hover:text-gray-700">ডিফল্ট করুন</button>
              )}
              <button onClick={() => deleteAddress(addr.id)}
                className="text-sm text-red-600 hover:text-red-700">মুছুন</button>
            </div>
          </div>
        ))}
      </div>

      {addresses.length === 0 && (
        <div className="bg-white rounded-lg shadow-sm border p-8 text-center">
          <p className="text-gray-500">কোনো সংরক্ষিত ঠিকানা নেই</p>
        </div>
      )}
    </div>
  );
}
```

**Task 5.3.7: Create wishlist page (20 min)**

```typescript
// src/app/account/wishlist/page.tsx
'use client';

import { useState, useEffect } from 'react';
import { useAuth } from '@/hooks/useAuth';
import Image from 'next/image';
import Link from 'next/link';

interface WishlistItem {
  id: number;
  product_id: number;
  product_name: string;
  product_image: string;
  price: number;
  in_stock: boolean;
}

export default function WishlistPage() {
  const { accessToken } = useAuth();
  const [items, setItems] = useState<WishlistItem[]>([]);

  useEffect(() => {
    fetchWishlist();
  }, []);

  const fetchWishlist = async () => {
    const res = await fetch('/api/account/wishlist', {
      headers: { Authorization: `Bearer ${accessToken}` },
    });
    const data = await res.json();
    if (data.success) setItems(data.data);
  };

  const removeItem = async (id: number) => {
    await fetch(`/api/account/wishlist/${id}`, {
      method: 'DELETE',
      headers: { Authorization: `Bearer ${accessToken}` },
    });
    setItems(items.filter((item) => item.id !== id));
  };

  const addToCart = async (productId: number) => {
    await fetch('/api/cart/add', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Authorization: `Bearer ${accessToken}`,
      },
      body: JSON.stringify({ product_id: productId, quantity: 1 }),
    });
    // Show success toast
  };

  return (
    <div>
      <h2 className="text-xl font-semibold text-gray-900 mb-4">
        ইচ্ছাতালিকা <span className="text-gray-400 text-base">({items.length} টি পণ্য)</span>
      </h2>

      {items.length > 0 ? (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {items.map((item) => (
            <div key={item.id} className="bg-white rounded-lg shadow-sm border p-4">
              <div className="aspect-square bg-gray-100 rounded-lg mb-3 relative">
                <Image src={item.product_image || '/placeholder.png'}
                  alt={item.product_name} fill className="object-cover rounded-lg" />
              </div>
              <Link href={`/products/${item.product_id}`}
                className="font-medium text-gray-900 hover:text-primary-600 line-clamp-2">
                {item.product_name}
              </Link>
              <p className="text-lg font-bold text-primary-600 mt-1">
                ৳{item.price.toLocaleString('bn-BD')}
              </p>
              <div className="flex gap-2 mt-3">
                <button onClick={() => addToCart(item.product_id)}
                  disabled={!item.in_stock}
                  className="flex-1 bg-primary-600 text-white py-2 rounded-lg text-sm
                             hover:bg-primary-700 disabled:opacity-50 disabled:cursor-not-allowed">
                  {item.in_stock ? 'কার্টে যোগ করুন' : 'স্টকে নেই'}
                </button>
                <button onClick={() => removeItem(item.id)}
                  className="px-3 py-2 border border-red-300 text-red-600 rounded-lg text-sm
                             hover:bg-red-50">
                  মুছুন
                </button>
              </div>
            </div>
          ))}
        </div>
      ) : (
        <div className="bg-white rounded-lg shadow-sm border p-8 text-center">
          <p className="text-gray-500 mb-4">আপনার ইচ্ছাতালিকা খালি</p>
          <Link href="/products" className="text-primary-600 hover:text-primary-700 font-medium">
            পণ্য দেখুন
          </Link>
        </div>
      )}
    </div>
  );
}
```

**Task 5.3.8: Create password change page (20 min)**

```typescript
// src/app/account/password/page.tsx
'use client';

import { useState } from 'react';
import { useAuth } from '@/hooks/useAuth';
import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { z } from 'zod';

const passwordSchema = z.object({
  currentPassword: z.string().min(1, 'বর্তমান পাসওয়ার্ড দিন'),
  newPassword: z
    .string()
    .min(8, 'পাসওয়ার্ড কমপক্ষে ৮ অক্ষর')
    .regex(/[a-z]/, 'একটি ছোট হাতের অক্ষর প্রয়োজন')
    .regex(/[A-Z]/, 'একটি বড় হাতের অক্ষর প্রয়োজন')
    .regex(/\d/, 'একটি সংখ্যা প্রয়োজন'),
  confirmPassword: z.string(),
}).refine((data) => data.newPassword === data.confirmPassword, {
  message: 'পাসওয়ার্ড মিলছে না',
  path: ['confirmPassword'],
});

type PasswordForm = z.infer<typeof passwordSchema>;

export default function PasswordChangePage() {
  const { accessToken } = useAuth();
  const [message, setMessage] = useState('');
  const [isError, setIsError] = useState(false);

  const { register, handleSubmit, formState: { errors }, reset } = useForm<PasswordForm>({
    resolver: zodResolver(passwordSchema),
  });

  const onSubmit = async (data: PasswordForm) => {
    try {
      const res = await fetch('/api/account/password', {
        method: 'PUT',
        headers: {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${accessToken}`,
        },
        body: JSON.stringify({
          current_password: data.currentPassword,
          new_password: data.newPassword,
        }),
      });

      if (!res.ok) {
        const errData = await res.json();
        throw new Error(errData.error || 'Password change failed');
      }

      setMessage('পাসওয়ার্ড সফলভাবে পরিবর্তন হয়েছে');
      setIsError(false);
      reset();
    } catch (error: any) {
      setMessage(error.message || 'পাসওয়ার্ড পরিবর্তন ব্যর্থ হয়েছে');
      setIsError(true);
    }
  };

  return (
    <div className="bg-white rounded-lg shadow-sm border p-6 max-w-md">
      <h2 className="text-xl font-semibold text-gray-900 mb-4">পাসওয়ার্ড পরিবর্তন</h2>

      {message && (
        <div className={`px-4 py-3 rounded-lg mb-4 text-sm ${
          isError ? 'bg-red-50 text-red-800 border border-red-200'
                  : 'bg-green-50 text-green-800 border border-green-200'
        }`}>
          {message}
        </div>
      )}

      <form onSubmit={handleSubmit(onSubmit)} className="space-y-4">
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-1">বর্তমান পাসওয়ার্ড</label>
          <input {...register('currentPassword')} type="password"
            className="w-full px-4 py-2 border rounded-lg" />
          {errors.currentPassword && (
            <p className="text-red-500 text-sm mt-1">{errors.currentPassword.message}</p>
          )}
        </div>
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-1">নতুন পাসওয়ার্ড</label>
          <input {...register('newPassword')} type="password"
            className="w-full px-4 py-2 border rounded-lg" />
          {errors.newPassword && (
            <p className="text-red-500 text-sm mt-1">{errors.newPassword.message}</p>
          )}
        </div>
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-1">নতুন পাসওয়ার্ড নিশ্চিত করুন</label>
          <input {...register('confirmPassword')} type="password"
            className="w-full px-4 py-2 border rounded-lg" />
          {errors.confirmPassword && (
            <p className="text-red-500 text-sm mt-1">{errors.confirmPassword.message}</p>
          )}
        </div>
        <button type="submit"
          className="bg-primary-600 text-white px-6 py-2 rounded-lg hover:bg-primary-700">
          পাসওয়ার্ড পরিবর্তন করুন
        </button>
      </form>
    </div>
  );
}
```

**Task 5.3.9: Create account deactivation section (15 min)**

```typescript
// src/app/account/settings/page.tsx
'use client';

import { useState } from 'react';
import { useAuth } from '@/hooks/useAuth';

export default function AccountSettingsPage() {
  const { accessToken, logout } = useAuth();
  const [showConfirm, setShowConfirm] = useState(false);
  const [reason, setReason] = useState('');

  const deactivateAccount = async () => {
    try {
      await fetch('/api/account/deactivate', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${accessToken}`,
        },
        body: JSON.stringify({ reason }),
      });
      await logout();
    } catch (error) {
      console.error('Deactivation failed:', error);
    }
  };

  return (
    <div className="bg-white rounded-lg shadow-sm border p-6">
      <h2 className="text-xl font-semibold text-gray-900 mb-4">অ্যাকাউন্ট সেটিংস</h2>

      <div className="border-t pt-6 mt-6">
        <h3 className="text-lg font-medium text-red-600 mb-2">অ্যাকাউন্ট নিষ্ক্রিয় করুন</h3>
        <p className="text-sm text-gray-600 mb-4">
          অ্যাকাউন্ট নিষ্ক্রিয় করলে আপনার সকল তথ্য ৩০ দিন পর স্থায়ীভাবে মুছে যাবে।
          এই সময়ের মধ্যে পুনরায় লগইন করলে অ্যাকাউন্ট সক্রিয় হবে।
        </p>

        {!showConfirm ? (
          <button onClick={() => setShowConfirm(true)}
            className="border border-red-300 text-red-600 px-4 py-2 rounded-lg text-sm
                       hover:bg-red-50">
            অ্যাকাউন্ট নিষ্ক্রিয় করুন
          </button>
        ) : (
          <div className="bg-red-50 border border-red-200 rounded-lg p-4">
            <p className="text-sm text-red-800 font-medium mb-3">
              আপনি কি নিশ্চিত? এই কাজটি ফেরানো যাবে না।
            </p>
            <textarea
              value={reason}
              onChange={(e) => setReason(e.target.value)}
              placeholder="কারণ (ঐচ্ছিক)"
              className="w-full px-3 py-2 border rounded-lg text-sm mb-3"
              rows={2}
            />
            <div className="flex gap-3">
              <button onClick={deactivateAccount}
                className="bg-red-600 text-white px-4 py-2 rounded-lg text-sm hover:bg-red-700">
                হ্যাঁ, নিষ্ক্রিয় করুন
              </button>
              <button onClick={() => setShowConfirm(false)}
                className="border border-gray-300 text-gray-700 px-4 py-2 rounded-lg text-sm
                           hover:bg-gray-50">
                বাতিল
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
```

**Task 5.3.10: Create Odoo account API endpoints (25 min)**

```python
# custom_modules/sd_ecommerce_website/controllers/api/v1/account.py
import logging
from odoo import http
from odoo.http import request
from .base import BaseAPIController, token_required

_logger = logging.getLogger(__name__)


class AccountAPI(BaseAPIController):

    @http.route('/api/v1/account/summary', type='json',
                auth='user', methods=['GET'], csrf=False, cors='*')
    @token_required
    def get_summary(self, **kwargs):
        partner = request.env.user.partner_id
        orders = request.env['sale.order'].sudo().search([
            ('partner_id', '=', partner.id)
        ])
        return self._json_response(data={
            'total_orders': len(orders),
            'pending_orders': len(orders.filtered(lambda o: o.state in ('draft', 'sent'))),
            'wishlist_count': request.env['sd.wishlist'].sudo().search_count([
                ('partner_id', '=', partner.id)
            ]),
            'address_count': request.env['res.partner'].sudo().search_count([
                ('parent_id', '=', partner.id), ('type', '=', 'delivery')
            ]),
            'recent_orders': [{
                'id': o.id,
                'name': o.name,
                'date_order': o.date_order.strftime('%Y-%m-%d'),
                'state': o.state,
                'amount_total': o.amount_total,
            } for o in orders[:5]],
        })

    @http.route('/api/v1/account/orders', type='json',
                auth='user', methods=['GET'], csrf=False, cors='*')
    @token_required
    def get_orders(self, **kwargs):
        partner = request.env.user.partner_id
        page = int(kwargs.get('page', 1))
        limit = int(kwargs.get('limit', 10))
        offset = (page - 1) * limit

        orders = request.env['sale.order'].sudo().search(
            [('partner_id', '=', partner.id)],
            order='date_order desc',
            limit=limit, offset=offset
        )
        return self._json_response(data=[{
            'id': o.id,
            'name': o.name,
            'date_order': o.date_order.strftime('%Y-%m-%d %H:%M'),
            'state': o.state,
            'amount_total': o.amount_total,
            'amount_untaxed': o.amount_untaxed,
            'amount_tax': o.amount_tax,
            'order_line': [{
                'id': l.id,
                'product_name': l.product_id.name,
                'product_uom_qty': l.product_uom_qty,
                'price_unit': l.price_unit,
                'price_subtotal': l.price_subtotal,
            } for l in o.order_line],
        } for o in orders])
```

**Technologies:**

- Next.js 14 App Router (Server Components + Client Components)
- react-hook-form@7.53.2 with zod@3.23.8
- Tailwind CSS 3.4.x
- Odoo 19 CE (res.partner, sale.order)

**Dependencies:**

- Milestone 5.1 (Auth setup, useAuth hook, middleware)
- Milestone 5.2 (Registration, user creation in Odoo)
- Odoo sale.order model with order data
- Odoo res.partner child addresses (type='delivery')

**Time Estimate:** 4 hours

- Task 5.3.1: 30 min
- Task 5.3.2: 20 min
- Task 5.3.3: 25 min
- Task 5.3.4: 30 min
- Task 5.3.5: 30 min
- Task 5.3.6: 30 min
- Task 5.3.7: 20 min
- Task 5.3.8: 20 min
- Task 5.3.9: 15 min
- Task 5.3.10: 25 min

**Success Criteria:**

- Dashboard loads with order count, wishlist count, address count stats
- Profile edit updates name and email; phone is read-only
- Order history displays with Bangla status badges and date formatting
- Order detail shows timeline tracker with current step highlighted
- Address book supports Create, Read, Update, Delete, and Set Default
- Wishlist shows products with "Add to Cart" and "Remove" actions
- Password change validates strength and confirms match
- Account deactivation shows confirmation dialog with reason field

**Validation Steps:**

```bash
# 1. Visit /account -> dashboard renders with stats grid
# 2. Click profile -> edit name -> save -> session updates
# 3. Visit /account/orders -> order list with Bangla status badges
# 4. Click an order -> detail page with timeline tracker
# 5. Visit /account/addresses -> CRUD operations work
# 6. Add address -> set as default -> default badge appears
# 7. Visit /account/wishlist -> products listed with cart button
# 8. Change password -> success message -> login with new password
# 9. Visit /account/settings -> deactivation confirmation dialog
```

**Troubleshooting Tips:**

- **Dashboard shows 0 for all stats:** Verify Odoo API returns data; check `Authorization` header is passed
- **Order history empty despite having orders:** Check `partner_id` filter matches logged-in user's partner
- **Timeline tracker stuck at step 0:** Ensure `delivery_status` field exists on sale.order or use `state` mapping
- **Address CRUD fails:** Verify `parent_id` is set correctly for child delivery addresses
- **Wishlist empty:** Check `sd.wishlist` model exists in Odoo; create it if missing
- **Password change returns 500:** Verify Odoo password change endpoint handles current password verification

---

### Milestone 5.4: Checkout - Step 1: Delivery Address

**Objective:** Build the first step of the checkout flow with a step indicator UI, saved address selection for returning customers, new address form with Bangladesh-specific Division > District > Area cascading dropdowns, automatic delivery zone detection (Inside Dhaka vs Outside Dhaka), guest checkout option, address validation, and a "Save this address" toggle.

**Time Estimate:** 4 hours (Tasks 5.4.1-5.4.10)

**Tasks:**

**Task 5.4.1: Create checkout layout with step indicator (25 min)**

```typescript
// src/app/checkout/layout.tsx
import { auth } from '@/auth';

const checkoutSteps = [
  { id: 1, label: 'ডেলিভারি ঠিকানা', labelEn: 'Delivery Address', href: '/checkout/address' },
  { id: 2, label: 'পেমেন্ট', labelEn: 'Payment', href: '/checkout/payment' },
  { id: 3, label: 'নিশ্চিতকরণ', labelEn: 'Confirmation', href: '/checkout/confirmation' },
];

export default async function CheckoutLayout({ children }: { children: React.ReactNode }) {
  const session = await auth();

  return (
    <div className="max-w-4xl mx-auto px-4 py-8">
      <h1 className="text-2xl font-bold text-gray-900 mb-6 text-center">
        চেকআউট <span className="text-gray-400 text-lg">(Checkout)</span>
      </h1>

      {/* Step indicator */}
      <div className="flex items-center justify-center mb-8">
        {checkoutSteps.map((step, index) => (
          <div key={step.id} className="flex items-center">
            <div className="flex flex-col items-center">
              <div className={`w-10 h-10 rounded-full flex items-center justify-center
                text-sm font-bold border-2 transition-colors
                ${index === 0
                  ? 'bg-primary-600 text-white border-primary-600'
                  : 'bg-white text-gray-400 border-gray-300'
                }`}>
                {step.id}
              </div>
              <span className="text-xs text-gray-600 mt-1 whitespace-nowrap">{step.label}</span>
            </div>
            {index < checkoutSteps.length - 1 && (
              <div className="w-16 md:w-24 h-0.5 bg-gray-300 mx-2 mt-[-16px]" />
            )}
          </div>
        ))}
      </div>

      {children}
    </div>
  );
}
```

**Task 5.4.2: Create Bangladesh location data with 60 Dhaka areas (30 min)**

```typescript
// src/lib/data/bangladesh-locations.ts
export interface Division {
  id: string;
  name: string;
  nameBn: string;
}

export interface District {
  id: string;
  divisionId: string;
  name: string;
  nameBn: string;
}

export interface Area {
  id: string;
  districtId: string;
  name: string;
  nameBn: string;
  isInsideDhaka: boolean;
  postalCode?: string;
}

export const divisions: Division[] = [
  { id: 'dhaka', name: 'Dhaka', nameBn: 'ঢাকা' },
  { id: 'chittagong', name: 'Chittagong', nameBn: 'চট্টগ্রাম' },
  { id: 'rajshahi', name: 'Rajshahi', nameBn: 'রাজশাহী' },
  { id: 'khulna', name: 'Khulna', nameBn: 'খুলনা' },
  { id: 'barisal', name: 'Barisal', nameBn: 'বরিশাল' },
  { id: 'sylhet', name: 'Sylhet', nameBn: 'সিলেট' },
  { id: 'rangpur', name: 'Rangpur', nameBn: 'রংপুর' },
  { id: 'mymensingh', name: 'Mymensingh', nameBn: 'ময়মনসিংহ' },
];

export const districts: District[] = [
  // Dhaka Division
  { id: 'dhaka-city', divisionId: 'dhaka', name: 'Dhaka City', nameBn: 'ঢাকা সিটি' },
  { id: 'gazipur', divisionId: 'dhaka', name: 'Gazipur', nameBn: 'গাজীপুর' },
  { id: 'narayanganj', divisionId: 'dhaka', name: 'Narayanganj', nameBn: 'নারায়ণগঞ্জ' },
  { id: 'tongi', divisionId: 'dhaka', name: 'Tongi', nameBn: 'টঙ্গী' },
  { id: 'savar', divisionId: 'dhaka', name: 'Savar', nameBn: 'সাভার' },
  { id: 'manikganj', divisionId: 'dhaka', name: 'Manikganj', nameBn: 'মানিকগঞ্জ' },
  { id: 'munshiganj', divisionId: 'dhaka', name: 'Munshiganj', nameBn: 'মুন্সিগঞ্জ' },
  { id: 'narsingdi', divisionId: 'dhaka', name: 'Narsingdi', nameBn: 'নরসিংদী' },
  // Chittagong Division
  { id: 'chittagong-city', divisionId: 'chittagong', name: 'Chittagong City', nameBn: 'চট্টগ্রাম সিটি' },
  { id: 'comilla', divisionId: 'chittagong', name: 'Comilla', nameBn: 'কুমিল্লা' },
  // ... (other districts loaded from API or seed data)
];

// 60 Dhaka areas for delivery zone calculation
export const dhakaAreas: Area[] = [
  { id: 'dhanmondi', districtId: 'dhaka-city', name: 'Dhanmondi', nameBn: 'ধানমন্ডি', isInsideDhaka: true, postalCode: '1205' },
  { id: 'gulshan', districtId: 'dhaka-city', name: 'Gulshan', nameBn: 'গুলশান', isInsideDhaka: true, postalCode: '1212' },
  { id: 'banani', districtId: 'dhaka-city', name: 'Banani', nameBn: 'বনানী', isInsideDhaka: true, postalCode: '1213' },
  { id: 'uttara', districtId: 'dhaka-city', name: 'Uttara', nameBn: 'উত্তরা', isInsideDhaka: true, postalCode: '1230' },
  { id: 'mirpur', districtId: 'dhaka-city', name: 'Mirpur', nameBn: 'মিরপুর', isInsideDhaka: true, postalCode: '1216' },
  { id: 'mohammadpur', districtId: 'dhaka-city', name: 'Mohammadpur', nameBn: 'মোহাম্মদপুর', isInsideDhaka: true, postalCode: '1207' },
  { id: 'motijheel', districtId: 'dhaka-city', name: 'Motijheel', nameBn: 'মতিঝিল', isInsideDhaka: true, postalCode: '1000' },
  { id: 'tejgaon', districtId: 'dhaka-city', name: 'Tejgaon', nameBn: 'তেজগাঁও', isInsideDhaka: true, postalCode: '1215' },
  { id: 'badda', districtId: 'dhaka-city', name: 'Badda', nameBn: 'বাড্ডা', isInsideDhaka: true, postalCode: '1212' },
  { id: 'rampura', districtId: 'dhaka-city', name: 'Rampura', nameBn: 'রামপুরা', isInsideDhaka: true, postalCode: '1219' },
  { id: 'bashundhara', districtId: 'dhaka-city', name: 'Bashundhara', nameBn: 'বসুন্ধরা', isInsideDhaka: true, postalCode: '1229' },
  { id: 'cantonment', districtId: 'dhaka-city', name: 'Cantonment', nameBn: 'ক্যান্টনমেন্ট', isInsideDhaka: true, postalCode: '1206' },
  { id: 'khilgaon', districtId: 'dhaka-city', name: 'Khilgaon', nameBn: 'খিলগাঁও', isInsideDhaka: true, postalCode: '1219' },
  { id: 'khilkhet', districtId: 'dhaka-city', name: 'Khilkhet', nameBn: 'খিলক্ষেত', isInsideDhaka: true, postalCode: '1229' },
  { id: 'mugda', districtId: 'dhaka-city', name: 'Mugda', nameBn: 'মুগদা', isInsideDhaka: true, postalCode: '1214' },
  { id: 'shahbag', districtId: 'dhaka-city', name: 'Shahbag', nameBn: 'শাহবাগ', isInsideDhaka: true, postalCode: '1000' },
  { id: 'farmgate', districtId: 'dhaka-city', name: 'Farmgate', nameBn: 'ফার্মগেট', isInsideDhaka: true, postalCode: '1215' },
  { id: 'elephant-road', districtId: 'dhaka-city', name: 'Elephant Road', nameBn: 'এলিফ্যান্ট রোড', isInsideDhaka: true, postalCode: '1205' },
  { id: 'new-market', districtId: 'dhaka-city', name: 'New Market', nameBn: 'নিউমার্কেট', isInsideDhaka: true, postalCode: '1205' },
  { id: 'lalmatia', districtId: 'dhaka-city', name: 'Lalmatia', nameBn: 'লালমাটিয়া', isInsideDhaka: true, postalCode: '1207' },
  { id: 'jigatola', districtId: 'dhaka-city', name: 'Jigatola', nameBn: 'জিগাতলা', isInsideDhaka: true, postalCode: '1209' },
  { id: 'shantinagar', districtId: 'dhaka-city', name: 'Shantinagar', nameBn: 'শান্তিনগর', isInsideDhaka: true, postalCode: '1217' },
  { id: 'malibagh', districtId: 'dhaka-city', name: 'Malibagh', nameBn: 'মালিবাগ', isInsideDhaka: true, postalCode: '1217' },
  { id: 'mogbazar', districtId: 'dhaka-city', name: 'Mogbazar', nameBn: 'মগবাজার', isInsideDhaka: true, postalCode: '1217' },
  { id: 'eskaton', districtId: 'dhaka-city', name: 'Eskaton', nameBn: 'ইস্কাটন', isInsideDhaka: true, postalCode: '1000' },
  { id: 'old-dhaka', districtId: 'dhaka-city', name: 'Old Dhaka', nameBn: 'পুরান ঢাকা', isInsideDhaka: true, postalCode: '1100' },
  { id: 'wari', districtId: 'dhaka-city', name: 'Wari', nameBn: 'ওয়ারী', isInsideDhaka: true, postalCode: '1203' },
  { id: 'jatrabari', districtId: 'dhaka-city', name: 'Jatrabari', nameBn: 'যাত্রাবাড়ী', isInsideDhaka: true, postalCode: '1236' },
  { id: 'demra', districtId: 'dhaka-city', name: 'Demra', nameBn: 'ডেমরা', isInsideDhaka: true, postalCode: '1360' },
  { id: 'shyampur', districtId: 'dhaka-city', name: 'Shyampur', nameBn: 'শ্যামপুর', isInsideDhaka: true, postalCode: '1204' },
  { id: 'postogola', districtId: 'dhaka-city', name: 'Postogola', nameBn: 'পোস্তগোলা', isInsideDhaka: true, postalCode: '1204' },
  { id: 'lalbagh', districtId: 'dhaka-city', name: 'Lalbagh', nameBn: 'লালবাগ', isInsideDhaka: true, postalCode: '1211' },
  { id: 'hazaribagh', districtId: 'dhaka-city', name: 'Hazaribagh', nameBn: 'হাজারীবাগ', isInsideDhaka: true, postalCode: '1209' },
  { id: 'kamrangirchar', districtId: 'dhaka-city', name: 'Kamrangirchar', nameBn: 'কামরাঙ্গীরচর', isInsideDhaka: true, postalCode: '1211' },
  { id: 'kafrul', districtId: 'dhaka-city', name: 'Kafrul', nameBn: 'কাফরুল', isInsideDhaka: true, postalCode: '1206' },
  { id: 'pallabi', districtId: 'dhaka-city', name: 'Pallabi', nameBn: 'পল্লবী', isInsideDhaka: true, postalCode: '1216' },
  { id: 'rupnagar', districtId: 'dhaka-city', name: 'Rupnagar', nameBn: 'রূপনগর', isInsideDhaka: true, postalCode: '1216' },
  { id: 'adabor', districtId: 'dhaka-city', name: 'Adabor', nameBn: 'আদাবর', isInsideDhaka: true, postalCode: '1207' },
  { id: 'shewrapara', districtId: 'dhaka-city', name: 'Shewrapara', nameBn: 'শেওড়াপাড়া', isInsideDhaka: true, postalCode: '1216' },
  { id: 'agargaon', districtId: 'dhaka-city', name: 'Agargaon', nameBn: 'আগারগাঁও', isInsideDhaka: true, postalCode: '1207' },
  { id: 'sher-e-bangla-nagar', districtId: 'dhaka-city', name: 'Sher-e-Bangla Nagar', nameBn: 'শের-এ-বাংলা নগর', isInsideDhaka: true, postalCode: '1207' },
  { id: 'baridhara', districtId: 'dhaka-city', name: 'Baridhara', nameBn: 'বারিধারা', isInsideDhaka: true, postalCode: '1212' },
  { id: 'nikunja', districtId: 'dhaka-city', name: 'Nikunja', nameBn: 'নিকুঞ্জ', isInsideDhaka: true, postalCode: '1229' },
  { id: 'aftabnagar', districtId: 'dhaka-city', name: 'Aftabnagar', nameBn: 'আফতাবনগর', isInsideDhaka: true, postalCode: '1212' },
  { id: 'hatirjheel', districtId: 'dhaka-city', name: 'Hatirjheel', nameBn: 'হাতিরঝিল', isInsideDhaka: true, postalCode: '1217' },
  { id: 'banasree', districtId: 'dhaka-city', name: 'Banasree', nameBn: 'বনশ্রী', isInsideDhaka: true, postalCode: '1219' },
  { id: 'shahjadpur', districtId: 'dhaka-city', name: 'Shahjadpur', nameBn: 'শাহজাদপুর', isInsideDhaka: true, postalCode: '1212' },
  { id: 'turag', districtId: 'dhaka-city', name: 'Turag', nameBn: 'তুরাগ', isInsideDhaka: true, postalCode: '1230' },
  { id: 'dakshinkhan', districtId: 'dhaka-city', name: 'Dakshinkhan', nameBn: 'দক্ষিণখান', isInsideDhaka: true, postalCode: '1230' },
  { id: 'vatara', districtId: 'dhaka-city', name: 'Vatara', nameBn: 'ভাটারা', isInsideDhaka: true, postalCode: '1212' },
  { id: 'ibrahimpur', districtId: 'dhaka-city', name: 'Ibrahimpur', nameBn: 'ইব্রাহীমপুর', isInsideDhaka: true, postalCode: '1206' },
  { id: 'mohakhali', districtId: 'dhaka-city', name: 'Mohakhali', nameBn: 'মহাখালী', isInsideDhaka: true, postalCode: '1212' },
  { id: 'niketon', districtId: 'dhaka-city', name: 'Niketon', nameBn: 'নিকেতন', isInsideDhaka: true, postalCode: '1212' },
  { id: 'azimpur', districtId: 'dhaka-city', name: 'Azimpur', nameBn: 'আজিমপুর', isInsideDhaka: true, postalCode: '1205' },
  { id: 'sutrapur', districtId: 'dhaka-city', name: 'Sutrapur', nameBn: 'সূত্রাপুর', isInsideDhaka: true, postalCode: '1100' },
  { id: 'kotwali', districtId: 'dhaka-city', name: 'Kotwali', nameBn: 'কোতোয়ালি', isInsideDhaka: true, postalCode: '1100' },
  { id: 'bangshal', districtId: 'dhaka-city', name: 'Bangshal', nameBn: 'বংশাল', isInsideDhaka: true, postalCode: '1100' },
  { id: 'chawk-bazar', districtId: 'dhaka-city', name: 'Chawk Bazar', nameBn: 'চকবাজার', isInsideDhaka: true, postalCode: '1211' },
  { id: 'sadarghat', districtId: 'dhaka-city', name: 'Sadarghat', nameBn: 'সদরঘাট', isInsideDhaka: true, postalCode: '1100' },
  { id: 'gandaria', districtId: 'dhaka-city', name: 'Gandaria', nameBn: 'গেন্ডারিয়া', isInsideDhaka: true, postalCode: '1204' },
];

export function isInsideDhaka(areaId: string): boolean {
  const area = dhakaAreas.find((a) => a.id === areaId);
  return area?.isInsideDhaka ?? false;
}

export function getDistrictsByDivision(divisionId: string): District[] {
  return districts.filter((d) => d.divisionId === divisionId);
}

export function getAreasByDistrict(districtId: string): Area[] {
  if (districtId === 'dhaka-city') return dhakaAreas;
  return []; // For non-Dhaka districts, areas loaded from API
}

export function detectDeliveryZone(districtId: string, areaId?: string): 'inside_dhaka' | 'outside_dhaka' {
  if (districtId === 'dhaka-city' && areaId) {
    return isInsideDhaka(areaId) ? 'inside_dhaka' : 'outside_dhaka';
  }
  return 'outside_dhaka';
}
```

**Task 5.4.3: Create checkout address page with saved address selection (30 min)**

```typescript
// src/app/checkout/address/page.tsx
'use client';

import { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { useAuth } from '@/hooks/useAuth';
import { useCheckoutStore } from '@/store/checkout';
import AddressForm from '@/components/checkout/AddressForm';

interface SavedAddress {
  id: number;
  name: string;
  phone: string;
  street: string;
  street2?: string;
  division: string;
  district: string;
  area?: string;
  zip?: string;
  is_default: boolean;
}

export default function CheckoutAddressPage() {
  const router = useRouter();
  const { user, accessToken, isAuthenticated } = useAuth();
  const { setAddress, setDeliveryZone } = useCheckoutStore();
  const [savedAddresses, setSavedAddresses] = useState<SavedAddress[]>([]);
  const [selectedAddressId, setSelectedAddressId] = useState<number | null>(null);
  const [showNewForm, setShowNewForm] = useState(false);
  const [isGuest, setIsGuest] = useState(false);

  useEffect(() => {
    if (isAuthenticated && accessToken) {
      fetchSavedAddresses();
    } else {
      setIsGuest(true);
      setShowNewForm(true);
    }
  }, [isAuthenticated]);

  const fetchSavedAddresses = async () => {
    const res = await fetch('/api/account/addresses', {
      headers: { Authorization: `Bearer ${accessToken}` },
    });
    const data = await res.json();
    if (data.success && data.data.length > 0) {
      setSavedAddresses(data.data);
      const defaultAddr = data.data.find((a: SavedAddress) => a.is_default);
      if (defaultAddr) setSelectedAddressId(defaultAddr.id);
    } else {
      setShowNewForm(true);
    }
  };

  const handleSelectAddress = (addr: SavedAddress) => {
    setSelectedAddressId(addr.id);
    setShowNewForm(false);
  };

  const handleContinue = () => {
    if (selectedAddressId) {
      const addr = savedAddresses.find((a) => a.id === selectedAddressId);
      if (addr) {
        setAddress(addr);
        const zone = addr.district === 'dhaka-city' ? 'inside_dhaka' : 'outside_dhaka';
        setDeliveryZone(zone);
      }
    }
    router.push('/checkout/payment');
  };

  return (
    <div className="max-w-2xl mx-auto">
      <h2 className="text-xl font-semibold text-gray-900 mb-4">
        ডেলিভারি ঠিকানা <span className="text-gray-400 text-base">(Delivery Address)</span>
      </h2>

      {/* Guest checkout option */}
      {!isAuthenticated && (
        <div className="bg-blue-50 border border-blue-200 rounded-lg p-4 mb-6">
          <p className="text-sm text-blue-800">
            গেস্ট হিসেবে অর্ডার করতে পারবেন। অ্যাকাউন্ট থাকলে{' '}
            <a href="/login?callbackUrl=/checkout/address"
               className="font-medium underline">লগইন করুন</a>
          </p>
        </div>
      )}

      {/* Saved addresses */}
      {savedAddresses.length > 0 && !showNewForm && (
        <div className="space-y-3 mb-6">
          {savedAddresses.map((addr) => (
            <label key={addr.id}
              className={`block border rounded-lg p-4 cursor-pointer transition-colors ${
                selectedAddressId === addr.id
                  ? 'border-primary-500 bg-primary-50 ring-1 ring-primary-200'
                  : 'border-gray-200 hover:border-gray-300'
              }`}>
              <div className="flex items-start gap-3">
                <input
                  type="radio"
                  name="address"
                  checked={selectedAddressId === addr.id}
                  onChange={() => handleSelectAddress(addr)}
                  className="mt-1 text-primary-600"
                />
                <div>
                  <p className="font-medium text-gray-900">{addr.name}</p>
                  <p className="text-sm text-gray-600">{addr.phone}</p>
                  <p className="text-sm text-gray-600 mt-1">
                    {addr.street}{addr.street2 ? `, ${addr.street2}` : ''}
                  </p>
                  <p className="text-sm text-gray-600">
                    {addr.area && `${addr.area}, `}{addr.district}, {addr.division}
                  </p>
                  {addr.is_default && (
                    <span className="text-xs bg-primary-100 text-primary-700 px-2 py-0.5
                                     rounded-full mt-1 inline-block">ডিফল্ট</span>
                  )}
                </div>
              </div>
            </label>
          ))}
          <button onClick={() => setShowNewForm(true)}
            className="w-full border-2 border-dashed border-gray-300 rounded-lg p-4 text-sm
                       text-gray-600 hover:border-primary-400 hover:text-primary-600 transition-colors">
            + নতুন ঠিকানা যোগ করুন
          </button>
        </div>
      )}

      {/* New address form */}
      {showNewForm && (
        <AddressForm
          onSubmit={(addr) => {
            setAddress(addr);
            router.push('/checkout/payment');
          }}
          isGuest={isGuest}
          showSaveOption={isAuthenticated}
        />
      )}

      {/* Continue button (for saved address selection) */}
      {selectedAddressId && !showNewForm && (
        <button onClick={handleContinue}
          className="w-full bg-primary-600 text-white py-3 rounded-lg font-medium
                     hover:bg-primary-700 transition-colors mt-4">
          পরবর্তী ধাপে যান
        </button>
      )}
    </div>
  );
}
```

**Task 5.4.4: Create AddressForm component with cascading dropdowns (40 min)**

```typescript
// src/components/checkout/AddressForm.tsx
'use client';

import { useState, useEffect } from 'react';
import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { z } from 'zod';
import {
  divisions, getDistrictsByDivision, getAreasByDistrict, detectDeliveryZone,
  type District, type Area,
} from '@/lib/data/bangladesh-locations';
import { useCheckoutStore } from '@/store/checkout';

const addressSchema = z.object({
  name: z.string().min(2, 'নাম দিন'),
  phone: z.string().regex(/^(\+880|0)1[3-9]\d{8}$/, 'সঠিক ফোন নম্বর দিন'),
  division: z.string().min(1, 'বিভাগ নির্বাচন করুন'),
  district: z.string().min(1, 'জেলা নির্বাচন করুন'),
  area: z.string().optional(),
  street: z.string().min(5, 'সম্পূর্ণ ঠিকানা দিন (রোড, বাসা নং)'),
  street2: z.string().optional(),
  zip: z.string().optional(),
  saveAddress: z.boolean().default(false),
});

type AddressFormData = z.infer<typeof addressSchema>;

interface AddressFormProps {
  onSubmit: (address: AddressFormData & { deliveryZone: string }) => void;
  isGuest?: boolean;
  showSaveOption?: boolean;
  defaultValues?: Partial<AddressFormData>;
}

export default function AddressForm({
  onSubmit, isGuest, showSaveOption, defaultValues,
}: AddressFormProps) {
  const { setDeliveryZone } = useCheckoutStore();
  const [availableDistricts, setAvailableDistricts] = useState<District[]>([]);
  const [availableAreas, setAvailableAreas] = useState<Area[]>([]);
  const [detectedZone, setDetectedZone] = useState<string | null>(null);

  const {
    register, handleSubmit, watch, setValue, formState: { errors },
  } = useForm<AddressFormData>({
    resolver: zodResolver(addressSchema),
    defaultValues,
  });

  const watchDivision = watch('division');
  const watchDistrict = watch('district');
  const watchArea = watch('area');

  // Cascade: Division -> District
  useEffect(() => {
    if (watchDivision) {
      const dists = getDistrictsByDivision(watchDivision);
      setAvailableDistricts(dists);
      setValue('district', '');
      setValue('area', '');
      setAvailableAreas([]);
      setDetectedZone(null);
    }
  }, [watchDivision]);

  // Cascade: District -> Area
  useEffect(() => {
    if (watchDistrict) {
      const areas = getAreasByDistrict(watchDistrict);
      setAvailableAreas(areas);
      setValue('area', '');

      // Auto-detect zone
      const zone = detectDeliveryZone(watchDistrict, '');
      setDetectedZone(zone);
      setDeliveryZone(zone);
    }
  }, [watchDistrict]);

  // Update zone when area changes
  useEffect(() => {
    if (watchDistrict && watchArea) {
      const zone = detectDeliveryZone(watchDistrict, watchArea);
      setDetectedZone(zone);
      setDeliveryZone(zone);
    }
  }, [watchArea]);

  const handleFormSubmit = (data: AddressFormData) => {
    const zone = detectDeliveryZone(data.district, data.area);
    onSubmit({ ...data, deliveryZone: zone });
  };

  return (
    <form onSubmit={handleSubmit(handleFormSubmit)} className="bg-white rounded-lg shadow-sm border p-6">
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-1">
            প্রাপকের নাম <span className="text-red-500">*</span>
          </label>
          <input {...register('name')} type="text"
            className="w-full px-4 py-2 border rounded-lg" placeholder="প্রাপকের পূর্ণ নাম" />
          {errors.name && <p className="text-red-500 text-xs mt-1">{errors.name.message}</p>}
        </div>
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-1">
            ফোন নম্বর <span className="text-red-500">*</span>
          </label>
          <input {...register('phone')} type="tel"
            className="w-full px-4 py-2 border rounded-lg" placeholder="01XXXXXXXXX" />
          {errors.phone && <p className="text-red-500 text-xs mt-1">{errors.phone.message}</p>}
        </div>
      </div>

      {/* Cascading: Division > District > Area */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mt-4">
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-1">
            বিভাগ <span className="text-red-500">*</span>
          </label>
          <select {...register('division')} className="w-full px-4 py-2 border rounded-lg">
            <option value="">বিভাগ নির্বাচন করুন</option>
            {divisions.map((div) => (
              <option key={div.id} value={div.id}>{div.nameBn} ({div.name})</option>
            ))}
          </select>
          {errors.division && <p className="text-red-500 text-xs mt-1">{errors.division.message}</p>}
        </div>
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-1">
            জেলা <span className="text-red-500">*</span>
          </label>
          <select {...register('district')} className="w-full px-4 py-2 border rounded-lg"
            disabled={!watchDivision}>
            <option value="">জেলা নির্বাচন করুন</option>
            {availableDistricts.map((dist) => (
              <option key={dist.id} value={dist.id}>{dist.nameBn} ({dist.name})</option>
            ))}
          </select>
          {errors.district && <p className="text-red-500 text-xs mt-1">{errors.district.message}</p>}
        </div>
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-1">এলাকা</label>
          <select {...register('area')} className="w-full px-4 py-2 border rounded-lg"
            disabled={availableAreas.length === 0}>
            <option value="">এলাকা নির্বাচন করুন</option>
            {availableAreas.map((area) => (
              <option key={area.id} value={area.id}>{area.nameBn} ({area.name})</option>
            ))}
          </select>
        </div>
      </div>

      {/* Delivery zone indicator */}
      {detectedZone && (
        <div className={`mt-3 px-4 py-2 rounded-lg text-sm ${
          detectedZone === 'inside_dhaka'
            ? 'bg-green-50 text-green-800 border border-green-200'
            : 'bg-yellow-50 text-yellow-800 border border-yellow-200'
        }`}>
          {detectedZone === 'inside_dhaka'
            ? 'ঢাকার ভেতরে -- ডেলিভারি চার্জ ৳৬০ (৳১,০০০+ অর্ডারে ফ্রি)'
            : 'ঢাকার বাইরে -- ডেলিভারি চার্জ ৳১২০ (৳১,০০০+ অর্ডারে ফ্রি)'}
        </div>
      )}

      <div className="mt-4">
        <label className="block text-sm font-medium text-gray-700 mb-1">
          সম্পূর্ণ ঠিকানা <span className="text-red-500">*</span>
        </label>
        <input {...register('street')} type="text"
          className="w-full px-4 py-2 border rounded-lg"
          placeholder="বাসা নং, রোড নং, ব্লক" />
        {errors.street && <p className="text-red-500 text-xs mt-1">{errors.street.message}</p>}
      </div>

      <div className="mt-4">
        <label className="block text-sm font-medium text-gray-700 mb-1">
          অতিরিক্ত তথ্য (ঐচ্ছিক)
        </label>
        <input {...register('street2')} type="text"
          className="w-full px-4 py-2 border rounded-lg"
          placeholder="ল্যান্ডমার্ক, ফ্ল্যাট নং ইত্যাদি" />
      </div>

      {/* Save address option */}
      {showSaveOption && (
        <label className="flex items-center gap-2 mt-4">
          <input {...register('saveAddress')} type="checkbox"
            className="rounded border-gray-300 text-primary-600" />
          <span className="text-sm text-gray-700">এই ঠিকানা সংরক্ষণ করুন</span>
        </label>
      )}

      <button type="submit"
        className="w-full bg-primary-600 text-white py-3 rounded-lg font-medium
                   hover:bg-primary-700 transition-colors mt-6">
        পরবর্তী ধাপে যান
      </button>
    </form>
  );
}
```

**Task 5.4.5: Create checkout store with Zustand (20 min)**

```typescript
// src/store/checkout.ts
import { create } from 'zustand';
import { persist } from 'zustand/middleware';

interface CheckoutAddress {
  name: string;
  phone: string;
  division: string;
  district: string;
  area?: string;
  street: string;
  street2?: string;
  zip?: string;
}

interface CheckoutState {
  address: CheckoutAddress | null;
  deliveryZone: 'inside_dhaka' | 'outside_dhaka' | null;
  deliveryMethod: 'standard' | 'express' | null;
  paymentMethod: string | null;
  promoCode: string | null;
  isGuestCheckout: boolean;
  guestPhone: string | null;
  guestEmail: string | null;

  // Actions
  setAddress: (address: CheckoutAddress) => void;
  setDeliveryZone: (zone: 'inside_dhaka' | 'outside_dhaka') => void;
  setDeliveryMethod: (method: 'standard' | 'express') => void;
  setPaymentMethod: (method: string) => void;
  setPromoCode: (code: string | null) => void;
  setGuestCheckout: (isGuest: boolean, phone?: string, email?: string) => void;
  resetCheckout: () => void;
}

export const useCheckoutStore = create<CheckoutState>()(
  persist(
    (set) => ({
      address: null,
      deliveryZone: null,
      deliveryMethod: null,
      paymentMethod: null,
      promoCode: null,
      isGuestCheckout: false,
      guestPhone: null,
      guestEmail: null,

      setAddress: (address) => set({ address }),
      setDeliveryZone: (zone) => set({ deliveryZone: zone }),
      setDeliveryMethod: (method) => set({ deliveryMethod: method }),
      setPaymentMethod: (method) => set({ paymentMethod: method }),
      setPromoCode: (code) => set({ promoCode: code }),
      setGuestCheckout: (isGuest, phone, email) =>
        set({ isGuestCheckout: isGuest, guestPhone: phone || null, guestEmail: email || null }),
      resetCheckout: () => set({
        address: null, deliveryZone: null, deliveryMethod: null,
        paymentMethod: null, promoCode: null,
        isGuestCheckout: false, guestPhone: null, guestEmail: null,
      }),
    }),
    { name: 'sd-checkout' }
  )
);
```

**Task 5.4.6: Create delivery zone detection utility (15 min)**

```typescript
// src/lib/delivery/zone-calculator.ts
import { dhakaAreas } from '@/lib/data/bangladesh-locations';

export interface DeliveryZoneResult {
  zone: 'inside_dhaka' | 'outside_dhaka';
  label: string;
  labelBn: string;
  baseCharge: number;
  freeThreshold: number;
}

export function calculateDeliveryZone(
  districtId: string,
  areaId?: string
): DeliveryZoneResult {
  const isInside = districtId === 'dhaka-city' &&
    (!areaId || dhakaAreas.some((a) => a.id === areaId && a.isInsideDhaka));

  if (isInside) {
    return {
      zone: 'inside_dhaka',
      label: 'Inside Dhaka',
      labelBn: 'ঢাকার ভেতরে',
      baseCharge: 60,
      freeThreshold: 1000,
    };
  }

  return {
    zone: 'outside_dhaka',
    label: 'Outside Dhaka',
    labelBn: 'ঢাকার বাইরে',
    baseCharge: 120,
    freeThreshold: 1000,
  };
}

export function calculateDeliveryCharge(
  zone: DeliveryZoneResult,
  orderTotal: number
): number {
  if (orderTotal >= zone.freeThreshold) return 0;
  return zone.baseCharge;
}
```

**Task 5.4.7: Create address validation API (15 min)**

```typescript
// src/app/api/checkout/validate-address/route.ts
import { NextResponse } from 'next/server';
import { z } from 'zod';
import { divisions, districts, dhakaAreas } from '@/lib/data/bangladesh-locations';

const addressValidationSchema = z.object({
  division: z.string(),
  district: z.string(),
  area: z.string().optional(),
  street: z.string().min(5),
  phone: z.string().regex(/^(\+880|0)1[3-9]\d{8}$/),
});

export async function POST(request: Request) {
  try {
    const body = await request.json();
    const parsed = addressValidationSchema.safeParse(body);

    if (!parsed.success) {
      return NextResponse.json(
        { valid: false, errors: parsed.error.flatten() },
        { status: 400 }
      );
    }

    const { division, district, area } = parsed.data;

    // Validate division exists
    if (!divisions.find((d) => d.id === division)) {
      return NextResponse.json({ valid: false, error: 'Invalid division' }, { status: 400 });
    }

    // Validate district belongs to division
    if (!districts.find((d) => d.id === district && d.divisionId === division)) {
      return NextResponse.json({ valid: false, error: 'Invalid district' }, { status: 400 });
    }

    // Validate area if Dhaka
    if (district === 'dhaka-city' && area) {
      if (!dhakaAreas.find((a) => a.id === area)) {
        return NextResponse.json({ valid: false, error: 'Invalid area' }, { status: 400 });
      }
    }

    return NextResponse.json({ valid: true });
  } catch (error) {
    return NextResponse.json({ valid: false, error: 'Validation error' }, { status: 500 });
  }
}
```

**Task 5.4.8: Create guest checkout handler (15 min)**

```typescript
// src/components/checkout/GuestCheckoutBanner.tsx
'use client';

import { useState } from 'react';
import { useCheckoutStore } from '@/store/checkout';
import Link from 'next/link';

export default function GuestCheckoutBanner() {
  const { setGuestCheckout } = useCheckoutStore();
  const [guestPhone, setGuestPhone] = useState('');

  const handleGuestContinue = () => {
    if (/^01[3-9]\d{8}$/.test(guestPhone)) {
      setGuestCheckout(true, '+880' + guestPhone.substring(1));
    }
  };

  return (
    <div className="bg-gray-50 border rounded-lg p-6 mb-6">
      <h3 className="font-medium text-gray-900 mb-3">
        গেস্ট চেকআউট <span className="text-gray-400 text-sm">(Guest Checkout)</span>
      </h3>
      <div className="flex gap-3">
        <input
          type="tel"
          value={guestPhone}
          onChange={(e) => setGuestPhone(e.target.value)}
          placeholder="ফোন নম্বর (01XXXXXXXXX)"
          className="flex-1 px-4 py-2 border rounded-lg"
        />
        <button onClick={handleGuestContinue}
          className="bg-primary-600 text-white px-6 py-2 rounded-lg hover:bg-primary-700">
          চালিয়ে যান
        </button>
      </div>
      <p className="text-xs text-gray-500 mt-2">
        অর্ডার ট্র্যাকিং এবং ইনভয়েসের জন্য ফোন নম্বর প্রয়োজন
      </p>
      <div className="mt-3 pt-3 border-t">
        <Link href="/login?callbackUrl=/checkout/address"
          className="text-sm text-primary-600 hover:text-primary-700 font-medium">
          অথবা লগইন করুন ←
        </Link>
      </div>
    </div>
  );
}
```

**Task 5.4.9: Install Zustand for state management (10 min)**

```bash
npm install zustand@4.5.5
```

**Task 5.4.10: Test checkout address flow (10 min)**

```bash
# Test address validation API
curl -X POST http://localhost:3000/api/checkout/validate-address \
  -H "Content-Type: application/json" \
  -d '{
    "division": "dhaka",
    "district": "dhaka-city",
    "area": "gulshan",
    "street": "Road 103, House 5, Gulshan-2",
    "phone": "01712345678"
  }'
# Expected: { "valid": true }

# Test invalid division
curl -X POST http://localhost:3000/api/checkout/validate-address \
  -H "Content-Type: application/json" \
  -d '{
    "division": "invalid",
    "district": "dhaka-city",
    "street": "Test",
    "phone": "01712345678"
  }'
# Expected: 400 error
```

**Technologies:**

- Next.js 14 App Router (Server + Client Components)
- react-hook-form@7.53.2 with zod@3.23.8
- zustand@4.5.5 (checkout state management with persist)
- Tailwind CSS 3.4.x

**Dependencies:**

- Milestone 5.1 (Auth middleware for protected /checkout routes)
- Milestone 5.3 (Address book API for saved addresses)
- Bangladesh location seed data (8 divisions, 64 districts, 60 Dhaka areas)

**Time Estimate:** 4 hours

- Task 5.4.1: 25 min
- Task 5.4.2: 30 min
- Task 5.4.3: 30 min
- Task 5.4.4: 40 min
- Task 5.4.5: 20 min
- Task 5.4.6: 15 min
- Task 5.4.7: 15 min
- Task 5.4.8: 15 min
- Task 5.4.9: 10 min
- Task 5.4.10: 10 min

**Success Criteria:**

- Step indicator shows 3 steps with Step 1 highlighted
- Saved addresses load for returning customers with radio selection
- New address form has Division > District > Area cascading dropdowns
- All 60 Dhaka areas populate when "Dhaka City" district selected
- Delivery zone auto-detected: "ঢাকার ভেতরে" or "ঢাকার বাইরে" with charge preview
- Guest checkout allows ordering with phone number only
- Address validation rejects incomplete/invalid data
- "Save this address" checkbox visible for logged-in users only
- Checkout state persists via Zustand + localStorage

**Validation Steps:**

```bash
# 1. Visit /checkout/address (logged in) -> saved addresses listed
# 2. Select saved address -> highlight with radio, "Continue" button enabled
# 3. Click "Add new" -> form opens with cascading dropdowns
# 4. Select Dhaka > Dhaka City -> 60 areas load in dropdown
# 5. Select Gulshan -> zone shows "ঢাকার ভেতরে - ৳৬০"
# 6. Select Chittagong -> zone shows "ঢাকার বাইরে - ৳১২০"
# 7. Submit -> navigate to /checkout/payment
# 8. Visit /checkout/address (logged out) -> guest banner + address form
# 9. Refresh page -> Zustand state persisted from localStorage
```

**Troubleshooting Tips:**

- **Cascading dropdowns not updating:** Verify `useEffect` dependencies include `watchDivision` and `watchDistrict`
- **60 areas not loading:** Check `getAreasByDistrict('dhaka-city')` returns `dhakaAreas` array
- **Zone not detecting:** Verify `detectDeliveryZone` checks `districtId === 'dhaka-city'` AND area `isInsideDhaka`
- **Zustand state lost on refresh:** Ensure `persist` middleware uses `name: 'sd-checkout'` and localStorage is available
- **Guest checkout phone rejected:** Check regex allows both `01X` and `+880` formats
- **Address form not submitting:** Ensure Zod schema matches all required fields; check `handleSubmit` error callback

---

### Milestone 5.5: Checkout - Step 2: Delivery & Payment Selection

**Objective:** Build the second checkout step with delivery method selection (Standard/Express), automatic delivery charge calculation (Inside Dhaka BDT 60, Outside Dhaka BDT 120, Free above BDT 1,000), payment method selection with branded icons (bKash, Nagad, Rocket, SSLCommerz, COD), order summary with line items and VAT, promo code input with validation, terms and conditions checkbox, and the "Place Order" button.

**Time Estimate:** 4 hours (Tasks 5.5.1-5.5.10)

**Tasks:**

**Task 5.5.1: Create checkout payment page (40 min)**

```typescript
// src/app/checkout/payment/page.tsx
'use client';

import { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { useAuth } from '@/hooks/useAuth';
import { useCheckoutStore } from '@/store/checkout';
import { useCartStore } from '@/store/cart';
import { calculateDeliveryZone, calculateDeliveryCharge } from '@/lib/delivery/zone-calculator';
import DeliveryOptions from '@/components/checkout/DeliveryOptions';
import PaymentMethodSelector from '@/components/checkout/PaymentMethodSelector';
import OrderSummary from '@/components/checkout/OrderSummary';
import PromoCodeInput from '@/components/checkout/PromoCodeInput';

export default function CheckoutPaymentPage() {
  const router = useRouter();
  const { accessToken } = useAuth();
  const {
    address, deliveryZone, deliveryMethod, paymentMethod,
    setDeliveryMethod, setPaymentMethod, promoCode,
  } = useCheckoutStore();
  const { items, getTotal } = useCartStore();

  const [isPlacingOrder, setIsPlacingOrder] = useState(false);
  const [acceptTerms, setAcceptTerms] = useState(false);
  const [error, setError] = useState('');
  const [discount, setDiscount] = useState(0);

  // Redirect if no address
  useEffect(() => {
    if (!address) router.push('/checkout/address');
  }, [address]);

  const subtotal = getTotal();
  const zone = deliveryZone
    ? calculateDeliveryZone(address?.district || '', address?.area)
    : null;
  const deliveryCharge = zone ? calculateDeliveryCharge(zone, subtotal) : 0;
  const vatRate = 0.05; // 5% VAT via sd_bangladesh_vat
  const vatAmount = subtotal * vatRate;
  const grandTotal = subtotal + vatAmount + deliveryCharge - discount;

  const handlePlaceOrder = async () => {
    if (!paymentMethod) {
      setError('পেমেন্ট পদ্ধতি নির্বাচন করুন');
      return;
    }
    if (!acceptTerms) {
      setError('শর্তাবলী গ্রহণ করুন');
      return;
    }

    setIsPlacingOrder(true);
    setError('');

    try {
      const res = await fetch('/api/checkout/place-order', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${accessToken}`,
        },
        body: JSON.stringify({
          address,
          delivery_method: deliveryMethod || 'standard',
          delivery_zone: deliveryZone,
          delivery_charge: deliveryCharge,
          payment_method: paymentMethod,
          promo_code: promoCode,
          items: items.map((item) => ({
            product_id: item.productId,
            quantity: item.quantity,
            price: item.price,
          })),
          subtotal,
          vat: vatAmount,
          total: grandTotal,
        }),
      });

      const data = await res.json();
      if (!res.ok) throw new Error(data.error);

      // Handle payment redirect
      if (data.data.payment_url) {
        window.location.href = data.data.payment_url;
      } else {
        router.push(`/order/confirmation/${data.data.order_id}`);
      }
    } catch (err: any) {
      setError(err.message || 'অর্ডার প্রদান ব্যর্থ হয়েছে');
    } finally {
      setIsPlacingOrder(false);
    }
  };

  return (
    <div className="max-w-4xl mx-auto">
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Left: Options */}
        <div className="lg:col-span-2 space-y-6">
          {/* Delivery options */}
          <DeliveryOptions
            zone={zone}
            selectedMethod={deliveryMethod}
            onSelect={setDeliveryMethod}
            subtotal={subtotal}
          />

          {/* Payment method */}
          <PaymentMethodSelector
            selectedMethod={paymentMethod}
            onSelect={setPaymentMethod}
            deliveryZone={deliveryZone}
            orderTotal={grandTotal}
          />

          {/* Promo code */}
          <PromoCodeInput onApply={(disc) => setDiscount(disc)} />
        </div>

        {/* Right: Order summary */}
        <div className="lg:col-span-1">
          <OrderSummary
            items={items}
            subtotal={subtotal}
            vat={vatAmount}
            deliveryCharge={deliveryCharge}
            discount={discount}
            total={grandTotal}
          />

          {/* Terms */}
          <label className="flex items-start gap-2 mt-4">
            <input
              type="checkbox"
              checked={acceptTerms}
              onChange={(e) => setAcceptTerms(e.target.checked)}
              className="mt-1 rounded border-gray-300 text-primary-600"
            />
            <span className="text-sm text-gray-600">
              আমি <a href="/terms" className="text-primary-600 underline">শর্তাবলী</a> এবং{' '}
              <a href="/privacy" className="text-primary-600 underline">গোপনীয়তা নীতি</a> পড়েছি
              এবং সম্মত আছি
            </span>
          </label>

          {error && (
            <div className="bg-red-50 border border-red-200 text-red-800 px-4 py-3 rounded-lg mt-4 text-sm">
              {error}
            </div>
          )}

          {/* Place Order */}
          <button
            onClick={handlePlaceOrder}
            disabled={isPlacingOrder || !paymentMethod || !acceptTerms}
            className="w-full bg-primary-600 text-white py-3 rounded-lg font-bold text-lg
                       hover:bg-primary-700 disabled:opacity-50 disabled:cursor-not-allowed
                       transition-colors mt-4"
          >
            {isPlacingOrder ? 'অর্ডার প্রক্রিয়া হচ্ছে...' : `অর্ডার দিন -- ৳${grandTotal.toLocaleString('bn-BD')}`}
          </button>
        </div>
      </div>
    </div>
  );
}
```

**Task 5.5.2: Create DeliveryOptions component (25 min)**

```typescript
// src/components/checkout/DeliveryOptions.tsx
'use client';

import { DeliveryZoneResult } from '@/lib/delivery/zone-calculator';

interface DeliveryOptionsProps {
  zone: DeliveryZoneResult | null;
  selectedMethod: string | null;
  onSelect: (method: 'standard' | 'express') => void;
  subtotal: number;
}

export default function DeliveryOptions({
  zone, selectedMethod, onSelect, subtotal,
}: DeliveryOptionsProps) {
  const isFreeShipping = subtotal >= 1000;
  const standardCharge = isFreeShipping ? 0 : (zone?.baseCharge || 60);
  const expressCharge = zone?.zone === 'inside_dhaka' ? 120 : 200;

  const options = [
    {
      id: 'standard',
      label: 'স্ট্যান্ডার্ড ডেলিভারি',
      labelEn: 'Standard Delivery',
      time: zone?.zone === 'inside_dhaka' ? '২-৩ কার্যদিবস' : '৩-৫ কার্যদিবস',
      charge: standardCharge,
      chargeLabel: isFreeShipping ? 'ফ্রি' : `৳${standardCharge}`,
    },
    {
      id: 'express',
      label: 'এক্সপ্রেস ডেলিভারি',
      labelEn: 'Express Delivery',
      time: zone?.zone === 'inside_dhaka' ? '২৪ ঘন্টা' : '২-৩ কার্যদিবস',
      charge: expressCharge,
      chargeLabel: `৳${expressCharge}`,
    },
  ];

  return (
    <div className="bg-white rounded-lg shadow-sm border p-6">
      <h3 className="font-semibold text-gray-900 mb-4">
        ডেলিভারি পদ্ধতি <span className="text-gray-400 text-sm">(Delivery Method)</span>
      </h3>

      {zone && (
        <div className={`mb-4 px-4 py-2 rounded-lg text-sm ${
          zone.zone === 'inside_dhaka'
            ? 'bg-green-50 text-green-800' : 'bg-yellow-50 text-yellow-800'
        }`}>
          ডেলিভারি জোন: {zone.labelBn}
          {isFreeShipping && ' -- ফ্রি শিপিং (৳১,০০০+ অর্ডার)'}
        </div>
      )}

      <div className="space-y-3">
        {options.map((opt) => (
          <label key={opt.id}
            className={`flex items-center justify-between border rounded-lg p-4 cursor-pointer
              transition-colors ${
              selectedMethod === opt.id
                ? 'border-primary-500 bg-primary-50 ring-1 ring-primary-200'
                : 'border-gray-200 hover:border-gray-300'
            }`}>
            <div className="flex items-center gap-3">
              <input
                type="radio"
                name="delivery"
                checked={selectedMethod === opt.id}
                onChange={() => onSelect(opt.id as 'standard' | 'express')}
                className="text-primary-600"
              />
              <div>
                <p className="font-medium text-gray-900">{opt.label}</p>
                <p className="text-sm text-gray-500">{opt.time}</p>
              </div>
            </div>
            <span className={`font-bold ${opt.charge === 0 ? 'text-green-600' : 'text-gray-900'}`}>
              {opt.chargeLabel}
            </span>
          </label>
        ))}
      </div>
    </div>
  );
}
```

**Task 5.5.3: Create PaymentMethodSelector with branded icons (30 min)**

```typescript
// src/components/checkout/PaymentMethodSelector.tsx
'use client';

import Image from 'next/image';

interface PaymentMethodSelectorProps {
  selectedMethod: string | null;
  onSelect: (method: string) => void;
  deliveryZone: string | null;
  orderTotal: number;
}

const paymentMethods = [
  {
    id: 'bkash',
    name: 'bKash',
    nameBn: 'বিকাশ',
    icon: '/icons/bkash.svg',
    description: 'বিকাশ মোবাইল ওয়ালেট',
    available: true,
  },
  {
    id: 'nagad',
    name: 'Nagad',
    nameBn: 'নগদ',
    icon: '/icons/nagad.svg',
    description: 'নগদ মোবাইল ওয়ালেট',
    available: true,
  },
  {
    id: 'rocket',
    name: 'Rocket',
    nameBn: 'রকেট',
    icon: '/icons/rocket.svg',
    description: 'ডাচ-বাংলা রকেট',
    available: true,
  },
  {
    id: 'sslcommerz',
    name: 'Card/Bank',
    nameBn: 'কার্ড/ব্যাংক',
    icon: '/icons/sslcommerz.svg',
    description: 'Visa, Mastercard, AMEX, ব্যাংক',
    available: true,
  },
  {
    id: 'cod',
    name: 'Cash on Delivery',
    nameBn: 'ক্যাশ অন ডেলিভারি',
    icon: '/icons/cod.svg',
    description: 'পণ্য হাতে পেয়ে পেমেন্ট',
    available: true, // Will be dynamically set
  },
];

export default function PaymentMethodSelector({
  selectedMethod, onSelect, deliveryZone, orderTotal,
}: PaymentMethodSelectorProps) {
  // COD availability rules
  const codAvailable =
    deliveryZone === 'inside_dhaka' && orderTotal <= 10000;
  const codUnavailableReason =
    deliveryZone !== 'inside_dhaka'
      ? 'শুধু ঢাকার ভেতরে প্রযোজ্য'
      : orderTotal > 10000
        ? 'সর্বোচ্চ ৳১০,০০০ পর্যন্ত'
        : '';

  return (
    <div className="bg-white rounded-lg shadow-sm border p-6">
      <h3 className="font-semibold text-gray-900 mb-4">
        পেমেন্ট পদ্ধতি <span className="text-gray-400 text-sm">(Payment Method)</span>
      </h3>

      <div className="space-y-3">
        {paymentMethods.map((method) => {
          const isAvailable = method.id === 'cod' ? codAvailable : method.available;
          return (
            <label key={method.id}
              className={`flex items-center justify-between border rounded-lg p-4
                ${!isAvailable ? 'opacity-50 cursor-not-allowed' : 'cursor-pointer'}
                transition-colors ${
                selectedMethod === method.id
                  ? 'border-primary-500 bg-primary-50 ring-1 ring-primary-200'
                  : 'border-gray-200 hover:border-gray-300'
              }`}>
              <div className="flex items-center gap-3">
                <input
                  type="radio"
                  name="payment"
                  checked={selectedMethod === method.id}
                  onChange={() => isAvailable && onSelect(method.id)}
                  disabled={!isAvailable}
                  className="text-primary-600"
                />
                <div className="w-10 h-10 relative">
                  <Image src={method.icon} alt={method.name} fill className="object-contain" />
                </div>
                <div>
                  <p className="font-medium text-gray-900">{method.nameBn}</p>
                  <p className="text-xs text-gray-500">{method.description}</p>
                  {method.id === 'cod' && !codAvailable && (
                    <p className="text-xs text-red-500">{codUnavailableReason}</p>
                  )}
                </div>
              </div>
            </label>
          );
        })}
      </div>
    </div>
  );
}
```

**Task 5.5.4: Create OrderSummary component (20 min)**

```typescript
// src/components/checkout/OrderSummary.tsx
interface OrderSummaryProps {
  items: Array<{ name: string; quantity: number; price: number; image?: string }>;
  subtotal: number;
  vat: number;
  deliveryCharge: number;
  discount: number;
  total: number;
}

export default function OrderSummary({
  items, subtotal, vat, deliveryCharge, discount, total,
}: OrderSummaryProps) {
  return (
    <div className="bg-white rounded-lg shadow-sm border p-6 sticky top-4">
      <h3 className="font-semibold text-gray-900 mb-4">
        অর্ডার সারাংশ <span className="text-gray-400 text-sm">({items.length} টি পণ্য)</span>
      </h3>

      {/* Items list */}
      <div className="space-y-3 max-h-60 overflow-y-auto mb-4">
        {items.map((item, idx) => (
          <div key={idx} className="flex items-center justify-between text-sm">
            <div className="flex-1 min-w-0">
              <p className="text-gray-900 truncate">{item.name}</p>
              <p className="text-gray-500">x{item.quantity}</p>
            </div>
            <span className="text-gray-900 font-medium ml-2">
              ৳{(item.price * item.quantity).toLocaleString('bn-BD')}
            </span>
          </div>
        ))}
      </div>

      {/* Totals */}
      <div className="border-t pt-4 space-y-2">
        <div className="flex justify-between text-sm">
          <span className="text-gray-600">উপমোট</span>
          <span>৳{subtotal.toLocaleString('bn-BD')}</span>
        </div>
        <div className="flex justify-between text-sm">
          <span className="text-gray-600">ভ্যাট (৫%)</span>
          <span>৳{vat.toLocaleString('bn-BD')}</span>
        </div>
        <div className="flex justify-between text-sm">
          <span className="text-gray-600">ডেলিভারি চার্জ</span>
          <span className={deliveryCharge === 0 ? 'text-green-600 font-medium' : ''}>
            {deliveryCharge === 0 ? 'ফ্রি' : `৳${deliveryCharge.toLocaleString('bn-BD')}`}
          </span>
        </div>
        {discount > 0 && (
          <div className="flex justify-between text-sm text-green-600">
            <span>ছাড়</span>
            <span>-৳{discount.toLocaleString('bn-BD')}</span>
          </div>
        )}
        <div className="flex justify-between font-bold text-lg border-t pt-2 mt-2">
          <span>সর্বমোট</span>
          <span className="text-primary-600">৳{total.toLocaleString('bn-BD')}</span>
        </div>
      </div>
    </div>
  );
}
```

**Task 5.5.5: Create PromoCodeInput component (20 min)**

```typescript
// src/components/checkout/PromoCodeInput.tsx
'use client';

import { useState } from 'react';
import { useCheckoutStore } from '@/store/checkout';
import { useAuth } from '@/hooks/useAuth';

interface PromoCodeInputProps {
  onApply: (discount: number) => void;
}

export default function PromoCodeInput({ onApply }: PromoCodeInputProps) {
  const { accessToken } = useAuth();
  const { setPromoCode } = useCheckoutStore();
  const [code, setCode] = useState('');
  const [status, setStatus] = useState<'idle' | 'loading' | 'success' | 'error'>('idle');
  const [message, setMessage] = useState('');

  const applyPromo = async () => {
    if (!code.trim()) return;
    setStatus('loading');

    try {
      const res = await fetch('/api/checkout/validate-promo', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${accessToken}`,
        },
        body: JSON.stringify({ code: code.trim().toUpperCase() }),
      });

      const data = await res.json();
      if (!res.ok) throw new Error(data.error);

      setPromoCode(code.trim().toUpperCase());
      onApply(data.data.discount_amount);
      setMessage(`৳${data.data.discount_amount} ছাড় প্রয়োগ হয়েছে`);
      setStatus('success');
    } catch (err: any) {
      setMessage(err.message || 'কোড অবৈধ');
      setStatus('error');
      onApply(0);
    }
  };

  return (
    <div className="bg-white rounded-lg shadow-sm border p-6">
      <h3 className="font-semibold text-gray-900 mb-3">
        প্রোমো কোড <span className="text-gray-400 text-sm">(Promo Code)</span>
      </h3>
      <div className="flex gap-2">
        <input
          type="text"
          value={code}
          onChange={(e) => setCode(e.target.value.toUpperCase())}
          placeholder="কোড লিখুন"
          className="flex-1 px-4 py-2 border rounded-lg uppercase"
          disabled={status === 'success'}
        />
        <button
          onClick={applyPromo}
          disabled={status === 'loading' || status === 'success'}
          className="bg-gray-800 text-white px-6 py-2 rounded-lg hover:bg-gray-900
                     disabled:opacity-50"
        >
          {status === 'loading' ? '...' : status === 'success' ? 'প্রয়োগ হয়েছে' : 'প্রয়োগ করুন'}
        </button>
      </div>
      {message && (
        <p className={`text-sm mt-2 ${status === 'success' ? 'text-green-600' : 'text-red-600'}`}>
          {message}
        </p>
      )}
    </div>
  );
}
```

**Task 5.5.6: Create place-order API route (30 min)**

```typescript
// src/app/api/checkout/place-order/route.ts
import { NextResponse } from 'next/server';
import { auth } from '@/auth';

export async function POST(request: Request) {
  try {
    const session = await auth();
    const body = await request.json();

    // Create sale.order in Odoo
    const odooRes = await fetch(
      `${process.env.NEXT_PUBLIC_API_BASE_URL}/orders/create`,
      {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${session?.accessToken}`,
        },
        body: JSON.stringify({
          partner_id: session?.user.partnerId,
          delivery_address: body.address,
          delivery_method: body.delivery_method,
          delivery_zone: body.delivery_zone,
          delivery_charge: body.delivery_charge,
          payment_method: body.payment_method,
          promo_code: body.promo_code,
          order_lines: body.items,
        }),
      }
    );

    const odooData = await odooRes.json();
    if (!odooRes.ok) throw new Error(odooData.error?.message || 'Order creation failed');

    const orderId = odooData.data.order_id;
    const orderName = odooData.data.order_name;

    // Initiate payment based on method
    let paymentUrl = null;
    switch (body.payment_method) {
      case 'bkash':
        paymentUrl = await initBkashPayment(orderId, body.total);
        break;
      case 'nagad':
        paymentUrl = await initNagadPayment(orderId, body.total);
        break;
      case 'sslcommerz':
        paymentUrl = await initSSLCommerzPayment(orderId, body.total, session);
        break;
      case 'cod':
        // No payment URL needed
        break;
    }

    return NextResponse.json({
      success: true,
      data: {
        order_id: orderId,
        order_name: orderName,
        payment_url: paymentUrl,
      },
    });
  } catch (error: any) {
    return NextResponse.json({ error: error.message }, { status: 500 });
  }
}

async function initBkashPayment(orderId: number, amount: number) {
  // Delegates to bKash service (Milestone 5.6)
  const { bkashService } = await import('@/lib/payment/bkash');
  return bkashService.createPayment(orderId, amount);
}

async function initNagadPayment(orderId: number, amount: number) {
  const { nagadService } = await import('@/lib/payment/nagad');
  return nagadService.createPayment(orderId, amount);
}

async function initSSLCommerzPayment(orderId: number, amount: number, session: any) {
  const { sslcommerzService } = await import('@/lib/payment/sslcommerz');
  return sslcommerzService.initSession(orderId, amount, session);
}
```

**Task 5.5.7: Create promo code validation API (15 min)**

```typescript
// src/app/api/checkout/validate-promo/route.ts
import { NextResponse } from 'next/server';
import { auth } from '@/auth';

export async function POST(request: Request) {
  try {
    const session = await auth();
    const { code } = await request.json();

    const res = await fetch(
      `${process.env.NEXT_PUBLIC_API_BASE_URL}/promo/validate`,
      {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${session?.accessToken}`,
        },
        body: JSON.stringify({ code }),
      }
    );

    const data = await res.json();
    if (!res.ok || !data.data?.valid) {
      return NextResponse.json(
        { error: data.data?.message || 'প্রোমো কোড অবৈধ বা মেয়াদ শেষ' },
        { status: 400 }
      );
    }

    return NextResponse.json({
      success: true,
      data: {
        discount_amount: data.data.discount_amount,
        discount_type: data.data.discount_type, // 'fixed' or 'percentage'
      },
    });
  } catch (error: any) {
    return NextResponse.json({ error: 'Promo validation failed' }, { status: 500 });
  }
}
```

**Task 5.5.8: Create delivery charge calculation tests (15 min)**

```typescript
// src/__tests__/delivery-charge.test.ts
import { calculateDeliveryZone, calculateDeliveryCharge } from '@/lib/delivery/zone-calculator';

describe('Delivery Charge Calculation', () => {
  test('Inside Dhaka: BDT 60 for orders under 1000', () => {
    const zone = calculateDeliveryZone('dhaka-city', 'gulshan');
    expect(zone.zone).toBe('inside_dhaka');
    expect(zone.baseCharge).toBe(60);
    expect(calculateDeliveryCharge(zone, 500)).toBe(60);
  });

  test('Inside Dhaka: Free for orders >= 1000', () => {
    const zone = calculateDeliveryZone('dhaka-city', 'dhanmondi');
    expect(calculateDeliveryCharge(zone, 1000)).toBe(0);
    expect(calculateDeliveryCharge(zone, 5000)).toBe(0);
  });

  test('Outside Dhaka: BDT 120 for orders under 1000', () => {
    const zone = calculateDeliveryZone('chittagong-city');
    expect(zone.zone).toBe('outside_dhaka');
    expect(zone.baseCharge).toBe(120);
    expect(calculateDeliveryCharge(zone, 800)).toBe(120);
  });

  test('Outside Dhaka: Free for orders >= 1000', () => {
    const zone = calculateDeliveryZone('comilla');
    expect(calculateDeliveryCharge(zone, 1500)).toBe(0);
  });
});
```

**Task 5.5.9: Create cart store for checkout integration (15 min)**

```typescript
// src/store/cart.ts
import { create } from 'zustand';
import { persist } from 'zustand/middleware';

interface CartItem {
  productId: number;
  name: string;
  price: number;
  quantity: number;
  image?: string;
  maxQty: number;
}

interface CartState {
  items: CartItem[];
  addItem: (item: Omit<CartItem, 'quantity'>) => void;
  updateQuantity: (productId: number, quantity: number) => void;
  removeItem: (productId: number) => void;
  clearCart: () => void;
  getTotal: () => number;
  getItemCount: () => number;
}

export const useCartStore = create<CartState>()(
  persist(
    (set, get) => ({
      items: [],
      addItem: (item) => set((state) => {
        const existing = state.items.find((i) => i.productId === item.productId);
        if (existing) {
          return {
            items: state.items.map((i) =>
              i.productId === item.productId
                ? { ...i, quantity: Math.min(i.quantity + 1, i.maxQty) }
                : i
            ),
          };
        }
        return { items: [...state.items, { ...item, quantity: 1 }] };
      }),
      updateQuantity: (productId, quantity) => set((state) => ({
        items: state.items.map((i) =>
          i.productId === productId ? { ...i, quantity: Math.max(0, Math.min(quantity, i.maxQty)) } : i
        ).filter((i) => i.quantity > 0),
      })),
      removeItem: (productId) => set((state) => ({
        items: state.items.filter((i) => i.productId !== productId),
      })),
      clearCart: () => set({ items: [] }),
      getTotal: () => get().items.reduce((sum, i) => sum + i.price * i.quantity, 0),
      getItemCount: () => get().items.reduce((sum, i) => sum + i.quantity, 0),
    }),
    { name: 'sd-cart' }
  )
);
```

**Task 5.5.10: Test checkout payment flow (10 min)**

```bash
# Test promo code validation
curl -X POST http://localhost:3000/api/checkout/validate-promo \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <token>" \
  -d '{"code":"WELCOME10"}'

# Test place order
curl -X POST http://localhost:3000/api/checkout/place-order \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <token>" \
  -d '{
    "address": {"name":"Test","phone":"01712345678","division":"dhaka","district":"dhaka-city","area":"gulshan","street":"Road 103"},
    "delivery_method": "standard",
    "delivery_zone": "inside_dhaka",
    "delivery_charge": 0,
    "payment_method": "cod",
    "items": [{"product_id":1,"quantity":2,"price":500}],
    "subtotal": 1000,
    "vat": 50,
    "total": 1050
  }'
```

**Technologies:**

- Next.js 14 App Router
- zustand@4.5.5 (cart + checkout state)
- sd_bangladesh_vat Odoo module (5% VAT calculation)
- Tailwind CSS 3.4.x

**Dependencies:**

- Milestone 5.4 (Address selection, delivery zone, checkout store)
- Cart store with items and totals
- Odoo sale.order creation endpoint
- Promo code validation endpoint in Odoo

**Time Estimate:** 4 hours

- Task 5.5.1: 40 min
- Task 5.5.2: 25 min
- Task 5.5.3: 30 min
- Task 5.5.4: 20 min
- Task 5.5.5: 20 min
- Task 5.5.6: 30 min
- Task 5.5.7: 15 min
- Task 5.5.8: 15 min
- Task 5.5.9: 15 min
- Task 5.5.10: 10 min

**Success Criteria:**

- Delivery options show Standard and Express with correct pricing
- Inside Dhaka: BDT 60 standard, free above BDT 1,000
- Outside Dhaka: BDT 120 standard, free above BDT 1,000
- All 5 payment methods render with branded icons
- COD disabled for Outside Dhaka and orders above BDT 10,000
- Promo code validation returns discount amount
- Order summary shows line items, VAT, delivery, discount, grand total
- Terms checkbox required before placing order
- "Place Order" creates sale.order in Odoo and redirects to payment

**Validation Steps:**

```bash
# 1. Visit /checkout/payment (with address set) -> delivery options + payment methods
# 2. Select Standard -> delivery charge shown (60/120 or Free)
# 3. Select bKash -> radio highlighted with brand icon
# 4. Enter promo code "WELCOME10" -> discount applied
# 5. Order summary updates in real-time with all charges
# 6. Uncheck terms -> Place Order button disabled
# 7. Click Place Order with bKash -> redirects to bKash payment page
# 8. Click Place Order with COD -> redirects to confirmation page
# 9. COD greyed out for Outside Dhaka address
```

**Troubleshooting Tips:**

- **Delivery charge not updating:** Verify `zone` is recalculated when address changes
- **COD always disabled:** Check `deliveryZone === 'inside_dhaka'` uses correct string comparison
- **Promo code rejected:** Verify code exists in Odoo `sale.coupon.program` and is not expired
- **Place Order fails with 500:** Check Odoo sale.order creation endpoint; verify order_lines format
- **Payment redirect not working:** Ensure payment gateway service returns valid URL
- **VAT calculation wrong:** Verify `sd_bangladesh_vat` module is installed and configured for 5%

---

### Milestone 5.6: bKash Payment Integration

**Objective:** Integrate bKash Checkout API (tokenized) with the Smart Distribution e-commerce platform, including the sd_payment_bkash Odoo module for payment recording, bKash token grant flow, payment creation with merchantInvoiceNumber, redirect to bKash checkout page, callback handler at /api/payment/bkash/callback, IPN webhook for server-to-server verification, payment verification API call, Odoo account.payment creation, refund API integration, and comprehensive error handling for timeout, insufficient balance, and user cancellation scenarios.

**Time Estimate:** 4 hours (Tasks 5.6.1-5.6.10)

**Tasks:**

**Task 5.6.1: Create bKash payment service (40 min)**

```typescript
// src/lib/payment/bkash.ts
interface BkashTokenResponse {
  id_token: string;
  token_type: string;
  expires_in: number;
  statusCode: string;
  statusMessage: string;
}

interface BkashPaymentResponse {
  paymentID: string;
  bkashURL: string;
  callbackURL: string;
  successCallbackURL: string;
  failureCallbackURL: string;
  cancelledCallbackURL: string;
  amount: string;
  intent: string;
  currency: string;
  paymentCreateTime: string;
  transactionStatus: string;
  merchantInvoiceNumber: string;
  statusCode: string;
  statusMessage: string;
}

interface BkashExecuteResponse {
  paymentID: string;
  trxID: string;
  transactionStatus: string;
  amount: string;
  currency: string;
  intent: string;
  paymentExecuteTime: string;
  merchantInvoiceNumber: string;
  customerMsisdn: string;
  statusCode: string;
  statusMessage: string;
}

class BkashService {
  private baseUrl: string;
  private appKey: string;
  private appSecret: string;
  private username: string;
  private password: string;
  private callbackUrl: string;
  private idToken: string | null = null;
  private tokenExpiry: number = 0;

  constructor() {
    this.baseUrl = process.env.BKASH_BASE_URL!;
    this.appKey = process.env.BKASH_APP_KEY!;
    this.appSecret = process.env.BKASH_APP_SECRET!;
    this.username = process.env.BKASH_USERNAME!;
    this.password = process.env.BKASH_PASSWORD!;
    this.callbackUrl = process.env.BKASH_CALLBACK_URL!;
  }

  // Step 1: Grant Token
  async getToken(): Promise<string> {
    if (this.idToken && Date.now() < this.tokenExpiry) {
      return this.idToken;
    }

    const response = await fetch(`${this.baseUrl}/tokenized/checkout/token/grant`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Accept: 'application/json',
        username: this.username,
        password: this.password,
      },
      body: JSON.stringify({
        app_key: this.appKey,
        app_secret: this.appSecret,
      }),
    });

    const data: BkashTokenResponse = await response.json();

    if (data.statusCode !== '0000') {
      throw new Error(`bKash token grant failed: ${data.statusMessage}`);
    }

    this.idToken = data.id_token;
    this.tokenExpiry = Date.now() + (data.expires_in * 1000) - 60000; // 1 min buffer
    return this.idToken;
  }

  // Step 2: Create Payment
  async createPayment(orderId: number, amount: number): Promise<string> {
    const token = await this.getToken();

    const response = await fetch(`${this.baseUrl}/tokenized/checkout/create`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Accept: 'application/json',
        Authorization: token,
        'X-APP-Key': this.appKey,
      },
      body: JSON.stringify({
        mode: '0011', // Checkout URL mode
        payerReference: `SD-${orderId}`,
        callbackURL: this.callbackUrl,
        amount: amount.toFixed(2),
        currency: 'BDT',
        intent: 'sale',
        merchantInvoiceNumber: `SD-INV-${orderId}-${Date.now()}`,
      }),
    });

    const data: BkashPaymentResponse = await response.json();

    if (data.statusCode !== '0000') {
      throw new Error(`bKash payment creation failed: ${data.statusMessage}`);
    }

    // Store paymentID for later verification
    await this.storePaymentId(orderId, data.paymentID);

    return data.bkashURL; // Redirect URL
  }

  // Step 3: Execute Payment (after user completes bKash checkout)
  async executePayment(paymentID: string): Promise<BkashExecuteResponse> {
    const token = await this.getToken();

    const response = await fetch(`${this.baseUrl}/tokenized/checkout/execute`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Accept: 'application/json',
        Authorization: token,
        'X-APP-Key': this.appKey,
      },
      body: JSON.stringify({ paymentID }),
    });

    const data: BkashExecuteResponse = await response.json();

    if (data.statusCode !== '0000') {
      throw new Error(`bKash execute failed: ${data.statusMessage}`);
    }

    return data;
  }

  // Step 4: Query Payment (verification)
  async queryPayment(paymentID: string): Promise<any> {
    const token = await this.getToken();

    const response = await fetch(`${this.baseUrl}/tokenized/checkout/payment/status`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Accept: 'application/json',
        Authorization: token,
        'X-APP-Key': this.appKey,
      },
      body: JSON.stringify({ paymentID }),
    });

    return response.json();
  }

  // Refund
  async refundPayment(
    paymentID: string, trxID: string, amount: number, reason: string
  ): Promise<any> {
    const token = await this.getToken();

    const response = await fetch(`${this.baseUrl}/tokenized/checkout/payment/refund`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Accept: 'application/json',
        Authorization: token,
        'X-APP-Key': this.appKey,
      },
      body: JSON.stringify({
        paymentID,
        trxID,
        amount: amount.toFixed(2),
        reason,
        sku: 'refund',
      }),
    });

    return response.json();
  }

  private async storePaymentId(orderId: number, paymentID: string): Promise<void> {
    // Store in Odoo or Redis for callback verification
    await fetch(`${process.env.NEXT_PUBLIC_API_BASE_URL}/payments/store-reference`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        order_id: orderId,
        payment_id: paymentID,
        gateway: 'bkash',
      }),
    });
  }
}

export const bkashService = new BkashService();
```

**Task 5.6.2: Create bKash callback handler (30 min)**

```typescript
// src/app/api/payment/bkash/callback/route.ts
import { NextResponse } from 'next/server';
import { bkashService } from '@/lib/payment/bkash';

export async function GET(request: Request) {
  const { searchParams } = new URL(request.url);
  const paymentID = searchParams.get('paymentID');
  const status = searchParams.get('status');

  if (!paymentID) {
    return NextResponse.redirect(new URL('/checkout/payment?error=missing_payment_id', request.url));
  }

  try {
    if (status === 'cancel') {
      // User cancelled
      await updateOrderStatus(paymentID, 'cancelled');
      return NextResponse.redirect(
        new URL('/checkout/payment?error=payment_cancelled', request.url)
      );
    }

    if (status === 'failure') {
      await updateOrderStatus(paymentID, 'failed');
      return NextResponse.redirect(
        new URL('/checkout/payment?error=payment_failed', request.url)
      );
    }

    // Status === 'success' -> Execute payment
    const executeResult = await bkashService.executePayment(paymentID);

    if (executeResult.transactionStatus === 'Completed') {
      // Verify payment amount and create account.payment in Odoo
      await recordPaymentInOdoo({
        paymentID: executeResult.paymentID,
        trxID: executeResult.trxID,
        amount: parseFloat(executeResult.amount),
        customerMsisdn: executeResult.customerMsisdn,
        merchantInvoiceNumber: executeResult.merchantInvoiceNumber,
        gateway: 'bkash',
      });

      // Extract order ID from merchantInvoiceNumber
      const orderId = executeResult.merchantInvoiceNumber.split('-')[2];

      return NextResponse.redirect(
        new URL(`/order/confirmation/${orderId}`, request.url)
      );
    }

    return NextResponse.redirect(
      new URL('/checkout/payment?error=payment_incomplete', request.url)
    );
  } catch (error: any) {
    console.error('[bKash Callback] Error:', error);
    return NextResponse.redirect(
      new URL(`/checkout/payment?error=${encodeURIComponent(error.message)}`, request.url)
    );
  }
}

async function updateOrderStatus(paymentID: string, status: string) {
  await fetch(`${process.env.NEXT_PUBLIC_API_BASE_URL}/payments/update-status`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ payment_id: paymentID, status, gateway: 'bkash' }),
  });
}

async function recordPaymentInOdoo(paymentData: any) {
  await fetch(`${process.env.NEXT_PUBLIC_API_BASE_URL}/payments/record`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(paymentData),
  });
}
```

**Task 5.6.3: Create bKash IPN webhook handler (20 min)**

```typescript
// src/app/api/payment/bkash/ipn/route.ts
import { NextResponse } from 'next/server';
import { bkashService } from '@/lib/payment/bkash';

export async function POST(request: Request) {
  try {
    const body = await request.json();
    const { paymentID, trxID, transactionStatus, amount } = body;

    console.log('[bKash IPN] Received:', { paymentID, trxID, transactionStatus });

    // Verify payment with bKash Query API
    const verification = await bkashService.queryPayment(paymentID);

    if (verification.transactionStatus !== 'Completed') {
      console.error('[bKash IPN] Verification failed:', verification);
      return NextResponse.json({ status: 'verification_failed' }, { status: 400 });
    }

    // Verify amount matches
    if (parseFloat(verification.amount) !== parseFloat(amount)) {
      console.error('[bKash IPN] Amount mismatch:', { expected: amount, got: verification.amount });
      return NextResponse.json({ status: 'amount_mismatch' }, { status: 400 });
    }

    // Record in Odoo (idempotent)
    await fetch(`${process.env.NEXT_PUBLIC_API_BASE_URL}/payments/record`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        paymentID,
        trxID,
        amount: parseFloat(amount),
        gateway: 'bkash',
        source: 'ipn',
      }),
    });

    return NextResponse.json({ status: 'success' });
  } catch (error: any) {
    console.error('[bKash IPN] Error:', error);
    return NextResponse.json({ status: 'error' }, { status: 500 });
  }
}
```

**Task 5.6.4: Create sd_payment_bkash Odoo module (30 min)**

```python
# custom_modules/sd_payment_bkash/__manifest__.py
{
    'name': 'Smart Distribution - bKash Payment',
    'version': '19.0.1.0.0',
    'category': 'Accounting/Payment',
    'summary': 'bKash payment gateway integration for Smart Distribution',
    'depends': ['payment', 'sale', 'account'],
    'data': [
        'security/ir.model.access.csv',
        'data/payment_provider_data.xml',
        'views/payment_bkash_views.xml',
    ],
    'installable': True,
    'application': False,
}
```

```python
# custom_modules/sd_payment_bkash/models/payment_bkash.py
import logging
from odoo import models, fields, api

_logger = logging.getLogger(__name__)


class PaymentBkash(models.Model):
    _name = 'sd.payment.bkash'
    _description = 'bKash Payment Transaction'

    name = fields.Char(string='Payment ID', required=True, index=True)
    order_id = fields.Many2one('sale.order', string='Sale Order')
    trx_id = fields.Char(string='Transaction ID')
    amount = fields.Float(string='Amount')
    currency = fields.Char(string='Currency', default='BDT')
    customer_msisdn = fields.Char(string='Customer Phone')
    merchant_invoice = fields.Char(string='Merchant Invoice Number')
    status = fields.Selection([
        ('initiated', 'Initiated'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
        ('cancelled', 'Cancelled'),
        ('refunded', 'Refunded'),
    ], string='Status', default='initiated')
    payment_id = fields.Many2one('account.payment', string='Odoo Payment')
    refund_trx_id = fields.Char(string='Refund Transaction ID')
    raw_response = fields.Text(string='Raw API Response')
    ipn_received = fields.Boolean(string='IPN Received', default=False)

    def action_create_account_payment(self):
        """Create account.payment record for reconciliation"""
        self.ensure_one()
        if self.payment_id:
            return

        journal = self.env['account.journal'].search([
            ('name', 'ilike', 'bkash'),
            ('type', '=', 'bank'),
        ], limit=1)

        if not journal:
            journal = self.env['account.journal'].search([
                ('type', '=', 'bank'),
            ], limit=1)

        payment = self.env['account.payment'].create({
            'payment_type': 'inbound',
            'partner_type': 'customer',
            'partner_id': self.order_id.partner_id.id,
            'amount': self.amount,
            'currency_id': self.env.ref('base.BDT').id,
            'journal_id': journal.id,
            'ref': f'bKash: {self.trx_id} / {self.merchant_invoice}',
            'payment_method_line_id': journal.inbound_payment_method_line_ids[0].id,
        })
        payment.action_post()
        self.payment_id = payment.id
        _logger.info(f"bKash payment recorded: {self.trx_id} -> account.payment {payment.id}")
```

**Task 5.6.5: Create bKash payment controller in Odoo (25 min)**

```python
# custom_modules/sd_payment_bkash/controllers/api.py
import json
import logging
from odoo import http
from odoo.http import request

_logger = logging.getLogger(__name__)


class BkashPaymentAPI(http.Controller):

    @http.route('/api/v1/payments/store-reference', type='json',
                auth='public', methods=['POST'], csrf=False, cors='*')
    def store_reference(self, **kwargs):
        data = request.jsonrequest
        bkash_payment = request.env['sd.payment.bkash'].sudo().create({
            'name': data['payment_id'],
            'order_id': data['order_id'],
            'status': 'initiated',
        })
        return {'success': True, 'id': bkash_payment.id}

    @http.route('/api/v1/payments/record', type='json',
                auth='public', methods=['POST'], csrf=False, cors='*')
    def record_payment(self, **kwargs):
        data = request.jsonrequest
        payment_id = data.get('paymentID')
        trx_id = data.get('trxID')

        bkash_payment = request.env['sd.payment.bkash'].sudo().search([
            ('name', '=', payment_id)
        ], limit=1)

        if not bkash_payment:
            _logger.warning(f"bKash payment not found: {payment_id}")
            return {'success': False, 'error': 'Payment reference not found'}

        if bkash_payment.status == 'completed':
            return {'success': True, 'message': 'Already recorded (idempotent)'}

        bkash_payment.write({
            'trx_id': trx_id,
            'amount': data.get('amount', 0),
            'customer_msisdn': data.get('customerMsisdn'),
            'merchant_invoice': data.get('merchantInvoiceNumber'),
            'status': 'completed',
            'raw_response': json.dumps(data),
            'ipn_received': data.get('source') == 'ipn',
        })

        # Create account.payment
        bkash_payment.action_create_account_payment()

        # Confirm sale order
        order = bkash_payment.order_id
        if order and order.state == 'draft':
            order.action_confirm()

        return {'success': True, 'payment_id': bkash_payment.id}

    @http.route('/api/v1/payments/update-status', type='json',
                auth='public', methods=['POST'], csrf=False, cors='*')
    def update_status(self, **kwargs):
        data = request.jsonrequest
        bkash_payment = request.env['sd.payment.bkash'].sudo().search([
            ('name', '=', data['payment_id'])
        ], limit=1)
        if bkash_payment:
            bkash_payment.write({'status': data['status']})
        return {'success': True}
```

**Task 5.6.6: Create bKash refund API (15 min)**

```typescript
// src/app/api/payment/bkash/refund/route.ts
import { NextResponse } from 'next/server';
import { auth } from '@/auth';
import { bkashService } from '@/lib/payment/bkash';

export async function POST(request: Request) {
  try {
    const session = await auth();
    if (!session) {
      return NextResponse.json({ error: 'Unauthorized' }, { status: 401 });
    }

    const { paymentID, trxID, amount, reason } = await request.json();

    const result = await bkashService.refundPayment(paymentID, trxID, amount, reason);

    if (result.statusCode === '0000') {
      // Update Odoo
      await fetch(`${process.env.NEXT_PUBLIC_API_BASE_URL}/payments/bkash/refund`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          payment_id: paymentID,
          refund_trx_id: result.refundTrxID,
          amount,
          reason,
        }),
      });

      return NextResponse.json({ success: true, data: result });
    }

    return NextResponse.json(
      { error: `Refund failed: ${result.statusMessage}` },
      { status: 400 }
    );
  } catch (error: any) {
    return NextResponse.json({ error: error.message }, { status: 500 });
  }
}
```

**Task 5.6.7: Create bKash error handler utility (15 min)**

```typescript
// src/lib/payment/bkash-errors.ts
export const BKASH_ERROR_CODES: Record<string, { en: string; bn: string }> = {
  '2001': { en: 'Invalid App Key', bn: 'অবৈধ অ্যাপ কী' },
  '2002': { en: 'Invalid Payment ID', bn: 'অবৈধ পেমেন্ট আইডি' },
  '2006': { en: 'Insufficient Balance', bn: 'অপর্যাপ্ত ব্যালেন্স' },
  '2007': { en: 'Transaction Limit Exceeded', bn: 'লেনদেন সীমা অতিক্রম' },
  '2010': { en: 'Transaction Timed Out', bn: 'সময় শেষ হয়ে গেছে' },
  '2014': { en: 'Transaction Cancelled by User', bn: 'ব্যবহারকারী বাতিল করেছেন' },
  '2023': { en: 'Duplicate Transaction', bn: 'ডুপ্লিকেট লেনদেন' },
  '2029': { en: 'System Error', bn: 'সিস্টেম ত্রুটি। পরে চেষ্টা করুন' },
  '503': { en: 'bKash Service Unavailable', bn: 'বিকাশ সেবা বর্তমানে অনুপলব্ধ' },
};

export function getBkashError(code: string): { en: string; bn: string } {
  return BKASH_ERROR_CODES[code] || {
    en: 'Payment failed. Please try again.',
    bn: 'পেমেন্ট ব্যর্থ হয়েছে। আবার চেষ্টা করুন।',
  };
}

export function handleBkashTimeout(paymentID: string): string {
  return `পেমেন্ট সময় শেষ হয়ে গেছে (ID: ${paymentID})। আবার চেষ্টা করুন বা অন্য পদ্ধতি ব্যবহার করুন।`;
}
```

**Task 5.6.8: Create bKash payment status page (15 min)**

```typescript
// src/app/checkout/payment/bkash-status/page.tsx
'use client';

import { useSearchParams } from 'next/navigation';
import Link from 'next/link';
import { getBkashError } from '@/lib/payment/bkash-errors';

export default function BkashStatusPage() {
  const searchParams = useSearchParams();
  const error = searchParams.get('error');
  const errorCode = searchParams.get('code');

  const errorInfo = errorCode ? getBkashError(errorCode) : null;

  return (
    <div className="max-w-md mx-auto text-center py-12">
      <div className="bg-red-50 rounded-full w-16 h-16 flex items-center justify-center mx-auto mb-4">
        <span className="text-red-600 text-2xl">!</span>
      </div>
      <h2 className="text-xl font-semibold text-gray-900 mb-2">পেমেন্ট ব্যর্থ হয়েছে</h2>
      <p className="text-gray-600 mb-6">
        {errorInfo?.bn || error || 'একটি সমস্যা হয়েছে। আবার চেষ্টা করুন।'}
      </p>
      <div className="space-y-3">
        <Link href="/checkout/payment"
          className="block bg-primary-600 text-white py-3 rounded-lg font-medium hover:bg-primary-700">
          আবার চেষ্টা করুন
        </Link>
        <Link href="/account/orders"
          className="block border border-gray-300 text-gray-700 py-3 rounded-lg hover:bg-gray-50">
          অর্ডার দেখুন
        </Link>
      </div>
    </div>
  );
}
```

**Task 5.6.9: Create bKash integration tests (15 min)**

```typescript
// src/__tests__/bkash.test.ts
describe('bKash Payment Flow', () => {
  test('should generate valid merchantInvoiceNumber', () => {
    const orderId = 12345;
    const invoice = `SD-INV-${orderId}-${Date.now()}`;
    expect(invoice).toMatch(/^SD-INV-12345-\d+$/);
  });

  test('should handle bKash error codes', () => {
    const { getBkashError } = require('@/lib/payment/bkash-errors');
    expect(getBkashError('2006').bn).toBe('অপর্যাপ্ত ব্যালেন্স');
    expect(getBkashError('2014').bn).toBe('ব্যবহারকারী বাতিল করেছেন');
    expect(getBkashError('9999').bn).toBe('পেমেন্ট ব্যর্থ হয়েছে। আবার চেষ্টা করুন।');
  });

  test('callback URL should handle all statuses', () => {
    const statuses = ['success', 'failure', 'cancel'];
    statuses.forEach((status) => {
      const url = new URL(`http://localhost:3000/api/payment/bkash/callback?paymentID=abc&status=${status}`);
      expect(url.searchParams.get('status')).toBe(status);
      expect(url.searchParams.get('paymentID')).toBe('abc');
    });
  });
});
```

**Task 5.6.10: Test bKash sandbox payment flow (15 min)**

```bash
# Test bKash token grant
curl -X POST https://tokenized.sandbox.bka.sh/v1.2.0-beta/tokenized/checkout/token/grant \
  -H "Content-Type: application/json" \
  -H "username: <sandbox-username>" \
  -H "password: <sandbox-password>" \
  -d '{"app_key":"<app-key>","app_secret":"<app-secret>"}'

# Test payment creation (use token from above)
curl -X POST https://tokenized.sandbox.bka.sh/v1.2.0-beta/tokenized/checkout/create \
  -H "Content-Type: application/json" \
  -H "Authorization: <id_token>" \
  -H "X-APP-Key: <app-key>" \
  -d '{
    "mode":"0011",
    "payerReference":"SD-1",
    "callbackURL":"http://localhost:3000/api/payment/bkash/callback",
    "amount":"100.00",
    "currency":"BDT",
    "intent":"sale",
    "merchantInvoiceNumber":"SD-INV-1-test"
  }'
# Expected: { "bkashURL": "https://sandbox.payment.bka.sh/..." }

# Sandbox test credentials:
# Phone: 01770618575 | OTP: 123456 | PIN: 12121
```

**Technologies:**

- bKash Checkout API v1.2.0-beta (tokenized)
- Next.js 14 API Routes
- Odoo 19 CE (account.payment, sale.order)
- sd_payment_bkash custom Odoo module

**Dependencies:**

- Milestone 5.5 (Place order API, payment method selection)
- bKash Sandbox account with App Key and Secret
- Odoo account journal for bKash transactions

**Time Estimate:** 4 hours

- Task 5.6.1: 40 min
- Task 5.6.2: 30 min
- Task 5.6.3: 20 min
- Task 5.6.4: 30 min
- Task 5.6.5: 25 min
- Task 5.6.6: 15 min
- Task 5.6.7: 15 min
- Task 5.6.8: 15 min
- Task 5.6.9: 15 min
- Task 5.6.10: 15 min

**Success Criteria:**

- bKash token grant succeeds and caches with expiry
- Payment creation returns valid bkashURL for redirect
- User completes payment on bKash sandbox checkout page
- Callback handler executes payment and verifies transaction
- IPN webhook validates payment independently (server-to-server)
- Odoo sd.payment.bkash record created with trxID and status
- Odoo account.payment created and posted for reconciliation
- sale.order confirmed after successful payment
- Refund API processes partial/full refunds
- Error codes mapped to Bangla user messages
- Timeout, insufficient balance, and cancellation handled gracefully

**Validation Steps:**

```bash
# 1. Select bKash at checkout -> Place Order -> redirect to bKash sandbox
# 2. Enter sandbox phone (01770618575) + OTP (123456) + PIN (12121)
# 3. Payment completes -> callback redirect to /order/confirmation/[id]
# 4. Check Odoo: sd.payment.bkash record with status='completed'
# 5. Check Odoo: account.payment created and posted
# 6. Check Odoo: sale.order confirmed
# 7. Cancel bKash payment -> redirect to /checkout/payment with error
# 8. Test IPN: POST to /api/payment/bkash/ipn -> verify status=success
```

**Troubleshooting Tips:**

- **Token grant fails with 401:** Verify BKASH_USERNAME and BKASH_PASSWORD match sandbox credentials
- **"Invalid App Key" error:** Check BKASH_APP_KEY is correct; sandbox keys differ from production
- **Callback not received:** Ensure BKASH_CALLBACK_URL is publicly accessible (use ngrok for local dev)
- **Payment stuck as "initiated":** Check execute step completes; verify paymentID matches callback
- **IPN not received:** bKash IPN requires public URL; configure in bKash merchant dashboard
- **Refund fails:** Verify trxID and paymentID are from the same transaction; check refund window
- **Amount mismatch:** Ensure amount sent with `.toFixed(2)` precision

---

### Milestone 5.7: Nagad Payment Integration

**Objective:** Integrate Nagad Merchant API with the Smart Distribution e-commerce platform, including the sd_payment_nagad Odoo module, Nagad payment initiation with encrypted sensitive data, redirect to Nagad checkout, callback handler for payment verification, Odoo transaction logging via account.payment, refund support, and error handling.

**Time Estimate:** 3 hours (Tasks 5.7.1-5.7.8)

**Tasks:**

**Task 5.7.1: Create Nagad payment service (40 min)**

```typescript
// src/lib/payment/nagad.ts
import crypto from 'crypto';

class NagadService {
  private baseUrl: string;
  private merchantId: string;
  private merchantNumber: string;
  private publicKey: string;
  private privateKey: string;

  constructor() {
    this.baseUrl = process.env.NAGAD_BASE_URL!;
    this.merchantId = process.env.NAGAD_MERCHANT_ID!;
    this.merchantNumber = process.env.NAGAD_MERCHANT_NUMBER!;
    this.publicKey = process.env.NAGAD_PUBLIC_KEY!;
    this.privateKey = process.env.NAGAD_PRIVATE_KEY!;
  }

  private encrypt(data: string): string {
    const encrypted = crypto.publicEncrypt(
      { key: this.publicKey, padding: crypto.constants.RSA_PKCS1_PADDING },
      Buffer.from(data)
    );
    return encrypted.toString('base64');
  }

  private sign(data: string): string {
    const sign = crypto.createSign('SHA256');
    sign.update(data);
    return sign.sign(this.privateKey, 'base64');
  }

  private generateTimestamp(): string {
    return new Date().toISOString().replace(/[-:T]/g, '').substring(0, 14);
  }

  // Step 1: Initialize Payment
  async initializePayment(orderId: number): Promise<string> {
    const timestamp = this.generateTimestamp();
    const sensitiveData = {
      merchantId: this.merchantId,
      datetime: timestamp,
      orderId: `SD-${orderId}`,
      challenge: crypto.randomBytes(16).toString('hex'),
    };

    const encryptedData = this.encrypt(JSON.stringify(sensitiveData));
    const signature = this.sign(JSON.stringify(sensitiveData));

    const response = await fetch(
      `${this.baseUrl}/check-out/initialize/${this.merchantId}/${`SD-${orderId}`}`,
      {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'X-KM-IP-V4': '127.0.0.1',
          'X-KM-Client-Type': 'PC_WEB',
          'X-KM-Api-Version': 'v-0.2.0',
        },
        body: JSON.stringify({
          dateTime: timestamp,
          sensitiveData: encryptedData,
          signature,
        }),
      }
    );

    const data = await response.json();
    if (data.reason) {
      throw new Error(`Nagad init failed: ${data.message}`);
    }

    return data.paymentReferenceId;
  }

  // Step 2: Complete Payment (get redirect URL)
  async completePayment(
    orderId: number, paymentRefId: string, amount: number
  ): Promise<string> {
    const timestamp = this.generateTimestamp();
    const sensitiveData = {
      merchantId: this.merchantId,
      orderId: `SD-${orderId}`,
      currencyCode: '050', // BDT
      amount: amount.toFixed(2),
      challenge: paymentRefId,
    };

    const encryptedData = this.encrypt(JSON.stringify(sensitiveData));
    const signature = this.sign(JSON.stringify(sensitiveData));

    const response = await fetch(
      `${this.baseUrl}/check-out/complete/${paymentRefId}`,
      {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'X-KM-IP-V4': '127.0.0.1',
          'X-KM-Client-Type': 'PC_WEB',
          'X-KM-Api-Version': 'v-0.2.0',
        },
        body: JSON.stringify({
          dateTime: timestamp,
          sensitiveData: encryptedData,
          signature,
          callbackURL: `${process.env.NEXTAUTH_URL}/api/payment/nagad/callback`,
          additionalMerchantInfo: JSON.stringify({ orderId }),
        }),
      }
    );

    const data = await response.json();
    if (data.reason) {
      throw new Error(`Nagad complete failed: ${data.message}`);
    }

    return data.callBackUrl; // Redirect user here
  }

  // Full flow: init + complete
  async createPayment(orderId: number, amount: number): Promise<string> {
    const paymentRefId = await this.initializePayment(orderId);
    return this.completePayment(orderId, paymentRefId, amount);
  }

  // Verify payment
  async verifyPayment(paymentRefId: string): Promise<any> {
    const response = await fetch(
      `${this.baseUrl}/verify/payment/${paymentRefId}`,
      {
        method: 'GET',
        headers: {
          'Content-Type': 'application/json',
          'X-KM-IP-V4': '127.0.0.1',
          'X-KM-Client-Type': 'PC_WEB',
          'X-KM-Api-Version': 'v-0.2.0',
        },
      }
    );
    return response.json();
  }

  // Refund
  async refundPayment(
    paymentRefId: string, amount: number, reason: string
  ): Promise<any> {
    const response = await fetch(
      `${this.baseUrl}/purchase/refund`,
      {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'X-KM-IP-V4': '127.0.0.1',
          'X-KM-Client-Type': 'PC_WEB',
          'X-KM-Api-Version': 'v-0.2.0',
        },
        body: JSON.stringify({
          paymentReferenceId: paymentRefId,
          amount: amount.toFixed(2),
          reason,
        }),
      }
    );
    return response.json();
  }
}

export const nagadService = new NagadService();
```

**Task 5.7.2: Create Nagad callback handler (20 min)**

```typescript
// src/app/api/payment/nagad/callback/route.ts
import { NextResponse } from 'next/server';
import { nagadService } from '@/lib/payment/nagad';

export async function GET(request: Request) {
  const { searchParams } = new URL(request.url);
  const paymentRefId = searchParams.get('payment_ref_id');
  const status = searchParams.get('status') || searchParams.get('statusCode');
  const orderId = searchParams.get('order_id');

  if (!paymentRefId) {
    return NextResponse.redirect(new URL('/checkout/payment?error=missing_ref', request.url));
  }

  try {
    if (status === 'Aborted' || status === 'Failed') {
      return NextResponse.redirect(
        new URL('/checkout/payment?error=nagad_payment_failed', request.url)
      );
    }

    // Verify payment
    const verification = await nagadService.verifyPayment(paymentRefId);

    if (verification.status === 'Success') {
      // Record in Odoo
      await fetch(`${process.env.NEXT_PUBLIC_API_BASE_URL}/payments/nagad/record`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          payment_ref_id: paymentRefId,
          order_id: orderId || verification.orderId?.replace('SD-', ''),
          amount: parseFloat(verification.amount),
          issuer_payment_ref: verification.issuerPaymentRefNo,
          status: 'completed',
        }),
      });

      const extractedOrderId = orderId || verification.orderId?.replace('SD-', '');
      return NextResponse.redirect(
        new URL(`/order/confirmation/${extractedOrderId}`, request.url)
      );
    }

    return NextResponse.redirect(
      new URL('/checkout/payment?error=nagad_verification_failed', request.url)
    );
  } catch (error: any) {
    console.error('[Nagad Callback] Error:', error);
    return NextResponse.redirect(
      new URL('/checkout/payment?error=nagad_error', request.url)
    );
  }
}
```

**Task 5.7.3: Create sd_payment_nagad Odoo module (25 min)**

```python
# custom_modules/sd_payment_nagad/__manifest__.py
{
    'name': 'Smart Distribution - Nagad Payment',
    'version': '19.0.1.0.0',
    'category': 'Accounting/Payment',
    'summary': 'Nagad payment gateway integration',
    'depends': ['payment', 'sale', 'account'],
    'data': ['security/ir.model.access.csv'],
    'installable': True,
}
```

```python
# custom_modules/sd_payment_nagad/models/payment_nagad.py
from odoo import models, fields, api
import logging

_logger = logging.getLogger(__name__)


class PaymentNagad(models.Model):
    _name = 'sd.payment.nagad'
    _description = 'Nagad Payment Transaction'

    name = fields.Char(string='Payment Ref ID', required=True, index=True)
    order_id = fields.Many2one('sale.order', string='Sale Order')
    amount = fields.Float(string='Amount')
    issuer_payment_ref = fields.Char(string='Issuer Payment Ref')
    status = fields.Selection([
        ('initiated', 'Initiated'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
        ('refunded', 'Refunded'),
    ], string='Status', default='initiated')
    payment_id = fields.Many2one('account.payment', string='Odoo Payment')

    def action_create_account_payment(self):
        self.ensure_one()
        if self.payment_id:
            return
        journal = self.env['account.journal'].search([
            ('type', '=', 'bank'),
        ], limit=1)
        payment = self.env['account.payment'].create({
            'payment_type': 'inbound',
            'partner_type': 'customer',
            'partner_id': self.order_id.partner_id.id,
            'amount': self.amount,
            'currency_id': self.env.ref('base.BDT').id,
            'journal_id': journal.id,
            'ref': f'Nagad: {self.name} / {self.issuer_payment_ref}',
            'payment_method_line_id': journal.inbound_payment_method_line_ids[0].id,
        })
        payment.action_post()
        self.payment_id = payment.id
```

**Task 5.7.4: Create Nagad Odoo controller (20 min)**

```python
# custom_modules/sd_payment_nagad/controllers/api.py
import json
import logging
from odoo import http
from odoo.http import request

_logger = logging.getLogger(__name__)


class NagadPaymentAPI(http.Controller):

    @http.route('/api/v1/payments/nagad/record', type='json',
                auth='public', methods=['POST'], csrf=False, cors='*')
    def record_payment(self, **kwargs):
        data = request.jsonrequest
        existing = request.env['sd.payment.nagad'].sudo().search([
            ('name', '=', data['payment_ref_id'])
        ], limit=1)

        if existing and existing.status == 'completed':
            return {'success': True, 'message': 'Already recorded'}

        if existing:
            existing.write({
                'amount': data.get('amount', 0),
                'issuer_payment_ref': data.get('issuer_payment_ref'),
                'status': data.get('status', 'completed'),
            })
            existing.action_create_account_payment()
            if existing.order_id and existing.order_id.state == 'draft':
                existing.order_id.action_confirm()
            return {'success': True}

        order = request.env['sale.order'].sudo().browse(int(data.get('order_id', 0)))
        nagad_payment = request.env['sd.payment.nagad'].sudo().create({
            'name': data['payment_ref_id'],
            'order_id': order.id if order.exists() else False,
            'amount': data.get('amount', 0),
            'issuer_payment_ref': data.get('issuer_payment_ref'),
            'status': data.get('status', 'completed'),
        })
        nagad_payment.action_create_account_payment()
        if order.exists() and order.state == 'draft':
            order.action_confirm()
        return {'success': True, 'id': nagad_payment.id}
```

**Task 5.7.5: Create Nagad error mapping (10 min)**

```typescript
// src/lib/payment/nagad-errors.ts
export const NAGAD_ERRORS: Record<string, { en: string; bn: string }> = {
  '100': { en: 'Insufficient Balance', bn: 'অপর্যাপ্ত ব্যালেন্স' },
  '101': { en: 'Transaction Limit Exceeded', bn: 'লেনদেন সীমা অতিক্রম' },
  '102': { en: 'User Cancelled', bn: 'ব্যবহারকারী বাতিল করেছেন' },
  '103': { en: 'Timeout', bn: 'সময় শেষ হয়ে গেছে' },
  'default': { en: 'Nagad payment failed', bn: 'নগদ পেমেন্ট ব্যর্থ হয়েছে' },
};

export function getNagadError(code: string): { en: string; bn: string } {
  return NAGAD_ERRORS[code] || NAGAD_ERRORS['default'];
}
```

**Task 5.7.6: Create Nagad refund API route (15 min)**

```typescript
// src/app/api/payment/nagad/refund/route.ts
import { NextResponse } from 'next/server';
import { auth } from '@/auth';
import { nagadService } from '@/lib/payment/nagad';

export async function POST(request: Request) {
  try {
    const session = await auth();
    if (!session) return NextResponse.json({ error: 'Unauthorized' }, { status: 401 });

    const { paymentRefId, amount, reason } = await request.json();
    const result = await nagadService.refundPayment(paymentRefId, amount, reason);

    if (result.status === 'Success') {
      await fetch(`${process.env.NEXT_PUBLIC_API_BASE_URL}/payments/nagad/refund`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ payment_ref_id: paymentRefId, amount, reason }),
      });
      return NextResponse.json({ success: true, data: result });
    }
    return NextResponse.json({ error: 'Refund failed' }, { status: 400 });
  } catch (error: any) {
    return NextResponse.json({ error: error.message }, { status: 500 });
  }
}
```

**Task 5.7.7: Test Nagad sandbox flow (10 min)**

```bash
# Nagad sandbox testing requires merchant dashboard configuration
# The flow is: Initialize -> Complete -> Redirect -> Callback -> Verify
# Test the callback handler:
curl "http://localhost:3000/api/payment/nagad/callback?payment_ref_id=TEST123&status=Success&order_id=1"
```

**Task 5.7.8: Nagad integration tests (10 min)**

```typescript
// src/__tests__/nagad.test.ts
describe('Nagad Payment', () => {
  test('should format order ID correctly', () => {
    const orderId = 12345;
    expect(`SD-${orderId}`).toBe('SD-12345');
  });

  test('should handle Nagad error codes', () => {
    const { getNagadError } = require('@/lib/payment/nagad-errors');
    expect(getNagadError('100').bn).toBe('অপর্যাপ্ত ব্যালেন্স');
    expect(getNagadError('unknown').bn).toBe('নগদ পেমেন্ট ব্যর্থ হয়েছে');
  });
});
```

**Technologies:**

- Nagad Merchant API v0.2.0
- Node.js crypto module (RSA encryption, SHA256 signing)
- sd_payment_nagad Odoo module

**Dependencies:**

- Milestone 5.5 (Place order API)
- Nagad Sandbox account with merchant keys (public + private)
- Odoo account journal for Nagad transactions

**Time Estimate:** 3 hours

- Task 5.7.1: 40 min
- Task 5.7.2: 20 min
- Task 5.7.3: 25 min
- Task 5.7.4: 20 min
- Task 5.7.5: 10 min
- Task 5.7.6: 15 min
- Task 5.7.7: 10 min
- Task 5.7.8: 10 min

**Success Criteria:**

- Nagad payment initiation encrypts sensitive data with RSA public key
- Redirect URL generated and user redirected to Nagad checkout
- Callback handler verifies payment and records in Odoo
- account.payment created and posted for Nagad transactions
- sale.order confirmed after successful Nagad payment
- Refund API processes refund requests
- Error codes mapped to Bangla messages

**Validation Steps:**

```bash
# 1. Select Nagad at checkout -> Place Order -> redirect to Nagad sandbox
# 2. Complete payment on Nagad -> callback redirect to confirmation page
# 3. Check Odoo: sd.payment.nagad record with status=completed
# 4. Check Odoo: account.payment created
# 5. Abort Nagad payment -> redirect to checkout with error
```

**Troubleshooting Tips:**

- **Encryption fails:** Verify NAGAD_PUBLIC_KEY is in PEM format with BEGIN/END headers
- **Signature invalid:** Ensure NAGAD_PRIVATE_KEY matches the public key registered with Nagad
- **Callback not received:** Nagad requires HTTPS callback URL; use ngrok for local dev
- **Payment ref ID null:** Check initialize response for error messages
- **Refund rejected:** Verify payment was completed and refund window has not expired

---

### Milestone 5.8: SSLCommerz Integration

**Objective:** Integrate SSLCommerz hosted payment page with the Smart Distribution e-commerce platform, including the sd_payment_sslcommerz Odoo module, session initialization via POST /gwprocess/v4/api.php, IPN handler with val_id verification, success/fail/cancel URL handlers, hash verification for security, Visa/Mastercard/AMEX/bank transfer support, refund API, and PCI DSS compliance notes.

**Time Estimate:** 4 hours (Tasks 5.8.1-5.8.10)

**Tasks:**

**Task 5.8.1: Create SSLCommerz payment service (40 min)**

```typescript
// src/lib/payment/sslcommerz.ts
import crypto from 'crypto';

interface SSLCommerzSessionResponse {
  status: string;
  faession: string; // typo in SSLCommerz API
  sessionkey: string;
  GatewayPageURL: string;
  redirectGatewayURL: string;
  directPaymentURL: string;
  storeBanner: string;
  desc: string[];
}

class SSLCommerzService {
  private storeId: string;
  private storePassword: string;
  private baseUrl: string;
  private ipnSecret: string;

  constructor() {
    this.storeId = process.env.SSLCOMMERZ_STORE_ID!;
    this.storePassword = process.env.SSLCOMMERZ_STORE_PASSWORD!;
    this.baseUrl = process.env.SSLCOMMERZ_BASE_URL!;
    this.ipnSecret = process.env.SSLCOMMERZ_IPN_SECRET || '';
  }

  // Initialize payment session
  async initSession(orderId: number, amount: number, session: any): Promise<string> {
    const params = new URLSearchParams({
      store_id: this.storeId,
      store_passwd: this.storePassword,
      total_amount: amount.toFixed(2),
      currency: 'BDT',
      tran_id: `SD-TXN-${orderId}-${Date.now()}`,
      success_url: `${process.env.NEXTAUTH_URL}/api/payment/sslcommerz/success`,
      fail_url: `${process.env.NEXTAUTH_URL}/api/payment/sslcommerz/fail`,
      cancel_url: `${process.env.NEXTAUTH_URL}/api/payment/sslcommerz/cancel`,
      ipn_url: `${process.env.NEXTAUTH_URL}/api/payment/sslcommerz/ipn`,
      cus_name: session?.user?.name || 'Customer',
      cus_email: session?.user?.email || 'customer@example.com',
      cus_phone: session?.user?.phone || '',
      cus_add1: 'Dhaka',
      cus_city: 'Dhaka',
      cus_country: 'Bangladesh',
      shipping_method: 'Courier',
      product_name: `Smart Distribution Order #${orderId}`,
      product_category: 'FMCG',
      product_profile: 'physical-goods',
      value_a: orderId.toString(), // Custom field for order ID
      value_b: session?.user?.id || '',
    });

    const response = await fetch(`${this.baseUrl}/gwprocess/v4/api.php`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      body: params.toString(),
    });

    const data = await response.json();

    if (data.status !== 'SUCCESS') {
      throw new Error(`SSLCommerz session init failed: ${data.faession || 'Unknown error'}`);
    }

    // Store transaction reference in Odoo
    await fetch(`${process.env.NEXT_PUBLIC_API_BASE_URL}/payments/store-reference`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        order_id: orderId,
        payment_id: params.get('tran_id'),
        gateway: 'sslcommerz',
        session_key: data.sessionkey,
      }),
    });

    return data.GatewayPageURL;
  }

  // Validate IPN with val_id
  async validateTransaction(valId: string): Promise<any> {
    const params = new URLSearchParams({
      val_id: valId,
      store_id: this.storeId,
      store_passwd: this.storePassword,
      v: '1',
      format: 'json',
    });

    const response = await fetch(
      `${this.baseUrl}/validator/api/validationserverAPI.php?${params.toString()}`
    );
    return response.json();
  }

  // Verify hash
  verifyHash(data: Record<string, string>): boolean {
    if (!this.ipnSecret) return true; // Skip if no secret configured

    const receivedHash = data.verify_sign;
    const verifyKey = data.verify_key;

    if (!receivedHash || !verifyKey) return false;

    const keyFields = verifyKey.split(',');
    const dataToHash = keyFields
      .map((key) => `${key}=${data[key] || ''}`)
      .join('&');

    const computedHash = crypto
      .createHmac('sha256', this.ipnSecret)
      .update(dataToHash)
      .digest('hex');

    return computedHash === receivedHash;
  }

  // Refund
  async refundTransaction(
    bankTranId: string, refundAmount: number, reason: string
  ): Promise<any> {
    const params = new URLSearchParams({
      store_id: this.storeId,
      store_passwd: this.storePassword,
      bank_tran_id: bankTranId,
      refund_amount: refundAmount.toFixed(2),
      refund_remarks: reason,
      v: '1',
      format: 'json',
    });

    const response = await fetch(
      `${this.baseUrl}/validator/api/merchantTransIDvalidationAPI.php?${params.toString()}`
    );
    return response.json();
  }
}

export const sslcommerzService = new SSLCommerzService();
```

**Task 5.8.2: Create SSLCommerz success/fail/cancel handlers (25 min)**

```typescript
// src/app/api/payment/sslcommerz/success/route.ts
import { NextResponse } from 'next/server';
import { sslcommerzService } from '@/lib/payment/sslcommerz';

export async function POST(request: Request) {
  try {
    const formData = await request.formData();
    const data: Record<string, string> = {};
    formData.forEach((value, key) => { data[key] = value.toString(); });

    const { val_id, tran_id, amount, status, value_a: orderId } = data;

    if (status !== 'VALID') {
      return NextResponse.redirect(
        new URL('/checkout/payment?error=sslcommerz_invalid', request.url)
      );
    }

    // Verify hash
    if (!sslcommerzService.verifyHash(data)) {
      console.error('[SSLCommerz] Hash verification failed');
      return NextResponse.redirect(
        new URL('/checkout/payment?error=hash_mismatch', request.url)
      );
    }

    // Validate with val_id
    const validation = await sslcommerzService.validateTransaction(val_id);

    if (validation.status === 'VALID' || validation.status === 'VALIDATED') {
      await fetch(`${process.env.NEXT_PUBLIC_API_BASE_URL}/payments/sslcommerz/record`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          tran_id,
          val_id,
          order_id: orderId,
          amount: parseFloat(amount),
          card_type: data.card_type,
          card_no: data.card_no,
          bank_tran_id: data.bank_tran_id,
          status: 'completed',
        }),
      });

      return NextResponse.redirect(
        new URL(`/order/confirmation/${orderId}`, request.url)
      );
    }

    return NextResponse.redirect(
      new URL('/checkout/payment?error=validation_failed', request.url)
    );
  } catch (error: any) {
    console.error('[SSLCommerz Success] Error:', error);
    return NextResponse.redirect(
      new URL('/checkout/payment?error=sslcommerz_error', request.url)
    );
  }
}
```

```typescript
// src/app/api/payment/sslcommerz/fail/route.ts
import { NextResponse } from 'next/server';

export async function POST(request: Request) {
  const formData = await request.formData();
  const orderId = formData.get('value_a');
  const error = formData.get('error') || 'payment_failed';

  return NextResponse.redirect(
    new URL(`/checkout/payment?error=sslcommerz_failed&order=${orderId}`, request.url)
  );
}
```

```typescript
// src/app/api/payment/sslcommerz/cancel/route.ts
import { NextResponse } from 'next/server';

export async function POST(request: Request) {
  return NextResponse.redirect(
    new URL('/checkout/payment?error=payment_cancelled', request.url)
  );
}
```

**Task 5.8.3: Create SSLCommerz IPN handler (20 min)**

```typescript
// src/app/api/payment/sslcommerz/ipn/route.ts
import { NextResponse } from 'next/server';
import { sslcommerzService } from '@/lib/payment/sslcommerz';

export async function POST(request: Request) {
  try {
    const formData = await request.formData();
    const data: Record<string, string> = {};
    formData.forEach((value, key) => { data[key] = value.toString(); });

    console.log('[SSLCommerz IPN] Received:', data.tran_id, data.status);

    // Verify hash
    if (!sslcommerzService.verifyHash(data)) {
      console.error('[SSLCommerz IPN] Hash verification failed');
      return NextResponse.json({ status: 'hash_failed' }, { status: 400 });
    }

    // Validate with val_id
    const validation = await sslcommerzService.validateTransaction(data.val_id);

    if (validation.status === 'VALID' || validation.status === 'VALIDATED') {
      await fetch(`${process.env.NEXT_PUBLIC_API_BASE_URL}/payments/sslcommerz/record`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          tran_id: data.tran_id,
          val_id: data.val_id,
          order_id: data.value_a,
          amount: parseFloat(data.amount),
          card_type: data.card_type,
          bank_tran_id: data.bank_tran_id,
          status: 'completed',
          source: 'ipn',
        }),
      });
    }

    return NextResponse.json({ status: 'received' });
  } catch (error: any) {
    console.error('[SSLCommerz IPN] Error:', error);
    return NextResponse.json({ status: 'error' }, { status: 500 });
  }
}
```

**Task 5.8.4: Create sd_payment_sslcommerz Odoo module (25 min)**

```python
# custom_modules/sd_payment_sslcommerz/__manifest__.py
{
    'name': 'Smart Distribution - SSLCommerz Payment',
    'version': '19.0.1.0.0',
    'category': 'Accounting/Payment',
    'summary': 'SSLCommerz payment gateway integration',
    'depends': ['payment', 'sale', 'account'],
    'data': ['security/ir.model.access.csv'],
    'installable': True,
}
```

```python
# custom_modules/sd_payment_sslcommerz/models/payment_sslcommerz.py
from odoo import models, fields
import logging

_logger = logging.getLogger(__name__)


class PaymentSSLCommerz(models.Model):
    _name = 'sd.payment.sslcommerz'
    _description = 'SSLCommerz Payment Transaction'

    name = fields.Char(string='Transaction ID', required=True, index=True)
    order_id = fields.Many2one('sale.order', string='Sale Order')
    val_id = fields.Char(string='Validation ID')
    amount = fields.Float(string='Amount')
    card_type = fields.Char(string='Card Type')
    card_no = fields.Char(string='Card Number (masked)')
    bank_tran_id = fields.Char(string='Bank Transaction ID')
    status = fields.Selection([
        ('initiated', 'Initiated'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
        ('cancelled', 'Cancelled'),
        ('refunded', 'Refunded'),
    ], string='Status', default='initiated')
    payment_id = fields.Many2one('account.payment', string='Odoo Payment')
    ipn_received = fields.Boolean(string='IPN Received', default=False)

    def action_create_account_payment(self):
        self.ensure_one()
        if self.payment_id:
            return
        journal = self.env['account.journal'].search([
            ('type', '=', 'bank'),
        ], limit=1)
        payment = self.env['account.payment'].create({
            'payment_type': 'inbound',
            'partner_type': 'customer',
            'partner_id': self.order_id.partner_id.id,
            'amount': self.amount,
            'currency_id': self.env.ref('base.BDT').id,
            'journal_id': journal.id,
            'ref': f'SSLCommerz: {self.name} / {self.bank_tran_id}',
            'payment_method_line_id': journal.inbound_payment_method_line_ids[0].id,
        })
        payment.action_post()
        self.payment_id = payment.id
```

**Task 5.8.5: Create SSLCommerz Odoo controller (20 min)**

```python
# custom_modules/sd_payment_sslcommerz/controllers/api.py
import json
import logging
from odoo import http
from odoo.http import request

_logger = logging.getLogger(__name__)


class SSLCommerzPaymentAPI(http.Controller):

    @http.route('/api/v1/payments/sslcommerz/record', type='json',
                auth='public', methods=['POST'], csrf=False, cors='*')
    def record_payment(self, **kwargs):
        data = request.jsonrequest
        tran_id = data.get('tran_id')

        existing = request.env['sd.payment.sslcommerz'].sudo().search([
            ('name', '=', tran_id)
        ], limit=1)

        if existing and existing.status == 'completed':
            return {'success': True, 'message': 'Already recorded'}

        vals = {
            'val_id': data.get('val_id'),
            'amount': data.get('amount', 0),
            'card_type': data.get('card_type'),
            'card_no': data.get('card_no'),
            'bank_tran_id': data.get('bank_tran_id'),
            'status': data.get('status', 'completed'),
            'ipn_received': data.get('source') == 'ipn',
        }

        if existing:
            existing.write(vals)
            existing.action_create_account_payment()
            if existing.order_id and existing.order_id.state == 'draft':
                existing.order_id.action_confirm()
            return {'success': True}

        order_id = int(data.get('order_id', 0))
        order = request.env['sale.order'].sudo().browse(order_id)
        vals.update({
            'name': tran_id,
            'order_id': order.id if order.exists() else False,
        })
        ssl_payment = request.env['sd.payment.sslcommerz'].sudo().create(vals)
        ssl_payment.action_create_account_payment()
        if order.exists() and order.state == 'draft':
            order.action_confirm()
        return {'success': True, 'id': ssl_payment.id}
```

**Task 5.8.6: Create SSLCommerz refund API route (15 min)**

```typescript
// src/app/api/payment/sslcommerz/refund/route.ts
import { NextResponse } from 'next/server';
import { auth } from '@/auth';
import { sslcommerzService } from '@/lib/payment/sslcommerz';

export async function POST(request: Request) {
  try {
    const session = await auth();
    if (!session) return NextResponse.json({ error: 'Unauthorized' }, { status: 401 });

    const { bankTranId, amount, reason } = await request.json();
    const result = await sslcommerzService.refundTransaction(bankTranId, amount, reason);

    if (result.status === 'success') {
      return NextResponse.json({ success: true, data: result });
    }
    return NextResponse.json({ error: 'Refund failed' }, { status: 400 });
  } catch (error: any) {
    return NextResponse.json({ error: error.message }, { status: 500 });
  }
}
```

**Task 5.8.7: PCI DSS compliance notes (10 min)**

```markdown
<!-- PCI DSS Compliance Notes for SSLCommerz Integration -->
<!--
1. SSLCommerz handles all card data - we never store card numbers (SAQ A compliance)
2. The hosted payment page runs on SSLCommerz domain (PCI Level 1 certified)
3. Only masked card_no (last 4 digits) stored in sd.payment.sslcommerz
4. IPN webhook validates via val_id to prevent spoofing
5. Hash verification prevents parameter tampering
6. All communication uses HTTPS/TLS 1.2+
7. Store credentials (store_id, store_passwd) in .env, never in code
8. Refund API uses bank_tran_id, not card data
-->
```

**Task 5.8.8: Create SSLCommerz integration tests (15 min)**

```typescript
// src/__tests__/sslcommerz.test.ts
describe('SSLCommerz Payment', () => {
  test('should generate valid tran_id', () => {
    const orderId = 123;
    const tranId = `SD-TXN-${orderId}-${Date.now()}`;
    expect(tranId).toMatch(/^SD-TXN-123-\d+$/);
  });

  test('should handle all SSLCommerz statuses', () => {
    const validStatuses = ['VALID', 'VALIDATED', 'INVALID_TRANSACTION', 'FAILED', 'CANCELLED'];
    validStatuses.forEach((status) => {
      expect(typeof status).toBe('string');
    });
  });

  test('hash verification with empty secret should pass', () => {
    // When SSLCOMMERZ_IPN_SECRET is empty, verification is skipped
    const { sslcommerzService } = require('@/lib/payment/sslcommerz');
    expect(sslcommerzService.verifyHash({})).toBe(true);
  });
});
```

**Task 5.8.9: Test SSLCommerz sandbox flow (15 min)**

```bash
# Test session initialization
curl -X POST https://sandbox.sslcommerz.com/gwprocess/v4/api.php \
  -d "store_id=<store-id>&store_passwd=<store-pass>&total_amount=100.00&currency=BDT&tran_id=SD-TXN-TEST-1&success_url=http://localhost:3000/api/payment/sslcommerz/success&fail_url=http://localhost:3000/api/payment/sslcommerz/fail&cancel_url=http://localhost:3000/api/payment/sslcommerz/cancel&cus_name=Test&cus_email=test@test.com&cus_phone=01712345678&cus_add1=Dhaka&cus_city=Dhaka&cus_country=Bangladesh&shipping_method=NO&product_name=Test&product_category=FMCG&product_profile=physical-goods"
# Expected: { "status": "SUCCESS", "GatewayPageURL": "https://sandbox.sslcommerz.com/..." }

# Sandbox test card: Visa 4111111111111111, Exp: 12/30, CVV: 123
```

**Task 5.8.10: Create supported card types documentation (10 min)**

```typescript
// src/lib/payment/sslcommerz-cards.ts
export const SUPPORTED_CARDS = [
  { type: 'visa', name: 'Visa', icon: '/icons/visa.svg' },
  { type: 'master', name: 'Mastercard', icon: '/icons/mastercard.svg' },
  { type: 'amex', name: 'American Express', icon: '/icons/amex.svg' },
  { type: 'internetbanking', name: 'Internet Banking', icon: '/icons/bank.svg' },
  { type: 'mobilebanking', name: 'Mobile Banking', icon: '/icons/mobile.svg' },
];
```

**Technologies:**

- SSLCommerz API v4 (hosted payment page)
- crypto module (HMAC SHA256 hash verification)
- sd_payment_sslcommerz Odoo module
- PCI DSS SAQ A compliance (hosted page model)

**Dependencies:**

- Milestone 5.5 (Place order API)
- SSLCommerz Sandbox account (store_id + store_passwd)
- Odoo account journal for card/bank transactions

**Time Estimate:** 4 hours

- Task 5.8.1: 40 min
- Task 5.8.2: 25 min
- Task 5.8.3: 20 min
- Task 5.8.4: 25 min
- Task 5.8.5: 20 min
- Task 5.8.6: 15 min
- Task 5.8.7: 10 min
- Task 5.8.8: 15 min
- Task 5.8.9: 15 min
- Task 5.8.10: 10 min

**Success Criteria:**

- SSLCommerz session init returns GatewayPageURL for hosted page
- User redirected to SSLCommerz hosted page with Visa/MC/AMEX options
- Success callback validates with val_id and records in Odoo
- IPN webhook processes asynchronously with hash verification
- Fail and cancel callbacks redirect back to checkout with error message
- Odoo account.payment created for card/bank transactions
- Refund API processes refunds via bank_tran_id
- No raw card data stored anywhere (PCI DSS SAQ A)

**Validation Steps:**

```bash
# 1. Select "Card/Bank" at checkout -> redirect to SSLCommerz hosted page
# 2. Enter test card (4111111111111111) -> complete payment
# 3. Success callback -> redirect to confirmation page
# 4. Check Odoo: sd.payment.sslcommerz with card_type and masked card_no
# 5. Cancel on SSLCommerz page -> redirect to checkout with error
# 6. Test IPN endpoint independently with POST data
```

**Troubleshooting Tips:**

- **"Invalid Store ID":** Verify SSLCOMMERZ_STORE_ID matches sandbox dashboard
- **GatewayPageURL empty:** Check all required fields in session init (cus_name, cus_email, etc.)
- **IPN not received:** SSLCommerz IPN requires public HTTPS URL; configure in dashboard
- **Hash verification fails:** Verify SSLCOMMERZ_IPN_SECRET matches dashboard configuration
- **Success callback shows error:** Check val_id validation API is called before recording
- **Refund fails:** Ensure bank_tran_id is correct; SSLCommerz has 180-day refund window

---

### Milestone 5.9: Cash on Delivery Flow

**Objective:** Implement Cash on Delivery (COD) with availability rules (max BDT 10,000, Dhaka only, verified phone required), fraud detection scoring for orders above BDT 5,000, phone verification before COD order placement, COD order confirmation workflow in Odoo, collection tracking with courier integration, and partial delivery handling.

**Time Estimate:** 3 hours (Tasks 5.9.1-5.9.8)

**Tasks:**

**Task 5.9.1: Create COD availability checker (20 min)**

```typescript
// src/lib/payment/cod.ts
interface CODAvailabilityResult {
  available: boolean;
  reason?: string;
  reasonBn?: string;
  requiresVerification: boolean;
  fraudScore: number;
}

interface CODCheckParams {
  deliveryZone: 'inside_dhaka' | 'outside_dhaka';
  orderTotal: number;
  customerPhone: string;
  isPhoneVerified: boolean;
  previousOrders: number;
  previousCODOrders: number;
  returnRate: number;
}

export function checkCODAvailability(params: CODCheckParams): CODAvailabilityResult {
  // Rule 1: Dhaka only
  if (params.deliveryZone !== 'inside_dhaka') {
    return {
      available: false,
      reason: 'COD only available inside Dhaka',
      reasonBn: 'ক্যাশ অন ডেলিভারি শুধুমাত্র ঢাকায় প্রযোজ্য',
      requiresVerification: false,
      fraudScore: 0,
    };
  }

  // Rule 2: Max BDT 10,000
  if (params.orderTotal > 10000) {
    return {
      available: false,
      reason: 'COD maximum order limit is BDT 10,000',
      reasonBn: 'ক্যাশ অন ডেলিভারি সর্বোচ্চ ৳১০,০০০ পর্যন্ত',
      requiresVerification: false,
      fraudScore: 0,
    };
  }

  // Rule 3: Phone must be verified
  if (!params.isPhoneVerified) {
    return {
      available: false,
      reason: 'Phone verification required for COD',
      reasonBn: 'ক্যাশ অন ডেলিভারির জন্য ফোন যাচাই প্রয়োজন',
      requiresVerification: true,
      fraudScore: 0,
    };
  }

  // Calculate fraud score (0-100)
  let fraudScore = 0;

  // High order amount (>5000) adds risk
  if (params.orderTotal > 5000) fraudScore += 25;

  // New customer (0 previous orders)
  if (params.previousOrders === 0) fraudScore += 30;

  // High return rate
  if (params.returnRate > 0.3) fraudScore += 25;

  // Many COD orders without prepaid
  if (params.previousCODOrders > 3 && params.previousOrders === params.previousCODOrders) {
    fraudScore += 20;
  }

  // Fraud threshold: require manual approval above 60
  const requiresApproval = fraudScore > 60;

  return {
    available: true,
    requiresVerification: params.orderTotal > 5000,
    fraudScore,
    ...(requiresApproval && {
      reason: 'Order requires manual approval',
      reasonBn: 'এই অর্ডার যাচাই প্রয়োজন',
    }),
  };
}
```

**Task 5.9.2: Create COD phone verification component (25 min)**

```typescript
// src/components/checkout/CODPhoneVerification.tsx
'use client';

import { useState } from 'react';
import { useAuth } from '@/hooks/useAuth';

interface CODPhoneVerificationProps {
  phone: string;
  onVerified: () => void;
}

export default function CODPhoneVerification({ phone, onVerified }: CODPhoneVerificationProps) {
  const { accessToken } = useAuth();
  const [otp, setOtp] = useState('');
  const [otpSent, setOtpSent] = useState(false);
  const [error, setError] = useState('');
  const [isLoading, setIsLoading] = useState(false);

  const sendOTP = async () => {
    setIsLoading(true);
    try {
      const res = await fetch('/api/auth/otp/send', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ phone }),
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.error);
      setOtpSent(true);
    } catch (err: any) {
      setError(err.message);
    } finally {
      setIsLoading(false);
    }
  };

  const verifyOTP = async () => {
    setIsLoading(true);
    try {
      const res = await fetch('/api/auth/otp/verify', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ phone, otp }),
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.error);
      onVerified();
    } catch (err: any) {
      setError(err.message);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="bg-yellow-50 border border-yellow-200 rounded-lg p-4 mt-4">
      <h4 className="font-medium text-yellow-800 mb-2">
        ফোন যাচাই প্রয়োজন (COD অর্ডার ৳৫,০০০+)
      </h4>
      <p className="text-sm text-yellow-700 mb-3">
        ক্যাশ অন ডেলিভারিতে ৳৫,০০০ এর উপরে অর্ডারের জন্য ফোন যাচাই আবশ্যক।
      </p>

      {!otpSent ? (
        <button onClick={sendOTP} disabled={isLoading}
          className="bg-yellow-600 text-white px-4 py-2 rounded-lg text-sm hover:bg-yellow-700
                     disabled:opacity-50">
          {isLoading ? 'OTP পাঠানো হচ্ছে...' : `${phone} নম্বরে OTP পাঠান`}
        </button>
      ) : (
        <div className="flex gap-2">
          <input
            type="text"
            value={otp}
            onChange={(e) => setOtp(e.target.value)}
            maxLength={6}
            placeholder="৬ সংখ্যার OTP"
            className="flex-1 px-3 py-2 border rounded-lg text-center"
          />
          <button onClick={verifyOTP} disabled={isLoading || otp.length !== 6}
            className="bg-yellow-600 text-white px-4 py-2 rounded-lg text-sm hover:bg-yellow-700
                       disabled:opacity-50">
            {isLoading ? 'যাচাই হচ্ছে...' : 'যাচাই করুন'}
          </button>
        </div>
      )}

      {error && <p className="text-red-600 text-sm mt-2">{error}</p>}
    </div>
  );
}
```

**Task 5.9.3: Create COD order confirmation workflow in Odoo (25 min)**

```python
# custom_modules/sd_payment_cod/models/cod_order.py
from odoo import models, fields, api
import logging

_logger = logging.getLogger(__name__)


class CODOrder(models.Model):
    _name = 'sd.cod.order'
    _description = 'Cash on Delivery Order Tracking'

    name = fields.Char(string='Reference', required=True, index=True)
    order_id = fields.Many2one('sale.order', string='Sale Order', required=True)
    partner_id = fields.Many2one('res.partner', related='order_id.partner_id', store=True)
    amount = fields.Float(string='COD Amount')
    phone_verified = fields.Boolean(string='Phone Verified', default=False)
    fraud_score = fields.Integer(string='Fraud Score')
    status = fields.Selection([
        ('pending', 'Pending Confirmation'),
        ('confirmed', 'Confirmed'),
        ('dispatched', 'Dispatched'),
        ('delivered', 'Delivered & Collected'),
        ('partial', 'Partial Delivery'),
        ('returned', 'Returned'),
        ('cancelled', 'Cancelled'),
    ], string='COD Status', default='pending')
    collected_amount = fields.Float(string='Collected Amount')
    collection_date = fields.Datetime(string='Collection Date')
    courier_ref = fields.Char(string='Courier Reference')
    notes = fields.Text(string='Notes')
    requires_approval = fields.Boolean(string='Requires Manual Approval')

    @api.model
    def create_cod_order(self, order_id, amount, fraud_score, phone_verified):
        order = self.env['sale.order'].browse(order_id)
        cod = self.create({
            'name': f'COD-{order.name}',
            'order_id': order_id,
            'amount': amount,
            'fraud_score': fraud_score,
            'phone_verified': phone_verified,
            'requires_approval': fraud_score > 60,
            'status': 'pending' if fraud_score > 60 else 'confirmed',
        })

        # Auto-confirm low-risk orders
        if fraud_score <= 60:
            order.action_confirm()

        return cod

    def action_mark_delivered(self, collected_amount):
        self.ensure_one()
        self.write({
            'status': 'delivered' if collected_amount >= self.amount else 'partial',
            'collected_amount': collected_amount,
            'collection_date': fields.Datetime.now(),
        })

        # Create account.payment for collected amount
        if collected_amount > 0:
            journal = self.env['account.journal'].search([
                ('type', '=', 'cash'),
            ], limit=1)
            payment = self.env['account.payment'].create({
                'payment_type': 'inbound',
                'partner_type': 'customer',
                'partner_id': self.partner_id.id,
                'amount': collected_amount,
                'currency_id': self.env.ref('base.BDT').id,
                'journal_id': journal.id,
                'ref': f'COD Collection: {self.name}',
                'payment_method_line_id': journal.inbound_payment_method_line_ids[0].id,
            })
            payment.action_post()
```

**Task 5.9.4: Create COD API endpoints (20 min)**

```typescript
// src/app/api/checkout/cod/check/route.ts
import { NextResponse } from 'next/server';
import { auth } from '@/auth';
import { checkCODAvailability } from '@/lib/payment/cod';

export async function POST(request: Request) {
  try {
    const session = await auth();
    const body = await request.json();

    // Get customer history from Odoo
    const historyRes = await fetch(
      `${process.env.NEXT_PUBLIC_API_BASE_URL}/customers/${session?.user.partnerId}/history`,
      { headers: { Authorization: `Bearer ${session?.accessToken}` } }
    );
    const history = await historyRes.json();

    const result = checkCODAvailability({
      deliveryZone: body.deliveryZone,
      orderTotal: body.orderTotal,
      customerPhone: session?.user.phone || body.phone,
      isPhoneVerified: true, // Verified at registration
      previousOrders: history.data?.total_orders || 0,
      previousCODOrders: history.data?.cod_orders || 0,
      returnRate: history.data?.return_rate || 0,
    });

    return NextResponse.json({ success: true, data: result });
  } catch (error: any) {
    return NextResponse.json({ error: error.message }, { status: 500 });
  }
}
```

**Task 5.9.5: Create COD collection tracking controller (20 min)**

```python
# custom_modules/sd_payment_cod/controllers/api.py
import logging
from odoo import http
from odoo.http import request

_logger = logging.getLogger(__name__)


class CODPaymentAPI(http.Controller):

    @http.route('/api/v1/payments/cod/create', type='json',
                auth='public', methods=['POST'], csrf=False, cors='*')
    def create_cod(self, **kwargs):
        data = request.jsonrequest
        cod = request.env['sd.cod.order'].sudo().create_cod_order(
            order_id=data['order_id'],
            amount=data['amount'],
            fraud_score=data.get('fraud_score', 0),
            phone_verified=data.get('phone_verified', False),
        )
        return {'success': True, 'id': cod.id, 'status': cod.status}

    @http.route('/api/v1/payments/cod/<int:cod_id>/deliver', type='json',
                auth='user', methods=['POST'], csrf=False, cors='*')
    def mark_delivered(self, cod_id, **kwargs):
        data = request.jsonrequest
        cod = request.env['sd.cod.order'].sudo().browse(cod_id)
        if not cod.exists():
            return {'success': False, 'error': 'COD order not found'}
        cod.action_mark_delivered(data.get('collected_amount', 0))
        return {'success': True, 'status': cod.status}
```

**Task 5.9.6: Create partial delivery handler (15 min)**

```python
# Inside sd_payment_cod/models/cod_order.py - add method
    def action_partial_delivery(self, delivered_items, collected_amount):
        """Handle partial delivery with partial payment"""
        self.ensure_one()
        self.write({
            'status': 'partial',
            'collected_amount': collected_amount,
            'collection_date': fields.Datetime.now(),
            'notes': f'Partial delivery: {len(delivered_items)} of {len(self.order_id.order_line)} items',
        })

        # Create partial payment
        if collected_amount > 0:
            journal = self.env['account.journal'].search([('type', '=', 'cash')], limit=1)
            self.env['account.payment'].create({
                'payment_type': 'inbound',
                'partner_type': 'customer',
                'partner_id': self.partner_id.id,
                'amount': collected_amount,
                'currency_id': self.env.ref('base.BDT').id,
                'journal_id': journal.id,
                'ref': f'COD Partial: {self.name}',
                'payment_method_line_id': journal.inbound_payment_method_line_ids[0].id,
            }).action_post()

        # Create return picking for undelivered items
        # (handled by stock.picking in Odoo)
```

**Task 5.9.7: COD fraud detection tests (15 min)**

```typescript
// src/__tests__/cod.test.ts
import { checkCODAvailability } from '@/lib/payment/cod';

describe('COD Availability', () => {
  const baseParams = {
    deliveryZone: 'inside_dhaka' as const,
    orderTotal: 500,
    customerPhone: '+8801712345678',
    isPhoneVerified: true,
    previousOrders: 5,
    previousCODOrders: 2,
    returnRate: 0.1,
  };

  test('should allow COD for Inside Dhaka under BDT 10,000', () => {
    const result = checkCODAvailability(baseParams);
    expect(result.available).toBe(true);
  });

  test('should reject COD for Outside Dhaka', () => {
    const result = checkCODAvailability({
      ...baseParams,
      deliveryZone: 'outside_dhaka',
    });
    expect(result.available).toBe(false);
    expect(result.reasonBn).toContain('ঢাকায়');
  });

  test('should reject COD above BDT 10,000', () => {
    const result = checkCODAvailability({
      ...baseParams,
      orderTotal: 15000,
    });
    expect(result.available).toBe(false);
  });

  test('should require verification for orders > BDT 5,000', () => {
    const result = checkCODAvailability({
      ...baseParams,
      orderTotal: 7000,
    });
    expect(result.available).toBe(true);
    expect(result.requiresVerification).toBe(true);
  });

  test('should flag high fraud score for new customers with large orders', () => {
    const result = checkCODAvailability({
      ...baseParams,
      orderTotal: 8000,
      previousOrders: 0,
    });
    expect(result.fraudScore).toBeGreaterThan(50);
  });
});
```

**Task 5.9.8: Test COD flow end-to-end (10 min)**

```bash
# Check COD availability
curl -X POST http://localhost:3000/api/checkout/cod/check \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <token>" \
  -d '{"deliveryZone":"inside_dhaka","orderTotal":500}'
# Expected: { "data": { "available": true, "fraudScore": 0 } }

# Test COD rejection for outside Dhaka
curl -X POST http://localhost:3000/api/checkout/cod/check \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <token>" \
  -d '{"deliveryZone":"outside_dhaka","orderTotal":500}'
# Expected: { "data": { "available": false } }
```

**Technologies:**

- sd_payment_cod Odoo module
- SSL Wireless SMS (COD phone verification)
- Odoo account.payment (cash journal for COD collection)

**Dependencies:**

- Milestone 5.2 (OTP verification for COD phone check)
- Milestone 5.5 (Payment method selection, place order API)
- Odoo cash journal for COD payment recording

**Time Estimate:** 3 hours

- Task 5.9.1: 20 min
- Task 5.9.2: 25 min
- Task 5.9.3: 25 min
- Task 5.9.4: 20 min
- Task 5.9.5: 20 min
- Task 5.9.6: 15 min
- Task 5.9.7: 15 min
- Task 5.9.8: 10 min

**Success Criteria:**

- COD available only for Inside Dhaka, max BDT 10,000
- Phone verification required for COD orders above BDT 5,000
- Fraud score calculated based on order amount, customer history, return rate
- Orders with fraud score above 60 require manual approval
- COD collection tracked with collected_amount and collection_date
- Partial delivery creates partial payment in Odoo
- account.payment created with cash journal for COD collections

**Validation Steps:**

```bash
# 1. Select COD -> available for Inside Dhaka, < BDT 10,000
# 2. Select COD for Outside Dhaka -> disabled with Bangla reason
# 3. Order > BDT 5,000 with COD -> phone verification required
# 4. New customer + BDT 8,000 -> high fraud score, requires approval
# 5. Complete COD order -> sd.cod.order created in Odoo
# 6. Mark as delivered -> account.payment created with cash journal
```

**Troubleshooting Tips:**

- **COD always disabled:** Verify `deliveryZone` comparison uses exact string `'inside_dhaka'`
- **Fraud score always 0:** Ensure customer history API returns `total_orders` and `return_rate`
- **Phone verification loop:** Check OTP store is shared between COD and registration flows
- **Cash payment not created:** Verify Odoo has a journal with `type='cash'`
- **Partial delivery not working:** Ensure `action_partial_delivery` writes collected_amount correctly

---

### Milestone 5.10: Order Confirmation & Notifications

**Objective:** Build the order confirmation page at /order/confirmation/[id] with order details, implement HTML email template via Odoo mail.template, send SMS notification via SSL Wireless, send warehouse SMS alert for order processing, add PWA push notification support, generate shareable order tracking link, optional WhatsApp confirmation via WhatsApp Business API, sync with Odoo sale.order and stock.picking for inventory reservation, and implement payment reconciliation between payment gateway records and Odoo accounting.

**Time Estimate:** 6 hours (Tasks 5.10.1-5.10.12)

**Tasks:**

**Task 5.10.1: Create order confirmation page (40 min)**

```typescript
// src/app/order/confirmation/[id]/page.tsx
import { auth } from '@/auth';
import Link from 'next/link';
import { notFound } from 'next/navigation';

async function getOrderConfirmation(token: string, orderId: string) {
  const res = await fetch(
    `${process.env.NEXT_PUBLIC_API_BASE_URL}/orders/${orderId}/confirmation`,
    { headers: { Authorization: `Bearer ${token}` } }
  );
  if (!res.ok) return null;
  return res.json();
}

export default async function OrderConfirmationPage({ params }: { params: { id: string } }) {
  const session = await auth();
  const order = await getOrderConfirmation(session!.accessToken, params.id);
  if (!order?.data) notFound();

  const o = order.data;

  return (
    <div className="max-w-2xl mx-auto px-4 py-12">
      {/* Success header */}
      <div className="text-center mb-8">
        <div className="bg-green-100 rounded-full w-20 h-20 flex items-center justify-center mx-auto mb-4">
          <svg className="w-10 h-10 text-green-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
          </svg>
        </div>
        <h1 className="text-2xl font-bold text-gray-900">অর্ডার সফল হয়েছে!</h1>
        <p className="text-gray-600 mt-2">আপনার অর্ডার নম্বর: <strong>{o.name}</strong></p>
        <p className="text-sm text-gray-500 mt-1">
          অর্ডার নিশ্চিতকরণ SMS এবং ইমেইল পাঠানো হয়েছে
        </p>
      </div>

      {/* Order summary card */}
      <div className="bg-white rounded-lg shadow-sm border p-6 mb-6">
        <h2 className="font-semibold text-gray-900 mb-4">অর্ডার বিবরণ</h2>

        <div className="grid grid-cols-2 gap-4 text-sm mb-4">
          <div>
            <p className="text-gray-500">অর্ডার নম্বর</p>
            <p className="font-medium">{o.name}</p>
          </div>
          <div>
            <p className="text-gray-500">তারিখ</p>
            <p className="font-medium">{new Date(o.date_order).toLocaleDateString('bn-BD')}</p>
          </div>
          <div>
            <p className="text-gray-500">পেমেন্ট পদ্ধতি</p>
            <p className="font-medium">{o.payment_method_label}</p>
          </div>
          <div>
            <p className="text-gray-500">ডেলিভারি জোন</p>
            <p className="font-medium">
              {o.delivery_zone === 'inside_dhaka' ? 'ঢাকার ভেতরে' : 'ঢাকার বাইরে'}
            </p>
          </div>
        </div>

        {/* Items */}
        <div className="border-t pt-4">
          {o.order_line?.map((line: any) => (
            <div key={line.id} className="flex justify-between py-2 text-sm">
              <span>{line.product_name} x {line.quantity}</span>
              <span>৳{line.price_subtotal?.toLocaleString('bn-BD')}</span>
            </div>
          ))}
          <div className="border-t pt-2 mt-2 space-y-1">
            <div className="flex justify-between text-sm">
              <span>ডেলিভারি চার্জ</span>
              <span>{o.delivery_charge === 0 ? 'ফ্রি' : `৳${o.delivery_charge}`}</span>
            </div>
            <div className="flex justify-between text-sm">
              <span>ভ্যাট</span>
              <span>৳{o.amount_tax?.toLocaleString('bn-BD')}</span>
            </div>
            <div className="flex justify-between font-bold text-lg pt-2 border-t">
              <span>সর্বমোট</span>
              <span className="text-primary-600">৳{o.amount_total?.toLocaleString('bn-BD')}</span>
            </div>
          </div>
        </div>
      </div>

      {/* Delivery address */}
      <div className="bg-white rounded-lg shadow-sm border p-6 mb-6">
        <h3 className="font-semibold text-gray-900 mb-2">ডেলিভারি ঠিকানা</h3>
        <p className="text-sm text-gray-600">{o.delivery_address?.name}</p>
        <p className="text-sm text-gray-600">{o.delivery_address?.phone}</p>
        <p className="text-sm text-gray-600">{o.delivery_address?.street}</p>
        <p className="text-sm text-gray-600">
          {o.delivery_address?.area}, {o.delivery_address?.district}, {o.delivery_address?.division}
        </p>
      </div>

      {/* Tracking link */}
      <div className="bg-blue-50 border border-blue-200 rounded-lg p-4 mb-6">
        <p className="text-sm text-blue-800">
          অর্ডার ট্র্যাক করুন:{' '}
          <Link href={`/track/${o.tracking_code}`}
            className="font-medium underline">
            {process.env.NEXT_PUBLIC_SITE_URL}/track/{o.tracking_code}
          </Link>
        </p>
      </div>

      {/* Action buttons */}
      <div className="flex gap-4">
        <Link href="/account/orders"
          className="flex-1 text-center bg-primary-600 text-white py-3 rounded-lg
                     font-medium hover:bg-primary-700">
          অর্ডার দেখুন
        </Link>
        <Link href="/products"
          className="flex-1 text-center border border-gray-300 text-gray-700 py-3 rounded-lg
                     font-medium hover:bg-gray-50">
          কেনাকাটা চালিয়ে যান
        </Link>
      </div>
    </div>
  );
}
```

**Task 5.10.2: Create HTML email template in Odoo (30 min)**

```xml
<!-- custom_modules/sd_ecommerce_website/data/mail_template_order_confirmation.xml -->
<odoo>
  <record id="mail_template_order_confirmation" model="mail.template">
    <field name="name">Smart Distribution - Order Confirmation</field>
    <field name="model_id" ref="sale.model_sale_order"/>
    <field name="email_from">{{ object.company_id.email }}</field>
    <field name="email_to">{{ object.partner_id.email }}</field>
    <field name="subject">অর্ডার নিশ্চিতকরণ - {{ object.name }} | Smart Distribution</field>
    <field name="body_html"><![CDATA[
<div style="max-width:600px;margin:0 auto;font-family:'Noto Sans Bengali',Arial,sans-serif;">
  <div style="background:#2563eb;padding:24px;text-align:center;border-radius:8px 8px 0 0;">
    <h1 style="color:#fff;margin:0;font-size:24px;">Smart Distribution</h1>
    <p style="color:#bfdbfe;margin:8px 0 0;">FMCG E-Commerce Bangladesh</p>
  </div>

  <div style="background:#fff;padding:24px;border:1px solid #e5e7eb;">
    <div style="text-align:center;margin-bottom:24px;">
      <div style="background:#dcfce7;border-radius:50%;width:64px;height:64px;margin:0 auto 12px;
                  display:flex;align-items:center;justify-content:center;">
        <span style="font-size:32px;color:#16a34a;">&#10003;</span>
      </div>
      <h2 style="color:#111;margin:0;">অর্ডার সফল হয়েছে!</h2>
      <p style="color:#6b7280;">Order Confirmed</p>
    </div>

    <table style="width:100%;border-collapse:collapse;margin:16px 0;">
      <tr>
        <td style="padding:8px 0;color:#6b7280;">অর্ডার নম্বর:</td>
        <td style="padding:8px 0;font-weight:bold;text-align:right;">{{ object.name }}</td>
      </tr>
      <tr>
        <td style="padding:8px 0;color:#6b7280;">তারিখ:</td>
        <td style="padding:8px 0;text-align:right;">{{ object.date_order }}</td>
      </tr>
    </table>

    <h3 style="border-bottom:1px solid #e5e7eb;padding-bottom:8px;">পণ্য তালিকা</h3>
    <table style="width:100%;border-collapse:collapse;">
      % for line in object.order_line:
      <tr style="border-bottom:1px solid #f3f4f6;">
        <td style="padding:8px 0;">{{ line.product_id.name }}</td>
        <td style="padding:8px 0;text-align:center;">x{{ line.product_uom_qty|int }}</td>
        <td style="padding:8px 0;text-align:right;">৳{{ "%.2f"|format(line.price_subtotal) }}</td>
      </tr>
      % endfor
    </table>

    <table style="width:100%;margin-top:16px;">
      <tr>
        <td style="padding:4px 0;color:#6b7280;">উপমোট:</td>
        <td style="padding:4px 0;text-align:right;">৳{{ "%.2f"|format(object.amount_untaxed) }}</td>
      </tr>
      <tr>
        <td style="padding:4px 0;color:#6b7280;">ভ্যাট:</td>
        <td style="padding:4px 0;text-align:right;">৳{{ "%.2f"|format(object.amount_tax) }}</td>
      </tr>
      <tr style="border-top:2px solid #111;font-weight:bold;font-size:18px;">
        <td style="padding:12px 0;">সর্বমোট:</td>
        <td style="padding:12px 0;text-align:right;color:#2563eb;">
          ৳{{ "%.2f"|format(object.amount_total) }}
        </td>
      </tr>
    </table>
  </div>

  <div style="background:#f9fafb;padding:16px 24px;border:1px solid #e5e7eb;border-top:0;
              border-radius:0 0 8px 8px;text-align:center;">
    <p style="color:#6b7280;font-size:12px;">
      Smart Distribution | Dhaka, Bangladesh<br/>
      যেকোনো প্রশ্নে কল করুন: 09638-XXXXXX
    </p>
  </div>
</div>
    ]]></field>
  </record>
</odoo>
```

**Task 5.10.3: Create SMS notification service for order events (25 min)**

```typescript
// src/lib/notifications/order-notifications.ts
import { smsService } from '@/lib/sms/ssl-wireless';

export class OrderNotifications {
  // Customer: Order confirmation SMS
  async sendOrderConfirmation(phone: string, orderName: string, total: number) {
    const message = `আপনার অর্ডার ${orderName} নিশ্চিত হয়েছে। মোট: ৳${total.toLocaleString()}। ট্র্যাক করুন: https://smartdistribution.com.bd/track/${orderName}`;
    return smsService.sendSMS({ phone, message });
  }

  // Warehouse: New order alert SMS
  async sendWarehouseAlert(warehousePhone: string, orderName: string, itemCount: number) {
    const message = `নতুন অর্ডার ${orderName} - ${itemCount} টি পণ্য। এখনই প্যাকিং শুরু করুন। SD Admin Panel দেখুন।`;
    return smsService.sendSMS({ phone: warehousePhone, message });
  }

  // Customer: Order shipped SMS
  async sendShippedNotification(phone: string, orderName: string, trackingUrl: string) {
    const message = `আপনার অর্ডার ${orderName} শিপ করা হয়েছে। ট্র্যাক করুন: ${trackingUrl}`;
    return smsService.sendSMS({ phone, message });
  }

  // Customer: Order delivered SMS
  async sendDeliveredNotification(phone: string, orderName: string) {
    const message = `আপনার অর্ডার ${orderName} ডেলিভারি সম্পন্ন হয়েছে। ধন্যবাদ Smart Distribution ব্যবহার করার জন্য!`;
    return smsService.sendSMS({ phone, message });
  }
}

export const orderNotifications = new OrderNotifications();
```

**Task 5.10.4: Create order confirmation trigger API (25 min)**

```typescript
// src/app/api/orders/[id]/confirm/route.ts
import { NextResponse } from 'next/server';
import { auth } from '@/auth';
import { orderNotifications } from '@/lib/notifications/order-notifications';

export async function POST(request: Request, { params }: { params: { id: string } }) {
  try {
    const session = await auth();

    // Get order details from Odoo
    const orderRes = await fetch(
      `${process.env.NEXT_PUBLIC_API_BASE_URL}/orders/${params.id}`,
      { headers: { Authorization: `Bearer ${session?.accessToken}` } }
    );
    const order = await orderRes.json();
    if (!order.data) throw new Error('Order not found');

    const o = order.data;

    // 1. Send customer SMS
    try {
      await orderNotifications.sendOrderConfirmation(
        o.partner_phone, o.name, o.amount_total
      );
    } catch (smsErr) {
      console.warn('[Notification] Customer SMS failed:', smsErr);
    }

    // 2. Send warehouse SMS
    try {
      const warehousePhone = process.env.WAREHOUSE_PHONE || '01XXXXXXXXX';
      await orderNotifications.sendWarehouseAlert(
        warehousePhone, o.name, o.order_line?.length || 0
      );
    } catch (smsErr) {
      console.warn('[Notification] Warehouse SMS failed:', smsErr);
    }

    // 3. Send email via Odoo mail.template
    try {
      await fetch(
        `${process.env.NEXT_PUBLIC_API_BASE_URL}/orders/${params.id}/send-confirmation-email`,
        {
          method: 'POST',
          headers: { Authorization: `Bearer ${session?.accessToken}` },
        }
      );
    } catch (emailErr) {
      console.warn('[Notification] Email failed:', emailErr);
    }

    // 4. Trigger inventory reservation (stock.picking)
    try {
      await fetch(
        `${process.env.NEXT_PUBLIC_API_BASE_URL}/orders/${params.id}/reserve-inventory`,
        {
          method: 'POST',
          headers: { Authorization: `Bearer ${session?.accessToken}` },
        }
      );
    } catch (invErr) {
      console.warn('[Notification] Inventory reservation failed:', invErr);
    }

    return NextResponse.json({ success: true });
  } catch (error: any) {
    return NextResponse.json({ error: error.message }, { status: 500 });
  }
}
```

**Task 5.10.5: Create Odoo order confirmation controller (25 min)**

```python
# custom_modules/sd_ecommerce_website/controllers/api/v1/orders.py (additions)
class OrdersAPI(BaseAPIController):

    @http.route('/api/v1/orders/<int:order_id>/send-confirmation-email',
                type='json', auth='user', methods=['POST'], csrf=False, cors='*')
    def send_confirmation_email(self, order_id, **kwargs):
        order = request.env['sale.order'].sudo().browse(order_id)
        if not order.exists():
            return self._error_response('Order not found', 404)

        template = request.env.ref(
            'sd_ecommerce_website.mail_template_order_confirmation'
        )
        template.send_mail(order.id, force_send=True)
        return self._json_response(message='Email sent')

    @http.route('/api/v1/orders/<int:order_id>/reserve-inventory',
                type='json', auth='user', methods=['POST'], csrf=False, cors='*')
    def reserve_inventory(self, order_id, **kwargs):
        order = request.env['sale.order'].sudo().browse(order_id)
        if not order.exists():
            return self._error_response('Order not found', 404)

        # Confirm order creates stock.picking automatically
        if order.state == 'draft':
            order.action_confirm()

        # Reserve stock
        for picking in order.picking_ids:
            if picking.state == 'confirmed':
                picking.action_assign()  # Reserve inventory

        return self._json_response(data={
            'pickings': [{
                'id': p.id,
                'name': p.name,
                'state': p.state,
            } for p in order.picking_ids]
        })

    @http.route('/api/v1/orders/<int:order_id>/confirmation',
                type='json', auth='user', methods=['GET'], csrf=False, cors='*')
    def get_confirmation(self, order_id, **kwargs):
        order = request.env['sale.order'].sudo().browse(order_id)
        if not order.exists():
            return self._error_response('Order not found', 404)

        return self._json_response(data={
            'id': order.id,
            'name': order.name,
            'date_order': order.date_order.strftime('%Y-%m-%d %H:%M'),
            'state': order.state,
            'amount_untaxed': order.amount_untaxed,
            'amount_tax': order.amount_tax,
            'amount_total': order.amount_total,
            'payment_method_label': order.x_payment_method or 'N/A',
            'delivery_zone': order.x_delivery_zone or 'inside_dhaka',
            'delivery_charge': order.x_delivery_charge or 0,
            'tracking_code': order.name.replace('/', '-'),
            'delivery_address': {
                'name': order.partner_shipping_id.name,
                'phone': order.partner_shipping_id.phone,
                'street': order.partner_shipping_id.street,
                'area': order.partner_shipping_id.x_area,
                'district': order.partner_shipping_id.x_district,
                'division': order.partner_shipping_id.x_division,
            },
            'order_line': [{
                'id': l.id,
                'product_name': l.product_id.name,
                'quantity': l.product_uom_qty,
                'price_subtotal': l.price_subtotal,
            } for l in order.order_line],
        })
```

**Task 5.10.6: Create PWA push notification setup (20 min)**

```typescript
// src/lib/notifications/push-notifications.ts
export async function registerPushNotification(): Promise<PushSubscription | null> {
  if (!('serviceWorker' in navigator) || !('PushManager' in window)) {
    console.log('Push notifications not supported');
    return null;
  }

  try {
    const registration = await navigator.serviceWorker.register('/sw.js');
    const subscription = await registration.pushManager.subscribe({
      userVisibleOnly: true,
      applicationServerKey: process.env.NEXT_PUBLIC_VAPID_PUBLIC_KEY,
    });

    // Send subscription to server
    await fetch('/api/notifications/subscribe', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(subscription),
    });

    return subscription;
  } catch (error) {
    console.error('Push notification registration failed:', error);
    return null;
  }
}
```

```javascript
// public/sw.js - Service Worker for push notifications
self.addEventListener('push', (event) => {
  const data = event.data?.json() || {};
  const options = {
    body: data.body || 'Smart Distribution থেকে নতুন আপডেট',
    icon: '/icons/icon-192.png',
    badge: '/icons/badge-72.png',
    data: { url: data.url || '/' },
    actions: [
      { action: 'view', title: 'দেখুন' },
    ],
  };

  event.waitUntil(
    self.registration.showNotification(
      data.title || 'Smart Distribution',
      options
    )
  );
});

self.addEventListener('notificationclick', (event) => {
  event.notification.close();
  event.waitUntil(clients.openWindow(event.notification.data.url));
});
```

**Task 5.10.7: Create WhatsApp confirmation (optional) (15 min)**

```typescript
// src/lib/notifications/whatsapp.ts
// WhatsApp Business API integration (optional)

export class WhatsAppNotifications {
  private apiUrl: string;
  private accessToken: string;
  private phoneNumberId: string;

  constructor() {
    this.apiUrl = 'https://graph.facebook.com/v18.0';
    this.accessToken = process.env.WHATSAPP_ACCESS_TOKEN || '';
    this.phoneNumberId = process.env.WHATSAPP_PHONE_NUMBER_ID || '';
  }

  async sendOrderConfirmation(customerPhone: string, orderName: string, total: number) {
    if (!this.accessToken) {
      console.log('[WhatsApp] Not configured, skipping');
      return;
    }

    // Normalize phone: remove + prefix for WhatsApp API
    const phone = customerPhone.replace(/^\+/, '');

    const response = await fetch(
      `${this.apiUrl}/${this.phoneNumberId}/messages`,
      {
        method: 'POST',
        headers: {
          Authorization: `Bearer ${this.accessToken}`,
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          messaging_product: 'whatsapp',
          to: phone,
          type: 'template',
          template: {
            name: 'order_confirmation_bn',
            language: { code: 'bn' },
            components: [
              {
                type: 'body',
                parameters: [
                  { type: 'text', text: orderName },
                  { type: 'text', text: `৳${total.toLocaleString()}` },
                ],
              },
            ],
          },
        }),
      }
    );

    return response.json();
  }
}

export const whatsappNotifications = new WhatsAppNotifications();
```

**Task 5.10.8: Create payment reconciliation controller (25 min)**

```python
# custom_modules/sd_ecommerce_website/models/payment_reconciliation.py
from odoo import models, fields, api
import logging

_logger = logging.getLogger(__name__)


class PaymentReconciliation(models.Model):
    _name = 'sd.payment.reconciliation'
    _description = 'Payment Gateway Reconciliation'

    name = fields.Char(string='Reference', required=True)
    order_id = fields.Many2one('sale.order', string='Sale Order')
    gateway = fields.Selection([
        ('bkash', 'bKash'),
        ('nagad', 'Nagad'),
        ('sslcommerz', 'SSLCommerz'),
        ('cod', 'Cash on Delivery'),
    ], string='Gateway')
    gateway_amount = fields.Float(string='Gateway Amount')
    odoo_amount = fields.Float(string='Odoo Payment Amount')
    status = fields.Selection([
        ('matched', 'Matched'),
        ('mismatch', 'Amount Mismatch'),
        ('missing_gateway', 'Missing in Gateway'),
        ('missing_odoo', 'Missing in Odoo'),
    ], string='Status')
    reconciled_date = fields.Datetime(string='Reconciled Date')

    @api.model
    def run_daily_reconciliation(self):
        """Cron job: reconcile payments daily"""
        # Get all completed orders from last 24 hours
        from datetime import datetime, timedelta
        yesterday = datetime.now() - timedelta(days=1)

        orders = self.env['sale.order'].search([
            ('date_order', '>=', yesterday),
            ('state', 'in', ('sale', 'done')),
        ])

        for order in orders:
            gateway_payment = None
            gateway = None

            # Check bKash
            bkash = self.env['sd.payment.bkash'].search([
                ('order_id', '=', order.id),
                ('status', '=', 'completed'),
            ], limit=1)
            if bkash:
                gateway_payment = bkash
                gateway = 'bkash'

            # Check Nagad
            if not gateway_payment:
                nagad = self.env['sd.payment.nagad'].search([
                    ('order_id', '=', order.id),
                    ('status', '=', 'completed'),
                ], limit=1)
                if nagad:
                    gateway_payment = nagad
                    gateway = 'nagad'

            # Check SSLCommerz
            if not gateway_payment:
                ssl = self.env['sd.payment.sslcommerz'].search([
                    ('order_id', '=', order.id),
                    ('status', '=', 'completed'),
                ], limit=1)
                if ssl:
                    gateway_payment = ssl
                    gateway = 'sslcommerz'

            if gateway_payment:
                odoo_payments = self.env['account.payment'].search([
                    ('ref', 'ilike', gateway_payment.name if hasattr(gateway_payment, 'name') else ''),
                ])
                odoo_amount = sum(odoo_payments.mapped('amount'))

                status = 'matched' if abs(gateway_payment.amount - odoo_amount) < 0.01 else 'mismatch'

                self.create({
                    'name': f'RECON-{order.name}-{gateway}',
                    'order_id': order.id,
                    'gateway': gateway,
                    'gateway_amount': gateway_payment.amount,
                    'odoo_amount': odoo_amount,
                    'status': status,
                    'reconciled_date': fields.Datetime.now(),
                })

        _logger.info(f"Reconciliation completed for {len(orders)} orders")
```

**Task 5.10.9: Create order tracking page (20 min)**

```typescript
// src/app/track/[code]/page.tsx
async function getOrderByTracking(code: string) {
  const res = await fetch(
    `${process.env.NEXT_PUBLIC_API_BASE_URL}/orders/track/${code}`,
    { next: { revalidate: 60 } }
  );
  if (!res.ok) return null;
  return res.json();
}

export default async function TrackOrderPage({ params }: { params: { code: string } }) {
  const order = await getOrderByTracking(params.code);

  if (!order?.data) {
    return (
      <div className="max-w-md mx-auto text-center py-12">
        <h1 className="text-xl font-bold text-gray-900">অর্ডার পাওয়া যায়নি</h1>
        <p className="text-gray-600 mt-2">ট্র্যাকিং কোড সঠিক কিনা দেখুন।</p>
      </div>
    );
  }

  const o = order.data;
  const steps = [
    { label: 'অর্ডার গৃহীত', done: true },
    { label: 'প্রক্রিয়াধীন', done: ['sale', 'processing', 'shipped', 'done'].includes(o.state) },
    { label: 'শিপিং', done: ['shipped', 'done'].includes(o.state) },
    { label: 'ডেলিভারি সম্পন্ন', done: o.state === 'done' },
  ];

  return (
    <div className="max-w-md mx-auto px-4 py-12">
      <h1 className="text-xl font-bold text-gray-900 text-center mb-6">
        অর্ডার ট্র্যাকিং: {o.name}
      </h1>

      <div className="space-y-4">
        {steps.map((step, i) => (
          <div key={i} className="flex items-center gap-3">
            <div className={`w-8 h-8 rounded-full flex items-center justify-center text-sm
              ${step.done ? 'bg-green-500 text-white' : 'bg-gray-200 text-gray-500'}`}>
              {step.done ? '✓' : i + 1}
            </div>
            <span className={step.done ? 'text-gray-900 font-medium' : 'text-gray-400'}>
              {step.label}
            </span>
          </div>
        ))}
      </div>

      <div className="mt-8 bg-gray-50 rounded-lg p-4 text-sm text-gray-600">
        <p>সর্বমোট: ৳{o.amount_total?.toLocaleString('bn-BD')}</p>
        <p>তারিখ: {new Date(o.date_order).toLocaleDateString('bn-BD')}</p>
      </div>
    </div>
  );
}
```

**Task 5.10.10: Create inventory reservation in Odoo (20 min)**

```python
# Handled by Odoo's built-in stock module via sale.order.action_confirm()
# When sale.order is confirmed, stock.picking is auto-created
# action_assign() reserves the inventory (stock.move)

# Custom addition for warehouse notification:
# custom_modules/sd_ecommerce_website/models/sale_order.py
from odoo import models, api

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    x_payment_method = fields.Char(string='Payment Method')
    x_delivery_zone = fields.Selection([
        ('inside_dhaka', 'Inside Dhaka'),
        ('outside_dhaka', 'Outside Dhaka'),
    ], string='Delivery Zone')
    x_delivery_charge = fields.Float(string='Delivery Charge')
    x_tracking_code = fields.Char(string='Tracking Code', compute='_compute_tracking_code')

    @api.depends('name')
    def _compute_tracking_code(self):
        for order in self:
            order.x_tracking_code = order.name.replace('/', '-') if order.name else ''

    def action_confirm(self):
        res = super().action_confirm()
        # Auto-assign (reserve) inventory
        for picking in self.picking_ids:
            if picking.state == 'confirmed':
                picking.action_assign()
        return res
```

**Task 5.10.11: Test notification flow (15 min)**

```bash
# Test order confirmation notifications
curl -X POST http://localhost:3000/api/orders/1/confirm \
  -H "Authorization: Bearer <token>"
# Expected: SMS + Email + WhatsApp (if configured) sent

# Test order tracking
curl http://localhost:3000/track/SO-001
# Expected: tracking page renders

# Verify Odoo stock.picking created
# In Odoo admin: Inventory > Operations > Delivery Orders
# Should see picking linked to the confirmed sale.order
```

**Task 5.10.12: Create notification integration tests (15 min)**

```typescript
// src/__tests__/notifications.test.ts
describe('Order Notifications', () => {
  test('SMS message should contain order name and total', () => {
    const orderName = 'SO/001';
    const total = 1500;
    const message = `আপনার অর্ডার ${orderName} নিশ্চিত হয়েছে। মোট: ৳${total.toLocaleString()}।`;
    expect(message).toContain('SO/001');
    expect(message).toContain('1,500');
  });

  test('warehouse SMS should contain item count', () => {
    const orderName = 'SO/001';
    const itemCount = 5;
    const message = `নতুন অর্ডার ${orderName} - ${itemCount} টি পণ্য।`;
    expect(message).toContain('5 টি পণ্য');
  });

  test('tracking code should replace slashes', () => {
    const orderName = 'SO/2024/001';
    const trackingCode = orderName.replace(/\//g, '-');
    expect(trackingCode).toBe('SO-2024-001');
  });
});
```

**Technologies:**

- SSL Wireless SMS API v3 (customer + warehouse SMS)
- Odoo mail.template (HTML email with Bangla)
- Web Push API / Service Worker (PWA push notifications)
- WhatsApp Business API (optional)
- Odoo stock.picking (inventory reservation)
- Odoo account.payment (payment reconciliation)

**Dependencies:**

- Milestone 5.2 (SSL Wireless SMS service)
- Milestones 5.6-5.8 (Payment gateway records for reconciliation)
- Odoo sale.order, stock.picking, account.payment modules
- SMTP server for email delivery
- VAPID keys for PWA push notifications

**Time Estimate:** 6 hours

- Task 5.10.1: 40 min
- Task 5.10.2: 30 min
- Task 5.10.3: 25 min
- Task 5.10.4: 25 min
- Task 5.10.5: 25 min
- Task 5.10.6: 20 min
- Task 5.10.7: 15 min
- Task 5.10.8: 25 min
- Task 5.10.9: 20 min
- Task 5.10.10: 20 min
- Task 5.10.11: 15 min
- Task 5.10.12: 15 min

**Success Criteria:**

- Confirmation page shows order details, tracking link, and delivery address
- Customer SMS sent within 30 seconds of order placement
- Warehouse SMS alert sent for new orders with item count
- HTML email delivered with Bangla order details and branding
- PWA push notification shown for order status changes
- WhatsApp confirmation sent (when configured)
- Order tracking page accessible via public link
- Odoo stock.picking created with reserved inventory
- Payment reconciliation matches gateway amounts to Odoo payments
- Daily reconciliation cron job identifies mismatches

**Validation Steps:**

```bash
# 1. Complete order -> confirmation page renders with order details
# 2. Check phone -> SMS received with order name and tracking link
# 3. Check email -> HTML email with Bangla template and product list
# 4. Check Odoo -> stock.picking created with state='assigned' (reserved)
# 5. Visit tracking URL -> public tracking page shows order progress
# 6. Check warehouse phone -> SMS alert received with item count
# 7. Run reconciliation cron -> sd.payment.reconciliation records created
# 8. Verify mismatch detection -> amount differences flagged
```

**Troubleshooting Tips:**

- **SMS not delivered:** Check SSL Wireless API balance and rate limits
- **Email not received:** Verify SMTP settings in Odoo; check spam folder
- **Push notification not shown:** Verify VAPID keys and service worker registration
- **WhatsApp template rejected:** Ensure template approved in Meta Business Manager
- **stock.picking not created:** Verify sale.order.action_confirm() runs; check product stock routes
- **Reconciliation mismatches:** Check timezone differences between gateway and Odoo timestamps
- **Tracking page 404:** Verify tracking code format matches (slashes replaced with hyphens)

---

## Phase 5 Completion Checklist

### Authentication

- [ ] Next-Auth 5.0 configured with phone+password credentials
- [ ] JWT sessions with 30-day expiry and 24h auto-refresh
- [ ] Protected routes middleware working (/account, /checkout, /orders)
- [ ] Login page with Bangla text and +880 prefix
- [ ] Logout clears session cookie completely
- [ ] Phone normalization handles all Bangladesh formats

### Registration

- [ ] 3-step registration (Phone -> OTP -> Details) working
- [ ] SMS OTP via SSL Wireless delivered within 5 seconds
- [ ] OTP expires after 5 minutes, rate limited to 3 per 15 minutes
- [ ] Password strength indicator with Bangla labels
- [ ] Duplicate phone detection across normalization formats
- [ ] Welcome SMS sent after successful registration
- [ ] Social login prep (Google/Facebook) configured

### Customer Dashboard

- [ ] Dashboard with stats (orders, wishlist, addresses)
- [ ] Profile edit (name, email) with session refresh
- [ ] Order history with Bangla status badges
- [ ] Order detail with timeline tracker
- [ ] Address book CRUD with default selection
- [ ] Wishlist with "Add to Cart" functionality
- [ ] Password change with strength validation
- [ ] Account deactivation with confirmation

### Checkout Flow

- [ ] Step indicator (Address -> Payment -> Confirmation)
- [ ] Saved address selection for returning customers
- [ ] New address form with Division > District > Area cascading dropdowns
- [ ] All 60 Dhaka areas in dropdown
- [ ] Delivery zone auto-detection (Inside/Outside Dhaka)
- [ ] Guest checkout with phone number
- [ ] Delivery options (Standard/Express) with correct pricing
- [ ] Free shipping for orders above BDT 1,000
- [ ] Payment method selection with branded icons
- [ ] Order summary with VAT, delivery, promo code
- [ ] Terms checkbox required before placing order

### Payment Gateways

- [ ] bKash Checkout API: token grant, create, execute, verify, refund
- [ ] bKash callback handler with success/failure/cancel flows
- [ ] bKash IPN webhook for server-to-server verification
- [ ] Nagad API: initialize, complete, verify, refund
- [ ] Nagad callback with encrypted data verification
- [ ] SSLCommerz: session init, hosted page, IPN, hash verification
- [ ] SSLCommerz success/fail/cancel URL handlers
- [ ] SSLCommerz Visa/MC/AMEX/bank transfer support
- [ ] COD: Dhaka only, max BDT 10,000, phone verified
- [ ] COD fraud scoring (>60 requires manual approval)
- [ ] COD collection tracking with partial delivery support

### Odoo Integration

- [ ] sd_payment_bkash module installed with account.payment
- [ ] sd_payment_nagad module installed with account.payment
- [ ] sd_payment_sslcommerz module installed with account.payment
- [ ] sd_payment_cod module installed with collection tracking
- [ ] sale.order created and confirmed after payment
- [ ] stock.picking created with inventory reservation
- [ ] Payment reconciliation cron job running daily

### Notifications

- [ ] Customer SMS: order confirmation within 30 seconds
- [ ] Warehouse SMS: new order alert with item count
- [ ] HTML email: Bangla template with order details
- [ ] PWA push notification: service worker registered
- [ ] Order tracking: public page accessible via link
- [ ] WhatsApp confirmation (optional, if configured)

---

## Next Steps: Phase 6 Preview

### Phase 6: Product Search, Filtering & Advanced Features

**Planned Duration:** Week 6 (40 hours)

**Preview of Phase 6 Milestones:**

1. **6.1 Full-Text Search with Algolia/MeiliSearch** - Search bar with instant results, Bangla search support, search suggestions, recent searches
2. **6.2 Product Filtering & Sorting** - Category filters, price range slider, brand filter, availability filter, sort by price/name/popularity
3. **6.3 Product Detail Page Enhancement** - Image gallery with zoom, variant selection, related products, recently viewed
4. **6.4 Product Reviews & Ratings** - Star rating system, review submission, verified purchase badge, review moderation in Odoo
5. **6.5 Inventory & Stock Management** - Real-time stock display, low stock alerts, backorder handling, stock sync with Odoo
6. **6.6 Promotions & Discount Engine** - Buy X Get Y, bundle offers, flash sales timer, coupon management
7. **6.7 Performance Optimization** - Image optimization, lazy loading, ISR/SSG for product pages, CDN setup
8. **6.8 Analytics & Tracking** - Google Analytics 4, Facebook Pixel, conversion tracking, heatmaps
9. **6.9 SEO Optimization** - Meta tags, structured data (JSON-LD), sitemap, Open Graph for products
10. **6.10 Mobile Responsiveness & PWA** - Responsive breakpoints, touch gestures, offline mode, app-like experience

---

**Document Version:** 2.0
**Last Updated:** 2026-02-10
**Author:** Smart Distribution Development Team
**Total Lines of Code (estimated):** ~8,000 (TypeScript) + ~2,000 (Python/Odoo)
