# Search Results Page Specification

## Smart Distribution E-Commerce Platform

**Document ID:** FED-SRS-035  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Frontend Development Team  
**Status:** Draft  

---

## Table of Contents

1. [Page Overview](#1-page-overview)
2. [Search Interface](#2-search-interface)
3. [Results Display](#3-results-display)
4. [Search Features](#4-search-features)

---

## 1. Page Overview

### 1.1 Purpose

Enable users to search for products across the catalog with intelligent suggestions and filtering.

### 1.2 URL

```
/search?q={query}&category={category}&sort={sort}&page={page}
```

---

## 2. Search Interface

### 2.1 Search Input

```typescript
function SearchInput() {
  const [query, setQuery] = useState('');
  const [suggestions, setSuggestions] = useState<Suggestion[]>([]);
  const [isOpen, setIsOpen] = useState(false);
  const router = useRouter();
  
  const debouncedSearch = useDebouncedCallback(async (value: string) => {
    if (value.length > 2) {
      const results = await getSearchSuggestions(value);
      setSuggestions(results);
      setIsOpen(true);
    }
  }, 300);
  
  const handleSubmit = (e: FormEvent) => {
    e.preventDefault();
    if (query.trim()) {
      router.push(`/search?q=${encodeURIComponent(query)}`);
      setIsOpen(false);
    }
  };
  
  return (
    <div className="relative">
      <form onSubmit={handleSubmit}>
        <div className="relative">
          <Search className="absolute left-3 top-1/2 -translate-y-1/2 h-5 w-5 text-gray-400" />
          <Input
            type="search"
            placeholder="Search products..."
            className="pl-10"
            value={query}
            onChange={(e) => {
              setQuery(e.target.value);
              debouncedSearch(e.target.value);
            }}
            onFocus={() => query.length > 2 && setIsOpen(true)}
          />
        </div>
      </form>
      
      {/* Autocomplete Dropdown */}
      {isOpen && suggestions.length > 0 && (
        <div className="absolute top-full left-0 right-0 mt-1 bg-white border rounded-lg shadow-lg z-50">
          {/* Products */}
          {suggestions.products.length > 0 && (
            <div className="p-2">
              <p className="text-xs text-gray-500 px-3 py-1">Products</p>
              {suggestions.products.map((product) => (
                <Link
                  key={product.id}
                  href={`/products/${product.slug}`}
                  className="flex items-center gap-3 px-3 py-2 hover:bg-gray-100"
                  onClick={() => setIsOpen(false)}
                >
                  <img src={product.image} alt="" className="w-10 h-10 object-cover rounded" />
                  <div>
                    <p className="font-medium">{product.name}</p>
                    <p className="text-sm text-gray-500">৳{product.price}</p>
                  </div>
                </Link>
              ))}
            </div>
          )}
          
          {/* Categories */}
          {suggestions.categories.length > 0 && (
            <div className="border-t p-2">
              <p className="text-xs text-gray-500 px-3 py-1">Categories</p>
              {suggestions.categories.map((category) => (
                <Link
                  key={category.id}
                  href={`/categories/${category.slug}?q=${query}`}
                  className="flex items-center gap-3 px-3 py-2 hover:bg-gray-100"
                >
                  <Folder className="h-5 w-5 text-gray-400" />
                  <span>{category.name}</span>
                </Link>
              ))}
            </div>
          )}
          
          {/* Search History */}
          {suggestions.history.length > 0 && (
            <div className="border-t p-2">
              <p className="text-xs text-gray-500 px-3 py-1">Recent Searches</p>
              {suggestions.history.map((term, index) => (
                <button
                  key={index}
                  onClick={() => {
                    setQuery(term);
                    router.push(`/search?q=${encodeURIComponent(term)}`);
                  }}
                  className="flex items-center gap-3 w-full px-3 py-2 hover:bg-gray-100 text-left"
                >
                  <Clock className="h-4 w-4 text-gray-400" />
                  <span>{term}</span>
                </button>
              ))}
            </div>
          )}
        </div>
      )}
    </div>
  );
}
```

### 2.2 Mobile Full-Screen Search

```typescript
function MobileSearch({ isOpen, onClose }: MobileSearchProps) {
  const [query, setQuery] = useState('');
  
  return (
    <AnimatePresence>
      {isOpen && (
        <motion.div
          initial={{ opacity: 0, y: -20 }}
          animate={{ opacity: 1, y: 0 }}
          exit={{ opacity: 0, y: -20 }}
          className="fixed inset-0 bg-white z-50"
        >
          <div className="flex items-center gap-4 p-4 border-b">
            <Search className="h-5 w-5 text-gray-400" />
            <input
              autoFocus
              type="search"
              placeholder="Search products..."
              className="flex-1 outline-none"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
            />
            <button onClick={onClose}>
              <X className="h-6 w-6" />
            </button>
          </div>
          
          <div className="p-4">
            {/* Popular searches */}
            <section>
              <h3 className="font-semibold mb-3">Popular Searches</h3>
              <div className="flex flex-wrap gap-2">
                {['Nannys diapers', 'SmartCare wipes', 'Air freshener'].map((term) => (
                  <button
                    key={term}
                    className="px-4 py-2 bg-gray-100 rounded-full text-sm"
                    onClick={() => setQuery(term)}
                  >
                    {term}
                  </button>
                ))}
              </div>
            </section>
          </div>
        </motion.div>
      )}
    </AnimatePresence>
  );
}
```

---

## 3. Results Display

### 3.1 Search Results Page

```typescript
interface SearchResultsData {
  query: string;
  totalResults: number;
  products: Product[];
  categories: Category[];
  relatedQueries: string[];
  filters: SearchFilters;
}

function SearchResultsPage({ searchParams }: { searchParams: { q: string } }) {
  const query = searchParams.q;
  const { data, isLoading } = useSearchResults(query);
  
  if (isLoading) return <SearchSkeleton />;
  
  if (data.totalResults === 0) {
    return <NoResults query={query} suggestions={data.relatedQueries} />;
  }
  
  return (
    <div className="container mx-auto py-8">
      {/* Search Header */}
      <div className="mb-6">
        <h1 className="text-xl font-semibold">
          Search results for "{query}"
        </h1>
        <p className="text-gray-500">
          {data.totalResults} products found
        </p>
      </div>
      
      {/* Did you mean */}
      {data.relatedQueries.length > 0 && (
        <div className="mb-6">
          <p className="text-gray-600">
            Did you mean:{" "}
            {data.relatedQueries.map((term, index) => (
              <React.Fragment key={term}>
                <Link 
                  href={`/search?q=${encodeURIComponent(term)}`}
                  className="text-blue-600 hover:underline"
                >
                  {term}
                </Link>
                {index < data.relatedQueries.length - 1 && ", "}
              </React.Fragment>
            ))}
          </p>
        </div>
      )}
      
      {/* Results Grid */}
      <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4">
        {data.products.map((product) => (
          <ProductCard key={product.id} product={product} />
        ))}
      </div>
      
      {/* Pagination */}
      {data.totalResults > 24 && (
        <Pagination 
          total={data.totalResults} 
          pageSize={24}
        />
      )}
    </div>
  );
}
```

### 3.2 No Results State

```typescript
function NoResults({ query, suggestions }: NoResultsProps) {
  return (
    <div className="text-center py-16">
      <SearchX className="mx-auto h-16 w-16 text-gray-300" />
      <h2 className="mt-4 text-xl font-semibold">
        No results found for "{query}"
      </h2>
      <p className="mt-2 text-gray-500">
        Try checking your spelling or use different keywords
      </p>
      
      {suggestions.length > 0 && (
        <div className="mt-8">
          <p className="text-gray-600">Popular searches:</p>
          <div className="flex flex-wrap justify-center gap-2 mt-4">
            {suggestions.map((term) => (
              <Link
                key={term}
                href={`/search?q=${encodeURIComponent(term)}`}
                className="px-4 py-2 bg-gray-100 rounded-full text-sm hover:bg-gray-200"
              >
                {term}
              </Link>
            ))}
          </div>
        </div>
      )}
      
      <Button className="mt-8" asChild>
        <Link href="/products">Browse All Products</Link>
      </Button>
    </div>
  );
}
```

---

## 4. Search Features

### 4.1 Advanced Search

```typescript
interface AdvancedSearchParams {
  query: string;
  category?: string;
  priceMin?: number;
  priceMax?: number;
  rating?: number;
  inStock?: boolean;
  onSale?: boolean;
  sort: 'relevance' | 'price_asc' | 'price_desc' | 'rating' | 'newest';
}

function AdvancedSearch() {
  const [params, setParams] = useState<AdvancedSearchParams>({
    query: '',
    sort: 'relevance',
  });
  
  return (
    <div className="space-y-4">
      <Input
        placeholder="Search..."
        value={params.query}
        onChange={(e) => setParams({ ...params, query: e.target.value })}
      />
      
      <Select
        value={params.category}
        onValueChange={(v) => setParams({ ...params, category: v })}
      >
        <option value="">All Categories</option>
        <option value="baby-care">Baby Care</option>
        <option value="household">Household</option>
      </Select>
      
      <div className="flex gap-4">
        <Input
          type="number"
          placeholder="Min price"
          value={params.priceMin}
          onChange={(e) => setParams({ ...params, priceMin: Number(e.target.value) })}
        />
        <Input
          type="number"
          placeholder="Max price"
          value={params.priceMax}
          onChange={(e) => setParams({ ...params, priceMax: Number(e.target.value) })}
        />
      </div>
      
      <Button onClick={() => executeSearch(params)}>
        Search
      </Button>
    </div>
  );
}
```

### 4.2 Search Analytics

```typescript
// Track search queries for analytics
function trackSearch(query: string, resultsCount: number) {
  gtag('event', 'search', {
    search_term: query,
    results_count: resultsCount,
  });
}

// Track product clicks from search
function trackSearchProductClick(productId: string, position: number) {
  gtag('event', 'select_item', {
    item_list_name: 'Search Results',
    items: [{ item_id: productId, index: position }],
  });
}
```
