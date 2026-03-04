# PERFORMANCE TESTING PLAN AND SCRIPTS
## Smart Distribution ERP Implementation
### TEST-005 | Phase 4: Testing & Quality Assurance

---

**Document Control**
| Attribute | Details |
|-----------|---------|
| Document ID | TEST-005 |
| Version | 1.0 |
| Status | Draft |
| Author | Lead QA Engineer / Performance Test Specialist |
| Date | February 03, 2026 |
| Classification | Internal - Confidential |
| Review Cycle | Bi-weekly during testing phase |

---

## TABLE OF CONTENTS

1. [Executive Summary](#1-executive-summary)
2. [Performance Testing Objectives](#2-performance-testing-objectives)
3. [Performance Test Scenarios](#3-performance-test-scenarios)
4. [Performance Test Scripts](#4-performance-test-scripts)
5. [Performance Benchmarks](#5-performance-benchmarks)
6. [Performance Metrics Collection](#6-performance-metrics-collection)
7. [Performance Test Environment](#7-performance-test-environment)
8. [Performance Issues Remediation](#8-performance-issues-remediation)
9. [Performance Test Report Format](#9-performance-test-report-format)
10. [Appendices](#10-appendices)

---

## 1. EXECUTIVE SUMMARY

### 1.1 Purpose

This Performance Testing Plan defines the comprehensive strategy, methodologies, tools, and scripts for validating the performance characteristics of the Smart Distribution ERP Implementation. The plan ensures the system meets the stringent performance requirements specified in the RFP, particularly supporting 70+ concurrent users with sub-second response times for critical business operations.

### 1.2 Scope

**In Scope:**
- Load testing for all critical business workflows (LC Management, Landing Cost, Inventory, Sales)
- Stress testing to identify system breaking points
- Endurance testing for 8+ hour sustained operations
- Database performance testing with 500+ SKUs and complex query scenarios
- API performance testing for internal and external integrations
- Report generation performance with large datasets
- Mobile/responsive performance for field sales operations

**Out of Scope:**
- Security penetration testing (covered in TEST-006)
- Third-party payment gateway performance (tested separately)
- External e-commerce platform integrations (tested via integration tests)

### 1.3 Performance Objectives Summary

| Metric | Target | Critical Threshold | Business Impact |
|--------|--------|-------------------|-----------------|
| Page Load Time | < 3 seconds | < 5 seconds | User productivity, adoption |
| Database Query Time | < 500ms | < 1 second | Transaction throughput |
| API Response Time | < 1 second | < 2 seconds | Integration reliability |
| Concurrent Users | 70+ | 100+ | Business scalability |
| System Uptime | 99.5% | 99.0% | Business continuity |
| Error Rate | < 0.1% | < 0.5% | Data integrity |

### 1.4 Key Business Processes to Test

1. **Import Operations:** LC creation, amendment, settlement workflows
2. **Landing Cost Calculation:** Complex multi-component cost allocation
3. **Inventory Management:** Multi-warehouse stock movements with batch tracking
4. **Sales Processing:** Order-to-cash with credit control checks
5. **Manufacturing:** BOM explosion and production planning
6. **Financial Reporting:** Month-end closing and VAT reporting

---

## 2. PERFORMANCE TESTING OBJECTIVES

### 2.1 Response Time Objectives

#### 2.1.1 Page Load Time Requirements

| Page Type | Target (p95) | Acceptable (p95) | Maximum (p99) |
|-----------|--------------|------------------|---------------|
| Login Page | < 1 second | < 2 seconds | < 3 seconds |
| Dashboard | < 2 seconds | < 3 seconds | < 5 seconds |
| Sales Order List | < 1.5 seconds | < 2.5 seconds | < 4 seconds |
| LC Form (Create) | < 2 seconds | < 3 seconds | < 5 seconds |
| Landing Cost Calc | < 3 seconds | < 5 seconds | < 8 seconds |
| Inventory Lookup | < 1 second | < 2 seconds | < 3 seconds |
| Report Viewer | < 5 seconds | < 8 seconds | < 15 seconds |

#### 2.1.2 Database Query Time Requirements

| Query Category | Target (p95) | Acceptable (p95) | Measurement Method |
|----------------|--------------|------------------|-------------------|
| Simple SELECT | < 50ms | < 100ms | PostgreSQL log |
| JOIN with 3 tables | < 200ms | < 500ms | EXPLAIN ANALYZE |
| Complex aggregation | < 500ms | < 1 second | Query planner |
| Report query | < 2 seconds | < 5 seconds | Application log |
| Search with filters | < 300ms | < 800ms | Application log |

#### 2.1.3 API Response Time Requirements

| API Endpoint | Target (p95) | Acceptable (p95) | Authentication |
|--------------|--------------|------------------|----------------|
| Authentication | < 500ms | < 1 second | Required |
| Read Operations | < 500ms | < 1 second | Required |
| Write Operations | < 1 second | < 2 seconds | Required |
| Bulk Import | < 10 seconds | < 30 seconds | Required |
| Report Generation | < 5 seconds | < 10 seconds | Required |

### 2.2 Throughput Objectives

| Metric | Target | Acceptable | Measurement Period |
|--------|--------|------------|-------------------|
| Requests per Second | 100+ | 50+ | 1 minute average |
| Sales Orders/Hour | 500+ | 300+ | Peak business hours |
| LC Operations/Day | 50+ | 30+ | Business day |
| Inventory Updates/Min | 200+ | 100+ | Continuous |
| Concurrent Sessions | 70+ | 50+ | Simultaneous |

### 2.3 Scalability Objectives

| Scenario | Users | Duration | Success Criteria |
|----------|-------|----------|------------------|
| Normal Load | 10-20 | Continuous | p95 response < 3s |
| Peak Load | 50-70 | 4 hours | p95 response < 5s |
| Stress Test | 100+ | 1 hour | No crashes, graceful degradation |
| Spike Test | 20 to 80 to 20 | 30 min | Recovery < 2 minutes |
| Endurance | 50 | 8 hours | Memory stable, no leaks |

### 2.4 Availability Objectives

| Metric | Target | Measurement Method |
|--------|--------|-------------------|
| System Uptime | 99.5% | Monitoring over 30 days |
| Planned Downtime | < 4 hours/month | Scheduled maintenance windows |
| Recovery Time | < 30 minutes | From failure detection |
| Error Rate | < 0.1% | 5xx responses / total requests |

---

## 3. PERFORMANCE TEST SCENARIOS

### 3.1 Load Testing Scenarios (10 Scenarios)

#### Scenario LT-001: Normal Load Testing
**Objective:** Validate system performance under expected daily load

| Attribute | Value |
|-----------|-------|
| Concurrent Users | 10-20 |
| Duration | 2 hours |
| Ramp-up Time | 5 minutes |
| Think Time | 3-5 seconds between actions |

**User Distribution:**
- Sales Users: 30% (create quotations, check inventory)
- Warehouse Users: 25% (GRN processing, stock transfers)
- Finance Users: 20% (invoice processing, payments)
- Admin Users: 15% (reports, user management)
- Manufacturing Users: 10% (work orders, BoM operations)

**Test Steps:**
1. User logs in
2. Navigate to primary module
3. Perform 5-10 typical operations
4. Generate 1-2 reports
5. Logout

**Success Criteria:**
- Average response time < 2 seconds
- Error rate < 0.1%
- CPU utilization < 60%
- Memory utilization < 70%

---

#### Scenario LT-002: Peak Load Testing
**Objective:** Validate system during maximum expected concurrent usage

| Attribute | Value |
|-----------|-------|
| Concurrent Users | 50-70 |
| Duration | 4 hours |
| Ramp-up Time | 10 minutes |
| Think Time | 2-3 seconds between actions |

**User Distribution:**
- Sales Users: 35% (peak sales period simulation)
- Warehouse Users: 25% (morning receipt processing)
- Finance Users: 20% (end-of-day processing)
- Admin Users: 10%
- Manufacturing Users: 10%

**Critical Operations Under Test:**
1. Concurrent LC creation (5+ users simultaneously)
2. Landing cost calculations with 50+ line items
3. Multi-warehouse stock lookups
4. Complex report generation
5. Bulk inventory updates

**Success Criteria:**
- p95 response time < 5 seconds
- Error rate < 0.5%
- CPU utilization < 80%
- No database connection pool exhaustion

---

#### Scenario LT-003: Stress Testing
**Objective:** Identify system breaking point and behavior under extreme load

| Attribute | Value |
|-----------|-------|
| Concurrent Users | 100-150 |
| Duration | 1 hour |
| Ramp-up Time | 15 minutes |
| Think Time | 1-2 seconds between actions |

**Load Pattern:**
- Gradual increase: 20 to 50 to 100 to 150 users
- Sustained at each level: 10 minutes
- Monitor for degradation indicators

**Degradation Indicators:**
- Response time increases > 10x baseline
- Error rate exceeds 5%
- Memory usage exceeds 90%
- Database connections exhausted
- Application server crashes

**Success Criteria:**
- Graceful degradation observed
- System recovers after load reduction
- No data corruption
- Clear error messages for users

---

#### Scenario LT-004: Sustained Load (Endurance) Testing
**Objective:** Verify system stability over extended periods

| Attribute | Value |
|-----------|-------|
| Concurrent Users | 50 |
| Duration | 8 hours |
| Ramp-up Time | 5 minutes |
| Think Time | 3 seconds between actions |

**Monitoring Focus:**
- Memory leak detection
- Connection pool stability
- Log file growth
- Temporary file accumulation
- Database bloat

**Operations Cycle (repeated every 30 minutes):**
1. Create sales orders (20 orders)
2. Process deliveries (15 deliveries)
3. Generate invoices (15 invoices)
4. Run reports (5 reports)
5. LC operations (2 LCs)

**Success Criteria:**
- Memory usage stable (growth < 10%)
- Response time consistent throughout
- No connection leaks
- No resource exhaustion

---

#### Scenario LT-005: Spike Testing
**Objective:** Test system response to sudden traffic increases

| Attribute | Value |
|-----------|-------|
| Base Load | 20 users |
| Spike Load | 80 users |
| Spike Duration | 10 minutes |
| Recovery Period | 20 minutes |

**Spike Pattern:**
```
Users
 80 |        ___
 60 |       /   \
 40 |      /     \
 20 |____/       \_____
    |____________|____|_ Time
    0min        10min 30min
```

**Test Phases:**
1. Baseline: 20 users for 10 minutes
2. Spike: Rapid increase to 80 users (1 minute ramp)
3. Sustained Spike: 80 users for 10 minutes
4. Recovery: Return to 20 users, monitor for 20 minutes

**Success Criteria:**
- System handles spike without crashes
- Response time degrades gracefully (< 10x)
- Recovery to baseline performance < 2 minutes
- No errors after load normalizes

---

#### Scenario LT-006: Gradual Ramp Testing
**Objective:** Determine optimal capacity and identify performance inflection points

| Attribute | Value |
|-----------|-------|
| Start Users | 5 |
| End Users | 100 |
| Increment | 5 users every 5 minutes |
| Total Duration | ~2 hours |

**Measurement Points:**
- Record metrics at each 5-user increment
- Identify response time inflection points
- Note resource utilization trends

**Key Metrics per Increment:**
- Average response time
- p95 response time
- Error rate
- CPU/Memory usage
- Database active connections

**Deliverable:**
- Performance vs. Load curve
- Capacity recommendation report

---

#### Scenario LT-007: Login Storm Testing
**Objective:** Test authentication system under simultaneous login attempts

| Attribute | Value |
|-----------|-------|
| Concurrent Logins | 100 |
| Duration | 15 minutes |
| Pattern | Burst of simultaneous attempts |

**Test Sequence:**
1. Prepare 100 user credentials
2. Synchronize threads for simultaneous login
3. Measure login response times
4. Verify session creation
5. Test concurrent session handling

**Success Criteria:**
- 95% of logins successful within 5 seconds
- No session corruption
- Database connection pool handles load

---

#### Scenario LT-008: Report Generation Load
**Objective:** Test system performance during concurrent report generation

| Attribute | Value |
|-----------|-------|
| Concurrent Reports | 20 |
| Report Types | 5 different complex reports |
| Duration | 1 hour |

**Reports Under Test:**
1. Sales Analysis by Region (12 months data)
2. LC Aging Report (all open LCs)
3. Inventory Valuation Report (all warehouses)
4. VAT Summary Report (monthly)
5. Profitability by Product Category

**Success Criteria:**
- All reports generate successfully
- Average generation time < 30 seconds
- No impact on transactional operations

---

#### Scenario LT-009: Database-Intensive Operations
**Objective:** Validate database performance under heavy query load

| Attribute | Value |
|-----------|-------|
| Concurrent Queries | 50 |
| Query Mix | 70% read, 30% write |
| Duration | 2 hours |

**Query Types:**
- Complex inventory lookups with filters
- Sales order searches across date ranges
- Financial aggregations
- LC status queries
- Stock level calculations

**Success Criteria:**
- Average query time < 500ms
- No table locks > 5 seconds
- Index usage > 90%

---

#### Scenario LT-010: Mixed Workload Simulation
**Objective:** Simulate realistic mixed business operations

| Attribute | Value |
|-----------|-------|
| Concurrent Users | 60 |
| Duration | 4 hours |
| Workload Mix | Realistic business pattern |

**Transaction Mix:**
| Operation | Percentage | Frequency |
|-----------|------------|-----------|
| Sales Order Creation | 25% | Every 2 minutes |
| Inventory Lookup | 20% | Every 1.5 minutes |
| Invoice Processing | 15% | Every 3 minutes |
| LC Operations | 10% | Every 5 minutes |
| Report Viewing | 15% | Every 4 minutes |
| Dashboard Refresh | 10% | Every 1 minute |
| Stock Movement | 5% | Every 6 minutes |

---

### 3.2 Scenario-Based Testing (15 Scenarios)

#### Scenario SB-001: Sales Order Creation with Concurrent Users
**Objective:** Test sales order processing under concurrent load

**Prerequisites:**
- 500+ products in catalog
- 100+ customers in database
- Credit limits configured

**Test Steps:**
1. 20 concurrent users access Sales module
2. Each user creates sales orders with 5-10 line items
3. Credit limit checks execute concurrently
4. Stock availability validation runs
5. Orders are confirmed

**Performance Criteria:**
- Order creation: < 3 seconds
- Credit check: < 500ms
- Stock check: < 200ms
- Order confirmation: < 2 seconds

---

#### Scenario SB-002: Inventory Lookup with 10,000+ Products
**Objective:** Test inventory search performance with large dataset

**Dataset:**
- 10,000+ SKUs across 3 warehouses
- Multiple batch/lot numbers per product
- Expiry date tracking enabled

**Test Operations:**
1. Full product list loading
2. Search by product name (fuzzy search)
3. Filter by warehouse
4. Filter by batch number
5. Filter by expiry date range
6. Stock quantity aggregation

**Performance Criteria:**
- Initial list load: < 3 seconds
- Search results: < 1 second
- Filter application: < 500ms
- Export to Excel: < 10 seconds

---

#### Scenario SB-003: LC Creation with Complex Duty Structures
**Objective:** Test LC module performance with multi-component cost calculations

**Test Data:**
- LC Amount: $100,000 USD
- 20+ product lines
- Multiple duty categories
- Complex allocation methods

**Operations:**
1. Create LC header (bank details, supplier info)
2. Add 20 product lines
3. Calculate preliminary costs
4. Apply exchange rates
5. Calculate total landed cost
6. Save and validate

**Performance Criteria:**
- LC header save: < 2 seconds
- Product line addition: < 500ms each
- Cost calculation: < 3 seconds total
- Total save operation: < 5 seconds

---

#### Scenario SB-004: Landing Cost Calculation with 50+ Line Items
**Objective:** Test landing cost calculator with maximum complexity

**Test Data:**
- Shipment with 50+ different products
- 15+ cost components
- Multiple allocation methods (by value, weight, quantity)
- Bangladesh customs duty calculations

**Operations:**
1. Import shipment data
2. Apply FOB costs
3. Add freight and insurance
4. Calculate customs duties (Import, SD, VAT, AIT)
5. Add local charges
6. Allocate costs to each product
7. Generate landed cost report

**Performance Criteria:**
- Data import: < 5 seconds
- Cost calculation: < 5 seconds
- Allocation processing: < 3 seconds
- Report generation: < 5 seconds
- Total operation: < 20 seconds

---

#### Scenario SB-005: Dashboard Loading with Real-Time Data
**Objective:** Test dashboard performance with live data refresh

**Dashboard Components:**
- Sales KPIs (today, MTD, YTD)
- Inventory summary by warehouse
- Open LCs and their status
- Receivables aging
- Low stock alerts
- Recent transactions

**Test Operations:**
1. Initial dashboard load
2. Auto-refresh every 60 seconds
3. Manual refresh
4. Widget-level refresh
5. Multiple concurrent users (30+)

**Performance Criteria:**
- Initial load: < 3 seconds
- Auto-refresh: < 2 seconds
- Manual refresh: < 3 seconds
- Individual widget: < 1 second

---

#### Scenario SB-006: Report Generation with Large Datasets
**Objective:** Test report generation performance for year-end analysis

**Reports:**
1. Annual Sales Summary (12 months x 500+ products)
2. Inventory Movement Report (all transactions)
3. Financial Statement (all accounts)
4. LC Summary (all LCs for the year)

**Performance Criteria:**
- Small dataset (< 1000 records): < 5 seconds
- Medium dataset (1,000-10,000): < 15 seconds
- Large dataset (10,000-100,000): < 60 seconds
- Very large (> 100,000): < 180 seconds

---

#### Scenario SB-007: Multi-Currency Conversion Operations
**Objective:** Test performance of currency conversion in high-volume scenarios

**Operations:**
1. LC creation with USD to BDT conversion
2. Sales order with EUR pricing
3. Payment processing with exchange rate lookup
4. Financial reporting with multi-currency consolidation
5. Forex gain/loss calculations

**Volume:**
- 1000+ transactions with currency conversion
- Real-time rate fetching
- Historical rate lookups

**Performance Criteria:**
- Single conversion: < 100ms
- Batch conversion (100 records): < 2 seconds
- Report with conversions: < 10 seconds

---

#### Scenario SB-008: Batch Processing (Payroll, Invoicing)
**Objective:** Test batch operation performance for month-end processes

**Batch Operations:**
1. Payroll processing (70+ employees)
2. Monthly invoicing (500+ customers)
3. Inventory valuation update
4. LC status updates
5. Commission calculations

**Performance Criteria:**
- Payroll (70 employees): < 30 seconds
- Invoicing (500 customers): < 60 seconds
- Inventory valuation: < 120 seconds
- All batch jobs: Complete without timeout

---

#### Scenario SB-009: File Upload/Download Operations
**Objective:** Test document management performance

**Upload Tests:**
- LC documents (PDF, 5-10 MB)
- Product images (JPEG, 1-5 MB)
- Bulk data imports (Excel, 10-50 MB)
- Invoice scans (PDF, 2-5 MB)

**Download Tests:**
- Report exports (Excel, PDF)
- Bulk document downloads
- Backup file downloads

**Performance Criteria:**
- 1 MB file upload: < 3 seconds
- 5 MB file upload: < 10 seconds
- 10 MB file upload: < 20 seconds
- 50 MB file upload: < 60 seconds

---

#### Scenario SB-010: Search Operations with Complex Filters
**Objective:** Test advanced search performance

**Search Scenarios:**
1. Sales orders by date range + customer + status
2. Products by category + warehouse + stock level
3. LCs by bank + status + date range + amount
4. Invoices by customer + date + amount range + status
5. Inventory by batch + expiry date + warehouse

**Filter Complexity:**
- 3-5 filter conditions
- Date ranges spanning months
- Multiple select values
- Text search with wildcards

**Performance Criteria:**
- Simple search (1-2 filters): < 500ms
- Medium search (3-4 filters): < 1 second
- Complex search (5+ filters): < 3 seconds

---

#### Scenario SB-011: Concurrent GRN Processing
**Objective:** Test Goods Receipt Note processing under concurrent load

**Scenario:**
- 15 warehouse users processing GRNs simultaneously
- Multiple purchase orders being received
- Quality checks being recorded
- Stock updates happening concurrently

**Operations:**
1. Select purchase order
2. Enter received quantities
3. Record batch/lot numbers
4. Quality inspection entry
5. Complete GRN

**Performance Criteria:**
- PO selection: < 1 second
- Line item entry: < 500ms
- GRN completion: < 3 seconds
- Stock update visible: < 2 seconds

---

#### Scenario SB-012: Month-End Closing Operations
**Objective:** Test financial closing performance

**Operations:**
1. Journal entry verification
2. Account reconciliation
3. Inventory valuation freeze
4. Depreciation calculations
5. Forex revaluation
6. Financial report generation
7. Period closing lock

**Performance Criteria:**
- Pre-closing verification: < 5 minutes
- Journal processing: < 10 minutes
- Inventory freeze: < 2 minutes
- Full closing: < 30 minutes

---

#### Scenario SB-013: Manufacturing Order Explosion
**Objective:** Test MRP performance with complex BOMs

**Test Data:**
- Multi-level BOM (3-4 levels deep)
- 50+ components
- Alternative BOMs
- By-products and scrap

**Operations:**
1. Create manufacturing order
2. Explode BOM
3. Calculate material requirements
4. Reserve components
5. Generate pick list

**Performance Criteria:**
- BOM explosion (50 components): < 3 seconds
- Material requirement calc: < 5 seconds
- Reservation: < 2 seconds
- Pick list generation: < 3 seconds

---

#### Scenario SB-014: VAT Report Generation
**Objective:** Test VAT compliance reporting performance

**Reports:**
1. Mushak 6.1 (Input Tax)
2. Mushak 6.2 (Output Tax)
3. Mushak 6.3 (Withholding Tax)
4. Mushak 9.1 (Monthly Return)
5. Summary reports

**Volume:**
- 10,000+ transactions per month
- Multiple tax categories
- Adjustment entries

**Performance Criteria:**
- Monthly report: < 30 seconds
- Quarterly report: < 60 seconds
- Annual summary: < 120 seconds

---

#### Scenario SB-015: Data Export (Excel/PDF)
**Objective:** Test export functionality performance

**Export Scenarios:**
1. Sales orders to Excel (1000 records)
2. Inventory to Excel (5000 records)
3. Invoices to PDF (500 records)
4. LC summary to Excel (200 records)
5. Full chart of accounts

**Performance Criteria:**
- 100 records: < 3 seconds
- 1,000 records: < 10 seconds
- 5,000 records: < 30 seconds
- 10,000 records: < 60 seconds

---

### 3.3 Database Performance Testing (5 Scenarios)

#### Scenario DB-001: Query Execution Time Analysis
**Objective:** Analyze and optimize critical query performance

**Methodology:**
1. Identify top 20 most frequent queries
2. Identify top 10 slowest queries
3. Run EXPLAIN ANALYZE on each
4. Document execution plans
5. Optimize and retest

**Sample Queries to Test:**
```sql
-- Sales order lookup with customer and product details
EXPLAIN ANALYZE SELECT so.name, so.date_order, rp.name as customer, 
sol.product_id, pt.name as product, sol.product_uom_qty, sol.price_unit
FROM sale_order so
JOIN res_partner rp ON so.partner_id = rp.id
JOIN sale_order_line sol ON so.id = sol.order_id
JOIN product_product pp ON sol.product_id = pp.id
JOIN product_template pt ON pp.product_tmpl_id = pt.id
WHERE so.date_order >= CURRENT_DATE - INTERVAL '30 days'
ORDER BY so.date_order DESC;

-- Inventory valuation with location
EXPLAIN ANALYZE SELECT pt.name, sl.complete_name as location, 
SUM(sq.quantity) as qty, SUM(sq.quantity * sq.cost) as value
FROM stock_quant sq
JOIN stock_location sl ON sq.location_id = sl.id
JOIN product_product pp ON sq.product_id = pp.id
JOIN product_template pt ON pp.product_tmpl_id = pt.id
WHERE sl.usage = 'internal'
GROUP BY pt.name, sl.complete_name;

-- LC aging report
EXPLAIN ANALYZE SELECT lc.name, lc.lc_date, lc.expiry_date, 
rb.name as bank, rp.name as supplier, lc.amount_usd, lc.amount_bdt
FROM lc_management lc
JOIN res_bank rb ON lc.bank_id = rb.id
JOIN res_partner rp ON lc.supplier_id = rp.id
WHERE lc.state NOT IN ('closed', 'cancelled')
ORDER BY lc.expiry_date;
```

**Acceptance Criteria:**
- All queries < 500ms with appropriate indexes
- Sequential scans eliminated on large tables
- No nested loop joins on large datasets

---

#### Scenario DB-002: Index Effectiveness Testing
**Objective:** Validate index usage and effectiveness

**Tests:**
1. Index usage statistics analysis
2. Missing index identification
3. Duplicate index detection
4. Index fragmentation check
5. Index rebuild impact measurement

**PostgreSQL Queries:**
```sql
-- Check index usage
SELECT schemaname, tablename, indexname, idx_scan, idx_tup_read, idx_tup_fetch
FROM pg_stat_user_indexes
ORDER BY idx_scan DESC;

-- Find missing indexes
SELECT relname AS table_name, seq_scan, seq_tup_read, 
       idx_scan, n_tup_ins, n_tup_upd, n_tup_del
FROM pg_stat_user_tables
WHERE seq_scan > 100
ORDER BY seq_scan DESC;

-- Check index sizes
SELECT indexrelname, pg_size_pretty(pg_relation_size(indexrelid))
FROM pg_stat_user_indexes
ORDER BY pg_relation_size(indexrelid) DESC;
```

**Success Criteria:**
- Index usage > 90% for critical queries
- No table scans on tables > 10,000 rows
- Index bloat < 30%

---

#### Scenario DB-003: Connection Pooling Under Load
**Objective:** Test database connection handling

**Tests:**
1. Connection pool sizing validation
2. Connection leak detection
3. Connection timeout handling
4. Concurrent connection stress test
5. Pool exhaustion recovery

**Configuration to Test:**
```
minconn: 5
maxconn: 50
max_overflow: 10
pool_timeout: 30
pool_recycle: 3600
```

**Test Scenarios:**
- Sudden spike to 100 concurrent users
- Sustained 70 concurrent users for 4 hours
- Connection failures and retry logic

**Success Criteria:**
- No connection pool exhaustion
- Connection acquisition time < 100ms
- All connections properly released

---

#### Scenario DB-004: Deadlock Detection
**Objective:** Identify and resolve deadlock scenarios

**Tests:**
1. Concurrent update scenarios
2. Inventory reservation conflicts
3. LC status updates with cost calculations
4. Financial transaction locking

**Monitoring:**
```sql
-- Monitor deadlocks
SELECT deadlocks FROM pg_stat_database WHERE datname = 'smart_distribution';

-- Check for blocking queries
SELECT blocked_locks.pid AS blocked_pid,
       blocked_activity.usename AS blocked_user,
       blocking_locks.pid AS blocking_pid,
       blocking_activity.usename AS blocking_user,
       blocked_activity.query AS blocked_statement,
       blocking_activity.query AS blocking_statement
FROM pg_catalog.pg_locks blocked_locks
JOIN pg_catalog.pg_stat_activity blocked_activity ON blocked_activity.pid = blocked_locks.pid
JOIN pg_catalog.pg_locks blocking_locks ON blocking_locks.locktype = blocked_locks.locktype
JOIN pg_catalog.pg_stat_activity blocking_activity ON blocking_activity.pid = blocking_locks.pid
WHERE NOT blocked_locks.granted;
```

**Success Criteria:**
- Zero deadlocks during normal operations
- Deadlock detection < 5 seconds
- Automatic retry successful

---

#### Scenario DB-005: Replication Lag Monitoring
**Objective:** Test read replica performance and lag

**Architecture:**
- 1 Primary (write)
- 2 Read Replicas (reporting, analytics)

**Tests:**
1. Measure replication lag under normal load
2. Measure lag during bulk operations
3. Test read routing effectiveness
4. Failover scenario testing

**Monitoring Queries:**
```sql
-- Check replication lag on standby
SELECT EXTRACT(EPOCH FROM (now() - pg_last_xact_replay_timestamp())) AS lag_seconds;

-- Check replication status
SELECT client_addr, state, sent_lsn, write_lsn, flush_lsn, replay_lsn 
FROM pg_stat_replication;
```

**Success Criteria:**
- Replication lag < 5 seconds under normal load
- Lag < 30 seconds during bulk operations
- Automatic read routing functional

---

## 4. PERFORMANCE TEST SCRIPTS

### 4.1 Apache JMeter Test Plans

#### Test Plan 1: User Login and Dashboard Load (SD_Login_Dashboard.jmx)

```xml
<?xml version="1.0" encoding="UTF-8"?>
<jmeterTestPlan version="1.2" properties="5.0" jmeter="5.6.2">
  <hashTree>
    <TestPlan guiclass="TestPlanGui" testclass="TestPlan" testname="SD ERP - Login and Dashboard" enabled="true">
      <stringProp name="TestPlan.comments">Smart Distribution ERP - Login and Dashboard Load Test</stringProp>
      <boolProp name="TestPlan.functional_mode">false</boolProp>
      <boolProp name="TestPlan.serialize_threadgroups">false</boolProp>
      <elementProp name="TestPlan.user_defined_variables" elementType="Arguments">
        <collectionProp name="Arguments.arguments">
          <elementProp name="BASE_URL" elementType="Argument">
            <stringProp name="Argument.name">BASE_URL</stringProp>
            <stringProp name="Argument.value">${__P(base_url,erp.smartdistributionbd.com)}</stringProp>
          </elementProp>
          <elementProp name="PORT" elementType="Argument">
            <stringProp name="Argument.name">PORT</stringProp>
            <stringProp name="Argument.value">${__P(port,443)}</stringProp>
          </elementProp>
        </collectionProp>
      </elementProp>
    </TestPlan>
    <hashTree>
      <!-- Thread Group: Normal Load -->
      <ThreadGroup guiclass="ThreadGroupGui" testclass="ThreadGroup" testname="Normal Load - 20 Users" enabled="true">
        <stringProp name="ThreadGroup.on_sample_error">continue</stringProp>
        <elementProp name="ThreadGroup.arguments" elementType="Arguments">
          <collectionProp name="Arguments.arguments"/>
        </elementProp>
        <stringProp name="ThreadGroup.num_threads">20</stringProp>
        <stringProp name="ThreadGroup.ramp_time">300</stringProp>
        <stringProp name="ThreadGroup.duration">7200</stringProp>
        <boolProp name="ThreadGroup.scheduler">true</boolProp>
        <stringProp name="ThreadGroup.delay"></stringProp>
        <boolProp name="ThreadGroup.same_user_on_next_iteration">false</boolProp>
      </ThreadGroup>
      <hashTree>
        <!-- HTTP Request Defaults -->
        <ConfigTestElement guiclass="HttpDefaultsGui" testclass="ConfigTestElement" testname="HTTP Request Defaults" enabled="true">
          <elementProp name="HTTPsampler.Arguments" elementType="Arguments">
            <collectionProp name="Arguments.arguments"/>
          </elementProp>
          <stringProp name="HTTPSampler.domain">${BASE_URL}</stringProp>
          <stringProp name="HTTPSampler.port">${PORT}</stringProp>
          <stringProp name="HTTPSampler.protocol">https</stringProp>
          <stringProp name="HTTPSampler.path"></stringProp>
          <boolProp name="HTTPSampler.image_parser">true</boolProp>
          <boolProp name="HTTPSampler.concurrentDwn">true</boolProp>
          <stringProp name="HTTPSampler.concurrentPool">6</stringProp>
        </ConfigTestElement>
        <hashTree/>
        
        <!-- Cookie Manager -->
        <CookieManager guiclass="CookiePanel" testclass="CookieManager" testname="HTTP Cookie Manager" enabled="true">
          <collectionProp name="CookieManager.cookies"/>
          <boolProp name="CookieManager.clearEachIteration">false</boolProp>
        </CookieManager>
        <hashTree/>
        
        <!-- CSV Data Config for User Credentials -->
        <CSVDataSet guiclass="TestBeanGUI" testclass="CSVDataSet" testname="User Credentials" enabled="true">
          <stringProp name="filename">${__P(user_csv,users.csv)}</stringProp>
          <stringProp name="fileEncoding">UTF-8</stringProp>
          <stringProp name="variableNames">username,password,db</stringProp>
          <boolProp name="ignoreFirstLine">true</boolProp>
          <stringProp name="delimiter">,</stringProp>
          <boolProp name="quotedData">false</boolProp>
          <boolProp name="recycle">true</boolProp>
          <boolProp name="stopThread">false</boolProp>
          <stringProp name="shareMode">shareMode.all</stringProp>
        </CSVDataSet>
        <hashTree/>
        
        <!-- Login Request -->
        <HTTPSamplerProxy guiclass="HttpTestSampleGui" testclass="HTTPSamplerProxy" testname="1. Login" enabled="true">
          <elementProp name="HTTPsampler.Arguments" elementType="Arguments">
            <collectionProp name="Arguments.arguments">
              <elementProp name="db" elementType="HTTPArgument">
                <boolProp name="HTTPArgument.always_encode">false</boolProp>
                <stringProp name="Argument.value">${db}</stringProp>
                <stringProp name="Argument.metadata">=</stringProp>
                <boolProp name="HTTPArgument.use_equals">true</boolProp>
                <stringProp name="Argument.name">db</stringProp>
              </elementProp>
              <elementProp name="login" elementType="HTTPArgument">
                <boolProp name="HTTPArgument.always_encode">false</boolProp>
                <stringProp name="Argument.value">${username}</stringProp>
                <stringProp name="Argument.metadata">=</stringProp>
                <boolProp name="HTTPArgument.use_equals">true</boolProp>
                <stringProp name="Argument.name">login</stringProp>
              </elementProp>
              <elementProp name="password" elementType="HTTPArgument">
                <boolProp name="HTTPArgument.always_encode">false</boolProp>
                <stringProp name="Argument.value">${password}</stringProp>
                <stringProp name="Argument.metadata">=</stringProp>
                <boolProp name="HTTPArgument.use_equals">true</boolProp>
                <stringProp name="Argument.name">password</stringProp>
              </elementProp>
            </collectionProp>
          </elementProp>
          <stringProp name="HTTPSampler.path">/web/login</stringProp>
          <stringProp name="HTTPSampler.method">POST</stringProp>
          <boolProp name="HTTPSampler.follow_redirects">true</boolProp>
          <boolProp name="HTTPSampler.auto_redirects">false</boolProp>
          <boolProp name="HTTPSampler.use_keepalive">true</boolProp>
          <boolProp name="HTTPSampler.DO_MULTIPART_POST">false</boolProp>
        </HTTPSamplerProxy>
        <hashTree>
          <ResponseAssertion guiclass="AssertionGui" testclass="ResponseAssertion" testname="Assert Login Success" enabled="true">
            <collectionProp name="Asserion.test_strings">
              <stringProp name="-1949754239">id="oe_main_menu_navbar"</stringProp>
            </collectionProp>
            <stringProp name="Assertion.custom_message">Login failed - main menu not found</stringProp>
            <stringProp name="Assertion.test_field">Assertion.response_data</stringProp>
            <boolProp name="Assertion.assume_success">false</boolProp>
            <intProp name="Assertion.test_type">2</intProp>
          </ResponseAssertion>
          <hashTree/>
          <DurationAssertion guiclass="DurationAssertionGui" testclass="DurationAssertion" testname="Max Response Time" enabled="true">
            <stringProp name="DurationAssertion.duration">5000</stringProp>
          </DurationAssertion>
          <hashTree/>
        </hashTree>
        
        <!-- Load Dashboard -->
        <HTTPSamplerProxy guiclass="HttpTestSampleGui" testclass="HTTPSamplerProxy" testname="2. Load Dashboard" enabled="true">
          <elementProp name="HTTPsampler.Arguments" elementType="Arguments">
            <collectionProp name="Arguments.arguments"/>
          </elementProp>
          <stringProp name="HTTPSampler.path">/web#action=website_backend_dashboard&amp;menu_id=1</stringProp>
          <stringProp name="HTTPSampler.method">GET</stringProp>
          <boolProp name="HTTPSampler.follow_redirects">true</boolProp>
          <boolProp name="HTTPSampler.auto_redirects">false</boolProp>
          <boolProp name="HTTPSampler.use_keepalive">true</boolProp>
        </HTTPSamplerProxy>
        <hashTree>
          <DurationAssertion guiclass="DurationAssertionGui" testclass="DurationAssertion" testname="Max 3 Seconds" enabled="true">
            <stringProp name="DurationAssertion.duration">3000</stringProp>
          </DurationAssertion>
          <hashTree/>
        </hashTree>
        
        <!-- Think Time -->
        <GaussianRandomTimer guiclass="GaussianRandomTimerGui" testclass="GaussianRandomTimer" testname="Think Time" enabled="true">
          <stringProp name="ConstantTimer.delay">3000</stringProp>
          <stringProp name="RandomTimer.range">2000</stringProp>
        </GaussianRandomTimer>
        <hashTree/>
        
      </hashTree>
      
      <!-- View Results Tree -->
      <ResultCollector guiclass="ViewResultsFullVisualizer" testclass="ResultCollector" testname="View Results Tree" enabled="true">
        <boolProp name="ResultCollector.error_logging">false</boolProp>
        <objProp>
          <name>saveConfig</name>
          <value class="SampleSaveConfiguration">
            <time>true</time>
            <latency>true</latency>
            <timestamp>true</timestamp>
            <success>true</success>
            <label>true</label>
            <code>true</code>
            <message>true</message>
            <threadName>true</threadName>
            <dataType>true</dataType>
            <encoding>false</encoding>
            <assertions>true</assertions>
            <subresults>true</subresults>
            <responseData>false</responseData>
            <samplerData>false</samplerData>
            <xml>false</xml>
            <fieldNames>true</fieldNames>
            <responseHeaders>false</responseHeaders>
            <requestHeaders>false</requestHeaders>
            <responseDataOnError>false</responseDataOnError>
            <saveAssertionResultsFailureMessage>true</saveAssertionResultsFailureMessage>
            <assertionsResultsToSave>0</assertionsResultsToSave>
            <bytes>true</bytes>
            <sentBytes>true</sentBytes>
            <url>true</url>
            <threadCounts>true</threadCounts>
            <idleTime>true</idleTime>
            <connectTime>true</connectTime>
          </value>
        </objProp>
        <stringProp name="filename">${__P(results_dir,results)}/login_dashboard.jtl</stringProp>
      </ResultCollector>
      <hashTree/>
      
      <!-- Summary Report -->
      <ResultCollector guiclass="SummaryReport" testclass="ResultCollector" testname="Summary Report" enabled="true">
        <boolProp name="ResultCollector.error_logging">false</boolProp>
        <stringProp name="filename">${__P(results_dir,results)}/login_dashboard_summary.csv</stringProp>
      </ResultCollector>
      <hashTree/>
      
    </hashTree>
  </hashTree>
</jmeterTestPlan>
```

#### Test Plan 2: Sales Order Creation Load Test (SD_Sales_Order.jmx) - Key Elements

```xml
<!-- Sales Order Thread Group Configuration -->
<ThreadGroup guiclass="ThreadGroupGui" testclass="ThreadGroup" testname="Sales Users">
  <stringProp name="ThreadGroup.num_threads">${__P(threads,30)}</stringProp>
  <stringProp name="ThreadGroup.ramp_time">${__P(ramp_up,600)}</stringProp>
  <stringProp name="ThreadGroup.duration">${__P(duration,3600)}</stringProp>
  <boolProp name="ThreadGroup.scheduler">true</boolProp>
</ThreadGroup>

<!-- JSON-RPC Sales Order Create Request -->
<HTTPSamplerProxy guiclass="HttpTestSampleGui" testclass="HTTPSamplerProxy" testname="Submit Sales Order">
  <boolProp name="HTTPSampler.postBodyRaw">true</boolProp>
  <elementProp name="HTTPsampler.Arguments" elementType="Arguments">
    <collectionProp name="Arguments.arguments">
      <elementProp name="" elementType="HTTPArgument">
        <boolProp name="HTTPArgument.always_encode">false</boolProp>
        <stringProp name="Argument.value">{
  "jsonrpc": "2.0",
  "method": "call",
  "params": {
    "model": "sale.order",
    "method": "create",
    "args": [{
      "partner_id": ${customer_id},
      "order_line": [
        [0, 0, {"product_id": 101, "product_uom_qty": 10}],
        [0, 0, {"product_id": 102, "product_uom_qty": 5}],
        [0, 0, {"product_id": 103, "product_uom_qty": 20}]
      ],
      "pricelist_id": 1
    }],
    "kwargs": {}
  },
  "id": ${__threadNum}${__time(,)}
}</stringProp>
        <stringProp name="Argument.metadata">=</stringProp>
      </elementProp>
    </collectionProp>
  </elementProp>
  <stringProp name="HTTPSampler.path">/jsonrpc</stringProp>
  <stringProp name="HTTPSampler.method">POST</stringProp>
  <stringProp name="HTTPSampler.contentEncoding">UTF-8</stringProp>
</HTTPSamplerProxy>
```

#### Test Plan 3: LC Management Load Test (SD_LC_Management.jmx) - Key Elements

```xml
<!-- LC Creation Request -->
<HTTPSamplerProxy guiclass="HttpTestSampleGui" testclass="HTTPSamplerProxy" testname="Create LC">
  <boolProp name="HTTPSampler.postBodyRaw">true</boolProp>
  <elementProp name="HTTPsampler.Arguments" elementType="Arguments">
    <collectionProp name="Arguments.arguments">
      <elementProp name="" elementType="HTTPArgument">
        <stringProp name="Argument.value">{
  "jsonrpc": "2.0",
  "method": "call",
  "params": {
    "model": "lc.management",
    "method": "create",
    "args": [{
      "name": "LC-${__time(yyyyMMdd,)}-${__Random(1000,9999,)}",
      "bank_id": ${bank_id},
      "supplier_id": ${supplier_id},
      "amount_usd": ${__Random(10000,100000,)},
      "lc_date": "${__time(yyyy-MM-dd,)}",
      "expiry_date": "${__time(yyyy-MM-dd,+30d)}",
      "incoterm": "FOB",
      "currency_id": 2
    }]
  },
  "id": ${__threadNum}${__time(,)}
}</stringProp>
      </elementProp>
    </collectionProp>
  </elementProp>
  <stringProp name="HTTPSampler.path">/jsonrpc</stringProp>
  <stringProp name="HTTPSampler.method">POST</stringProp>
</HTTPSamplerProxy>
<hashTree>
  <DurationAssertion guiclass="DurationAssertionGui" testclass="DurationAssertion" testname="Max 5s">
    <stringProp name="DurationAssertion.duration">5000</stringProp>
  </DurationAssertion>
</hashTree>

<!-- Landing Cost Calculation Request -->
<HTTPSamplerProxy guiclass="HttpTestSampleGui" testclass="HTTPSamplerProxy" testname="Calculate Landing Cost">
  <boolProp name="HTTPSampler.postBodyRaw">true</boolProp>
  <elementProp name="HTTPsampler.Arguments" elementType="Arguments">
    <collectionProp name="Arguments.arguments">
      <elementProp name="" elementType="HTTPArgument">
        <stringProp name="Argument.value">{
  "jsonrpc": "2.0",
  "method": "call",
  "params": {
    "model": "lc.management",
    "method": "calculate_landing_cost",
    "args": [[${__threadNum}]],
    "kwargs": {}
  },
  "id": ${__threadNum}${__time(,)}
}</stringProp>
      </elementProp>
    </collectionProp>
  </elementProp>
  <stringProp name="HTTPSampler.path">/jsonrpc</stringProp>
  <stringProp name="HTTPSampler.method">POST</stringProp>
</HTTPSamplerProxy>
<hashTree>
  <DurationAssertion guiclass="DurationAssertionGui" testclass="DurationAssertion" testname="Max 8s">
    <stringProp name="DurationAssertion.duration">8000</stringProp>
  </DurationAssertion>
</hashTree>
```

### 4.2 Locust Python Scripts for Load Generation

#### Script 1: General ERP Load Test (locust_erp_load.py)

```python
#!/usr/bin/env python3
"""
Smart Distribution ERP Load Test
Locust load testing script for Odoo 19 ERP
"""

import json
import random
from datetime import datetime, timedelta
from locust import HttpUser, task, between, events
from locust.exception import RescheduleTask

# Configuration
BASE_URL = "https://erp.smartdistributionbd.com"
DB_NAME = "smart_distribution_prod"


class OdooClient:
    """Odoo JSON-RPC Client for Locust"""
    
    def __init__(self, client):
        self.client = client
        self.uid = None
        self.session_id = None
        self.password = None
    
    def authenticate(self, username, password):
        """Authenticate with Odoo"""
        self.password = password
        payload = {
            "jsonrpc": "2.0",
            "method": "call",
            "params": {
                "service": "common",
                "method": "authenticate",
                "args": [DB_NAME, username, password, {}]
            },
            "id": random.randint(1, 1000000)
        }
        
        with self.client.post(
            "/jsonrpc",
            json=payload,
            catch_response=True,
            name="auth:authenticate"
        ) as response:
            if response.status_code == 200:
                result = response.json()
                if "result" in result and result["result"]:
                    self.uid = result["result"]
                    response.success()
                    return True
                else:
                    response.failure("Authentication failed")
            else:
                response.failure(f"HTTP {response.status_code}")
        return False
    
    def call_kw(self, model, method, args=None, kwargs=None, name=None):
        """Call Odoo model method"""
        if not self.uid:
            raise Exception("Not authenticated")
        
        payload = {
            "jsonrpc": "2.0",
            "method": "call",
            "params": {
                "service": "object",
                "method": "execute_kw",
                "args": [DB_NAME, self.uid, self.password, model, method, args or [], kwargs or {}]
            },
            "id": random.randint(1, 1000000)
        }
        
        with self.client.post(
            "/jsonrpc",
            json=payload,
            catch_response=True,
            name=name or f"{model}:{method}"
        ) as response:
            if response.status_code == 200:
                result = response.json()
                if "error" in result:
                    response.failure(f"Odoo Error: {result['error']}")
                    return None
                return result.get("result")
            else:
                response.failure(f"HTTP {response.status_code}")
                return None


class ERPBaseUser(HttpUser):
    """Base class for ERP users"""
    wait_time = between(2, 5)
    abstract = True
    
    def on_start(self):
        """Login when user starts"""
        self.odoo = OdooClient(self.client)
        credentials = self.get_credentials()
        success = self.odoo.authenticate(credentials["username"], credentials["password"])
        if not success:
            raise RescheduleTask("Authentication failed")
    
    def get_credentials(self):
        """Override in subclasses"""
        return {"username": "admin", "password": "admin"}


class SalesUser(ERPBaseUser):
    """Sales team user simulation"""
    weight = 3
    
    def get_credentials(self):
        sales_users = [
            {"username": "sales01", "password": "test123"},
            {"username": "sales02", "password": "test123"},
            {"username": "sales03", "password": "test123"},
            {"username": "sales04", "password": "test123"},
            {"username": "sales05", "password": "test123"},
        ]
        return random.choice(sales_users)
    
    @task(10)
    def view_dashboard(self):
        self.client.get("/web#action=sale.action_dashboard", name="sales:dashboard")
    
    @task(20)
    def view_sales_orders(self):
        self.odoo.call_kw(
            "sale.order",
            "search_read",
            args=[[["state", "!=", "cancel"]], ["name", "partner_id", "date_order", "amount_total", "state"], 0, 80],
            name="sales:view_orders"
        )
    
    @task(15)
    def create_quotation(self):
        partners = self.odoo.call_kw(
            "res.partner", "search_read",
            args=[[["customer_rank", ">", 0]], ["id"], 0, 100],
            name="sales:get_customers"
        )
        if not partners:
            return
        
        partner_id = random.choice(partners)["id"]
        products = self.odoo.call_kw(
            "product.product", "search_read",
            args=[[["sale_ok", "=", True]], ["id", "list_price"], 0, 100],
            name="sales:get_products"
        )
        if not products:
            return
        
        order_lines = []
        for _ in range(random.randint(1, 5)):
            product = random.choice(products)
            order_lines.append((0, 0, {
                "product_id": product["id"],
                "product_uom_qty": random.randint(1, 100)
            }))
        
        self.odoo.call_kw(
            "sale.order", "create",
            args=[{"partner_id": partner_id, "order_line": order_lines}],
            name="sales:create_quotation"
        )
    
    @task(5)
    def confirm_order(self):
        orders = self.odoo.call_kw(
            "sale.order", "search_read",
            args=[[["state", "=", "draft"]], ["id"], 0, 10],
            name="sales:get_draft_orders"
        )
        if orders:
            order_id = random.choice(orders)["id"]
            self.odoo.call_kw(
                "sale.order", "action_confirm",
                args=[[order_id]],
                name="sales:confirm_order"
            )


class WarehouseUser(ERPBaseUser):
    """Warehouse user simulation"""
    weight = 3
    
    def get_credentials(self):
        return random.choice([
            {"username": "warehouse01", "password": "test123"},
            {"username": "warehouse02", "password": "test123"},
            {"username": "warehouse03", "password": "test123"},
        ])
    
    @task(15)
    def view_inventory(self):
        self.odoo.call_kw(
            "stock.quant", "search_read",
            args=[[["location_id.usage", "=", "internal"]], ["product_id", "location_id", "quantity"], 0, 100],
            name="warehouse:view_inventory"
        )
    
    @task(20)
    def process_grn(self):
        pickings = self.odoo.call_kw(
            "stock.picking", "search_read",
            args=[[["picking_type_code", "=", "incoming"], ["state", "=", "assigned"]], ["id"], 0, 10],
            name="warehouse:get_pending_receipts"
        )
        if pickings:
            picking_id = random.choice(pickings)["id"]
            self.odoo.call_kw(
                "stock.picking", "button_validate",
                args=[[picking_id]],
                name="warehouse:validate_grn"
            )


class ImportUser(ERPBaseUser):
    """Import/LC management user simulation"""
    weight = 2
    
    def get_credentials(self):
        return {"username": "import01", "password": "test123"}
    
    @task(10)
    def view_lc_list(self):
        self.odoo.call_kw(
            "lc.management", "search_read",
            args=[[], ["name", "lc_date", "amount_usd", "state"], 0, 50],
            name="lc:view_list"
        )
    
    @task(5)
    def create_lc(self):
        lc_data = {
            "name": f"LC-{datetime.now().strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
            "bank_id": random.choice([1, 2, 3]),
            "supplier_id": random.choice([10, 11, 12, 13, 14]),
            "amount_usd": random.randint(10000, 100000),
            "lc_date": datetime.now().strftime('%Y-%m-%d'),
            "expiry_date": (datetime.now() + timedelta(days=90)).strftime('%Y-%m-%d'),
            "incoterm": random.choice(["FOB", "CIF", "CFR"]),
            "currency_id": 2,
            "state": "draft"
        }
        self.odoo.call_kw("lc.management", "create", args=[lc_data], name="lc:create")
    
    @task(3)
    def calculate_landing_cost(self):
        lcs = self.odoo.call_kw(
            "lc.management", "search_read",
            args=[[["state", "=", "opened"]], ["id"], 0, 10],
            name="lc:get_for_calculation"
        )
        if lcs:
            lc_id = random.choice(lcs)["id"]
            self.odoo.call_kw(
                "lc.management", "calculate_landing_cost",
                args=[[lc_id]],
                name="lc:calculate_landing_cost"
            )


class FinanceUser(ERPBaseUser):
    """Finance/Accounting user simulation"""
    weight = 2
    
    def get_credentials(self):
        return {"username": "finance01", "password": "test123"}
    
    @task(15)
    def view_invoices(self):
        self.odoo.call_kw(
            "account.move", "search_read",
            args=[[["move_type", "=", "out_invoice"]], ["name", "partner_id", "amount_total", "state"], 0, 50],
            name="finance:view_invoices"
        )
    
    @task(5)
    def generate_report(self):
        self.odoo.call_kw(
            "account.report", "get_report_values",
            args=[[], {"date_from": "2026-01-01", "date_to": "2026-01-31"}],
            name="finance:generate_report"
        )


# Event hooks
@events.request.add_listener
def on_request(request_type, name, response_time, response_length, 
               response, context, exception, **kwargs):
    if response_time > 5000:
        print(f"SLOW REQUEST: {name} took {response_time}ms")


if __name__ == "__main__":
    import os
    os.system("locust -f locust_erp_load.py --host=https://erp.smartdistributionbd.com")
```

#### Script 2: API Performance Test (locust_api_test.py)

```python
#!/usr/bin/env python3
"""
Smart Distribution ERP API Performance Test
Focus on REST API and JSON-RPC endpoints
"""

import json
import random
from datetime import datetime
from locust import HttpUser, task, between


class APIUser(HttpUser):
    """API-focused load test user"""
    wait_time = between(1, 3)
    
    def on_start(self):
        self.db = "smart_distribution_prod"
        self.uid = None
        self.password = "test123"
        self.authenticate()
    
    def authenticate(self):
        payload = {
            "jsonrpc": "2.0",
            "method": "call",
            "params": {
                "service": "common",
                "method": "authenticate",
                "args": [self.db, "api_test_user", self.password, {}]
            },
            "id": 1
        }
        response = self.client.post("/jsonrpc", json=payload)
        if response.status_code == 200:
            result = response.json()
            if "result" in result:
                self.uid = result["result"]
    
    def json_rpc_call(self, service, method, args, name="jsonrpc"):
        if not self.uid and service == "object":
            return None
        
        if service == "object":
            args = [self.db, self.uid, self.password] + args
        
        payload = {
            "jsonrpc": "2.0",
            "method": "call",
            "params": {"service": service, "method": method, "args": args},
            "id": random.randint(1, 1000000)
        }
        
        return self.client.post("/jsonrpc", json=payload, name=name)
    
    @task(20)
    def api_search_products(self):
        self.json_rpc_call(
            "object", "execute_kw",
            ["product.product", "search_read",
             [[["sale_ok", "=", True]], ["name", "default_code", "list_price"], 0, 50], {}],
            name="api:search_products"
        )
    
    @task(15)
    def api_get_customer_list(self):
        self.json_rpc_call(
            "object", "execute_kw",
            ["res.partner", "search_read",
             [[["customer_rank", ">", 0]], ["name", "phone", "email"], 0, 100], {}],
            name="api:get_customers"
        )
    
    @task(10)
    def api_create_sales_order(self):
        order_data = {
            "partner_id": random.randint(10, 100),
            "order_line": [
                (0, 0, {"product_id": random.randint(100, 200), "product_uom_qty": random.randint(1, 50)})
                for _ in range(random.randint(1, 5))
            ]
        }
        self.json_rpc_call(
            "object", "execute_kw",
            ["sale.order", "create", [order_data], {}],
            name="api:create_order"
        )
    
    @task(10)
    def api_get_stock_levels(self):
        self.json_rpc_call(
            "object", "execute_kw",
            ["stock.quant", "search_read",
             [[["location_id.usage", "=", "internal"]], ["product_id", "quantity", "location_id"], 0, 200], {}],
            name="api:get_stock"
        )
    
    @task(10)
    def api_get_open_lcs(self):
        self.json_rpc_call(
            "object", "execute_kw",
            ["lc.management", "search_read",
             [[["state", "not in", ["closed", "cancelled"]]], ["name", "amount_usd", "state"], 0, 50], {}],
            name="api:get_open_lcs"
        )
    
    @task(5)
    def api_calculate_landing_cost(self):
        self.json_rpc_call(
            "object", "execute_kw",
            ["lc.management", "calculate_landing_cost", [[random.randint(1, 100)]], {}],
            name="api:calc_landing_cost"
        )


class WebUser(HttpUser):
    """Web interface user"""
    wait_time = between(3, 6)
    
    def on_start(self):
        self.client.post("/web/login", data={
            "db": "smart_distribution_prod",
            "login": "web_test_user",
            "password": "test123"
        })
    
    @task(10)
    def load_homepage(self):
        self.client.get("/web", name="web:homepage")
    
    @task(10)
    def load_dashboard(self):
        self.client.get("/web#action=website_backend_dashboard", name="web:dashboard")
    
    @task(15)
    def load_sales_module(self):
        self.client.get("/web#action=sale.action_orders", name="web:sales")
    
    @task(10)
    def load_inventory_module(self):
        self.client.get("/web#action=stock.action_stock_inventory", name="web:inventory")
    
    @task(5)
    def load_lc_module(self):
        self.client.get("/web#action=sd_lc_management.action_lc_list", name="web:lc_module")
```

#### Script 3: Stress Test Script (locust_stress_test.py)

```python
#!/usr/bin/env python3
"""
Smart Distribution ERP Stress Test
High-intensity load testing to find breaking points
"""

import random
from locust import HttpUser, task, between, LoadTestShape


class StressTestUser(HttpUser):
    """User for stress testing"""
    wait_time = between(0.5, 2)
    
    def on_start(self):
        self.client.post("/web/login", data={
            "db": "smart_distribution_prod",
            "login": f"stress_user_{self.user_id}",
            "password": "test123"
        })
    
    @task(25)
    def rapid_page_navigation(self):
        pages = [
            "/web",
            "/web#action=sale.action_orders",
            "/web#action=stock.action_stock_inventory",
            "/web#action=account.action_move_journal_line",
        ]
        self.client.get(random.choice(pages), name="stress:navigation")
    
    @task(20)
    def rapid_search(self):
        search_terms = ["test", "product", "customer", "order", "inv", ""]
        term = random.choice(search_terms)
        self.client.get(
            f"/web/dataset/search_read?model=sale.order&domain=[[\"name\",\"ilike\",\"{term}\"]]",
            name="stress:search"
        )
    
    @task(15)
    def rapid_form_load(self):
        forms = [
            "/web#id=&model=sale.order&view_type=form",
            "/web#id=&model=purchase.order&view_type=form",
            "/web#id=&model=account.move&view_type=form",
        ]
        self.client.get(random.choice(forms), name="stress:form_load")
    
    @task(10)
    def concurrent_writes(self):
        self.client.post("/web/dataset/call_kw", json={
            "model": "note.note",
            "method": "create",
            "args": [{
                "name": f"Stress test note {random.randint(1, 1000000)}",
                "memo": "Test content"
            }],
            "kwargs": {}
        }, name="stress:write")
    
    @task(10)
    def report_generation(self):
        self.client.get("/web#action=sale.action_sale_report_filtered", name="stress:report")
    
    @task(5)
    def heavy_query(self):
        self.client.post("/web/dataset/search_read", json={
            "model": "sale.order",
            "fields": ["name", "partner_id", "order_line", "amount_total", "state"],
            "domain": [],
            "limit": 1000
        }, name="stress:heavy_query")


class StepLoadShape(LoadTestShape):
    """
    Step load shape for stress testing:
    - Start with 20 users
    - Add 20 users every 5 minutes
    - Peak at 200 users
    - Maintain for 10 minutes
    - Ramp down
    """
    
    step_time = 300
    step_load = 20
    spawn_rate = 10
    time_limit = 5400
    
    def tick(self):
        run_time = self.get_run_time()
        
        if run_time > self.time_limit:
            return None
        
        current_step = run_time // self.step_time
        user_count = min((current_step + 1) * self.step_load, 200)
        
        if run_time > 3600:
            user_count = max(200 - ((run_time - 3600) // 60) * 10, 0)
        
        return (user_count, self.spawn_rate)


if __name__ == "__main__":
    import os
    os.system("locust -f locust_stress_test.py --host=https://erp.smartdistributionbd.com")
```



### 4.3 PostgreSQL Performance Test Queries

#### Query Set 1: Baseline Performance Queries

```sql
-- ============================================
-- TEST-005: PostgreSQL Performance Test Queries
-- Smart Distribution ERP Implementation
-- ============================================

-- 1.1 Database Connection Test
-- Purpose: Verify connection pool performance
SELECT count(*) as active_connections 
FROM pg_stat_activity 
WHERE datname = 'smart_distribution_prod';

-- 1.2 Cache Hit Ratio (should be > 99%)
-- Purpose: Verify effective cache utilization
SELECT 
    sum(heap_blks_hit) / (sum(heap_blks_hit) + sum(heap_blks_read)) as cache_hit_ratio
FROM pg_statio_user_tables;

-- 1.3 Table Statistics
-- Purpose: Identify tables needing maintenance
SELECT 
    schemaname,
    relname as table_name,
    n_live_tup as live_tuples,
    n_dead_tup as dead_tuples,
    last_vacuum,
    last_autovacuum,
    last_analyze,
    ROUND(n_dead_tup::numeric / NULLIF(n_live_tup, 0) * 100, 2) as dead_tuple_ratio
FROM pg_stat_user_tables
WHERE n_live_tup > 1000
ORDER BY n_dead_tup DESC;

-- 1.4 Index Usage Statistics
-- Purpose: Verify index effectiveness
SELECT 
    schemaname,
    relname as table_name,
    indexrelname as index_name,
    idx_scan as index_scans,
    idx_tup_read as tuples_read,
    idx_tup_fetch as tuples_fetched,
    pg_size_pretty(pg_relation_size(indexrelid)) as index_size
FROM pg_stat_user_indexes
ORDER BY idx_scan DESC
LIMIT 50;

-- 1.5 Unused Indexes (potential removal candidates)
SELECT 
    schemaname,
    relname as table_name,
    indexrelname as index_name,
    pg_size_pretty(pg_relation_size(indexrelid)) as index_size
FROM pg_stat_user_indexes
WHERE idx_scan = 0
AND pg_relation_size(indexrelid) > 100000
ORDER BY pg_relation_size(indexrelid) DESC;
```

#### Query Set 2: Application Performance Queries

```sql
-- ============================================
-- Application-Specific Performance Queries
-- ============================================

-- 2.1 Sales Order Query Performance
-- Purpose: Test sales order listing performance
EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON)
SELECT 
    so.id,
    so.name,
    so.date_order,
    rp.name as customer_name,
    so.amount_total,
    so.state
FROM sale_order so
JOIN res_partner rp ON so.partner_id = rp.id
WHERE so.date_order >= CURRENT_DATE - INTERVAL '30 days'
AND so.state NOT IN ('cancel')
ORDER BY so.date_order DESC
LIMIT 80;

-- 2.2 Inventory Valuation Query
-- Purpose: Test inventory aggregation performance
EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON)
SELECT 
    pt.name as product_name,
    sl.complete_name as location,
    SUM(sq.quantity) as quantity,
    SUM(sq.quantity * sq.cost) as value
FROM stock_quant sq
JOIN stock_location sl ON sq.location_id = sl.id
JOIN product_product pp ON sq.product_id = pp.id
JOIN product_template pt ON pp.product_tmpl_id = pt.id
WHERE sl.usage = 'internal'
GROUP BY pt.name, sl.complete_name
HAVING SUM(sq.quantity) > 0
ORDER BY value DESC;

-- 2.3 LC Management Query
-- Purpose: Test LC listing with related data
EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON)
SELECT 
    lc.id,
    lc.name,
    lc.lc_date,
    lc.expiry_date,
    rb.name as bank_name,
    rp.name as supplier_name,
    lc.amount_usd,
    lc.amount_bdt,
    lc.state
FROM lc_management lc
JOIN res_bank rb ON lc.bank_id = rb.id
JOIN res_partner rp ON lc.supplier_id = rp.id
WHERE lc.state NOT IN ('closed', 'cancelled')
ORDER BY lc.expiry_date ASC
LIMIT 100;

-- 2.4 Landing Cost Calculation Query
-- Purpose: Test landing cost aggregation
EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON)
SELECT 
    lc.id,
    lc.name,
    lc.amount_usd,
    SUM(lcl.fob_cost) as total_fob,
    SUM(lcl.freight_cost) as total_freight,
    SUM(lcl.insurance_cost) as total_insurance,
    SUM(lcl.import_duty) as total_duty,
    SUM(lcl.vat_amount) as total_vat,
    SUM(lcl.ait_amount) as total_ait,
    SUM(lcl.local_charges) as total_local_charges,
    SUM(lcl.total_landed_cost) as grand_total
FROM lc_management lc
JOIN lc_landing_cost_lines lcl ON lc.id = lcl.lc_id
WHERE lc.lc_date >= CURRENT_DATE - INTERVAL '90 days'
GROUP BY lc.id, lc.name, lc.amount_usd
ORDER BY lc.lc_date DESC;

-- 2.5 Product Search with Filters
-- Purpose: Test search performance
EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON)
SELECT 
    pp.id,
    pt.name,
    pp.default_code,
    pt.list_price,
    pt.standard_price,
    pt.categ_id,
    pc.name as category_name
FROM product_product pp
JOIN product_template pt ON pp.product_tmpl_id = pt.id
JOIN product_category pc ON pt.categ_id = pc.id
WHERE pt.name ILIKE '%wipes%'
AND pt.sale_ok = true
AND pt.active = true
ORDER BY pt.name
LIMIT 50;
```

#### Query Set 3: Stress Test and Monitoring Queries

```sql
-- ============================================
-- Stress Test and Concurrent Access Queries
-- ============================================

-- 3.1 Lock Contention Analysis
-- Run during stress test to identify blocking
SELECT 
    blocked_locks.pid AS blocked_pid,
    blocked_activity.usename AS blocked_user,
    blocking_locks.pid AS blocking_pid,
    blocking_activity.usename AS blocking_user,
    blocked_activity.query AS blocked_statement,
    blocking_activity.query AS blocking_statement,
    blocked_activity.application_name AS blocked_app,
    blocking_activity.application_name AS blocking_app,
    blocked_activity.wait_event_type AS blocked_wait_event_type,
    blocked_activity.wait_event AS blocked_wait_event,
    NOW() - blocked_activity.query_start AS blocked_duration
FROM pg_catalog.pg_locks blocked_locks
JOIN pg_catalog.pg_stat_activity blocked_activity ON blocked_activity.pid = blocked_locks.pid
JOIN pg_catalog.pg_locks blocking_locks ON blocking_locks.locktype = blocked_locks.locktype
    AND blocking_locks.relation = blocked_locks.relation
    AND blocking_locks.pid != blocked_locks.pid
JOIN pg_catalog.pg_stat_activity blocking_activity ON blocking_activity.pid = blocking_locks.pid
WHERE NOT blocked_locks.granted
AND blocked_activity.datname = 'smart_distribution_prod';

-- 3.2 Long Running Queries
-- Identify queries running longer than 5 seconds
SELECT 
    pid,
    now() - query_start as duration,
    state,
    usename,
    application_name,
    client_addr,
    LEFT(query, 200) as query_snippet
FROM pg_stat_activity
WHERE state != 'idle'
AND query_start < NOW() - INTERVAL '5 seconds'
AND datname = 'smart_distribution_prod'
ORDER BY duration DESC;

-- 3.3 Deadlock Detection Query
-- Monitor for deadlocks
SELECT 
    deadlocks,
    conflicts,
    stats_reset
FROM pg_stat_database
WHERE datname = 'smart_distribution_prod';

-- 3.4 Connection Pool Status
-- Check connection pool utilization
SELECT 
    state,
    count(*),
    usename,
    application_name
FROM pg_stat_activity
WHERE datname = 'smart_distribution_prod'
GROUP BY state, usename, application_name
ORDER BY count(*) DESC;

-- 3.5 Replication Lag (if using replicas)
-- Check replication status
SELECT 
    client_addr,
    state,
    sent_lsn,
    write_lsn,
    flush_lsn,
    replay_lsn,
    pg_wal_lsn_diff(sent_lsn, replay_lsn) as replication_lag_bytes,
    reply_time
FROM pg_stat_replication;
```

### 4.4 Odoo-Specific Performance Test Cases

```python
# odoo_performance_tests.py
# Odoo-specific performance test cases

from odoo.tests.common import TransactionCase, HttpCase
from odoo.tools import mute_logger
import time
import statistics


class TestORMPerformance(TransactionCase):
    """Test ORM operation performance"""
    
    def setUp(self):
        super().setUp()
        self.SaleOrder = self.env['sale.order']
        self.Partner = self.env['res.partner']
        self.Product = self.env['product.product']
        
    def test_01_search_performance(self):
        """Test search operation performance"""
        times = []
        for _ in range(10):
            start = time.time()
            orders = self.SaleOrder.search([('state', '=', 'sale')], limit=100)
            end = time.time()
            times.append((end - start) * 1000)
        
        avg_time = statistics.mean(times)
        max_time = max(times)
        
        self.assertLess(avg_time, 500, f"Search average time {avg_time}ms exceeds 500ms")
        self.assertLess(max_time, 1000, f"Search max time {max_time}ms exceeds 1000ms")
    
    def test_02_read_performance(self):
        """Test read operation performance"""
        orders = self.SaleOrder.search([('state', '=', 'sale')], limit=50)
        
        times = []
        for _ in range(10):
            start = time.time()
            orders.read(['name', 'partner_id', 'amount_total', 'state'])
            end = time.time()
            times.append((end - start) * 1000)
        
        avg_time = statistics.mean(times)
        self.assertLess(avg_time, 300, f"Read average time {avg_time}ms exceeds 300ms")
    
    def test_03_create_performance(self):
        """Test create operation performance"""
        partner = self.Partner.search([('customer_rank', '>', 0)], limit=1)
        product = self.Product.search([('sale_ok', '=', True)], limit=1)
        
        times = []
        for i in range(10):
            start = time.time()
            order = self.SaleOrder.create({
                'partner_id': partner.id,
                'order_line': [(0, 0, {'product_id': product.id, 'product_uom_qty': 1})]
            })
            end = time.time()
            times.append((end - start) * 1000)
            order.unlink()
        
        avg_time = statistics.mean(times)
        self.assertLess(avg_time, 1000, f"Create average time {avg_time}ms exceeds 1000ms")
    
    def test_04_write_performance(self):
        """Test write operation performance"""
        order = self.SaleOrder.search([('state', '=', 'draft')], limit=1)
        if not order:
            self.skipTest("No draft order found for testing")
        
        times = []
        for i in range(10):
            start = time.time()
            order.write({'note': f'Test note iteration {i}'})
            end = time.time()
            times.append((end - start) * 1000)
        
        avg_time = statistics.mean(times)
        self.assertLess(avg_time, 500, f"Write average time {avg_time}ms exceeds 500ms")
    
    def test_05_compute_field_performance(self):
        """Test computed field calculation performance"""
        orders = self.SaleOrder.search([('state', '=', 'sale')], limit=20)
        
        orders.invalidate_cache(['amount_total'])
        
        start = time.time()
        totals = orders.mapped('amount_total')
        end = time.time()
        
        elapsed = (end - start) * 1000
        self.assertLess(elapsed, 1000, f"Compute field time {elapsed}ms exceeds 1000ms")


class TestLCModulePerformance(TransactionCase):
    """Test LC Management module performance"""
    
    def setUp(self):
        super().setUp()
        self.LC = self.env['lc.management']
        self.Bank = self.env['res.bank']
        self.Partner = self.env['res.partner']
    
    def test_01_lc_creation_performance(self):
        """Test LC creation performance"""
        bank = self.Bank.search([], limit=1)
        supplier = self.Partner.search([('supplier_rank', '>', 0)], limit=1)
        
        times = []
        for i in range(5):
            start = time.time()
            lc = self.LC.create({
                'name': f'PERF-TEST-{i}',
                'bank_id': bank.id,
                'supplier_id': supplier.id,
                'amount_usd': 50000,
                'lc_date': '2026-01-15',
                'expiry_date': '2026-04-15',
            })
            end = time.time()
            times.append((end - start) * 1000)
            lc.unlink()
        
        avg_time = statistics.mean(times)
        self.assertLess(avg_time, 2000, f"LC creation time {avg_time}ms exceeds 2000ms")
    
    def test_02_landing_cost_calculation_performance(self):
        """Test landing cost calculation performance"""
        lc = self.LC.search([('lc_landing_cost_lines', '!=', False)], limit=1)
        if not lc:
            self.skipTest("No LC with landing cost lines found")
        
        times = []
        for _ in range(5):
            start = time.time()
            lc.calculate_landing_cost()
            end = time.time()
            times.append((end - start) * 1000)
        
        avg_time = statistics.mean(times)
        self.assertLess(avg_time, 5000, f"Landing cost calculation {avg_time}ms exceeds 5000ms")


class TestInventoryPerformance(TransactionCase):
    """Test Inventory module performance"""
    
    def setUp(self):
        super().setUp()
        self.Quant = self.env['stock.quant']
        self.Product = self.env['product.product']
        self.Location = self.env['stock.location']
    
    def test_01_stock_quant_read_performance(self):
        """Test stock quant reading performance"""
        internal_locations = self.Location.search([('usage', '=', 'internal')])
        
        times = []
        for _ in range(10):
            start = time.time()
            quants = self.Quant.search([('location_id', 'in', internal_locations.ids)], limit=200)
            quants.read(['product_id', 'location_id', 'quantity', 'reserved_quantity'])
            end = time.time()
            times.append((end - start) * 1000)
        
        avg_time = statistics.mean(times)
        self.assertLess(avg_time, 500, f"Stock quant read time {avg_time}ms exceeds 500ms")
    
    def test_02_inventory_valuation_performance(self):
        """Test inventory valuation aggregation performance"""
        start = time.time()
        self.env.cr.execute("""
            SELECT 
                pt.name,
                SUM(sq.quantity) as qty,
                SUM(sq.quantity * sq.cost) as value
            FROM stock_quant sq
            JOIN stock_location sl ON sq.location_id = sl.id
            JOIN product_product pp ON sq.product_id = pp.id
            JOIN product_template pt ON pp.product_tmpl_id = pt.id
            WHERE sl.usage = 'internal'
            GROUP BY pt.name
            HAVING SUM(sq.quantity) > 0
        """)
        result = self.env.cr.fetchall()
        end = time.time()
        
        elapsed = (end - start) * 1000
        self.assertLess(elapsed, 2000, f"Inventory valuation time {elapsed}ms exceeds 2000ms")


class TestWebControllerPerformance(HttpCase):
    """Test web controller response times"""
    
    def test_01_login_page_load(self):
        """Test login page load time"""
        start = time.time()
        response = self.url_open('/web/login')
        end = time.time()
        
        elapsed = (end - start) * 1000
        self.assertLess(elapsed, 1000, f"Login page load time {elapsed}ms exceeds 1000ms")
        self.assertEqual(response.status_code, 200)
    
    def test_02_dashboard_load(self):
        """Test dashboard load time (authenticated)"""
        self.authenticate('admin', 'admin')
        
        start = time.time()
        response = self.url_open('/web')
        end = time.time()
        
        elapsed = (end - start) * 1000
        self.assertLess(elapsed, 3000, f"Dashboard load time {elapsed}ms exceeds 3000ms")
```

---

## 5. PERFORMANCE BENCHMARKS

### 5.1 Baseline Metrics (Current State - Pre-ERP)

| Metric | Current Excel-based System | Measurement Method |
|--------|---------------------------|-------------------|
| Sales Order Processing | 15-20 minutes per order | Manual timing |
| LC Processing Time | 5-7 days | Business records |
| Inventory Lookup | 5-10 minutes | User survey |
| Monthly Report Generation | 7-10 days | Finance dept records |
| Stock Count Reconciliation | 3-5 days | Warehouse records |
| Credit Limit Check | Real-time (manual) | Business process |
| System Downtime | N/A (manual process) | - |
| Concurrent Users | N/A (individual files) | - |

### 5.2 Target Metrics (RFP Requirements)

| Metric | Target Value | RFP Reference |
|--------|--------------|---------------|
| Page Load Time | < 3 seconds | RFP Section 7.3 |
| Database Query Time | < 500ms | Technical Requirements |
| API Response Time | < 1 second | Integration Requirements |
| Concurrent Users | 70+ | RFP Section 4.3 |
| System Uptime | 99.5% | RFP Section 4.3 |
| Sales Order Processing | < 3 minutes | 80% improvement |
| LC Processing Time | < 3 days | 60% reduction |
| Report Generation | < 1 hour | Same-day reporting |

### 5.3 Acceptable Thresholds

| Metric | Good | Acceptable | Poor | Critical |
|--------|------|------------|------|----------|
| Page Load (p95) | < 2s | 2-3s | 3-5s | > 5s |
| API Response (p95) | < 500ms | 500ms-1s | 1-2s | > 2s |
| DB Query (p95) | < 200ms | 200-500ms | 500ms-1s | > 1s |
| Error Rate | < 0.1% | 0.1-0.5% | 0.5-1% | > 1% |
| CPU Usage | < 60% | 60-80% | 80-90% | > 90% |
| Memory Usage | < 70% | 70-85% | 85-95% | > 95% |
| Concurrent Users | 70+ | 50-70 | 30-50 | < 30 |

### 5.4 Breaking Points

| Component | Expected Breaking Point | Symptoms |
|-----------|------------------------|----------|
| Application Server | 150+ concurrent users | Response time > 10s, timeouts |
| Database | 200+ active connections | Connection pool exhaustion |
| PostgreSQL | 500+ complex queries/sec | Query queue buildup |
| Redis | 10,000+ ops/sec | Memory pressure |
| Nginx | 10,000+ req/sec | Connection drops |
| Disk I/O | 1000+ IOPS sustained | I/O wait > 50% |
| Memory | 85%+ utilization | Swap usage, OOM kills |

---

## 6. PERFORMANCE METRICS COLLECTION

### 6.1 Response Time Metrics

#### 6.1.1 Percentile Measurements

| Percentile | Definition | Alert Threshold |
|------------|------------|-----------------|
| p50 (Median) | 50% of requests faster than this | Baseline + 50% |
| p90 | 90% of requests faster than this | Baseline + 100% |
| p95 | 95% of requests faster than this | Baseline + 200% |
| p99 | 99% of requests faster than this | Baseline + 500% |
| p99.9 | 99.9% of requests faster than this | Any degradation |

#### 6.1.2 Response Time Collection Script

```python
# metrics_collector.py
"""Performance metrics collection for Smart Distribution ERP"""

import time
import statistics
from collections import deque
from dataclasses import dataclass
from typing import Dict, List
import json


@dataclass
class ResponseMetrics:
    endpoint: str
    response_time_ms: float
    timestamp: float
    status_code: int
    success: bool


class MetricsCollector:
    """Collect and analyze performance metrics"""
    
    def __init__(self, window_size=10000):
        self.metrics: Dict[str, deque] = {}
        self.window_size = window_size
        self.start_time = time.time()
    
    def record(self, endpoint: str, response_time_ms: float, status_code: int, success: bool):
        if endpoint not in self.metrics:
            self.metrics[endpoint] = deque(maxlen=self.window_size)
        
        metric = ResponseMetrics(
            endpoint=endpoint,
            response_time_ms=response_time_ms,
            timestamp=time.time(),
            status_code=status_code,
            success=success
        )
        self.metrics[endpoint].append(metric)
    
    def get_percentile(self, endpoint: str, percentile: float) -> float:
        if endpoint not in self.metrics or not self.metrics[endpoint]:
            return 0.0
        
        times = [m.response_time_ms for m in self.metrics[endpoint]]
        times.sort()
        
        index = int(len(times) * (percentile / 100))
        return times[min(index, len(times) - 1)]
    
    def get_statistics(self, endpoint: str) -> Dict:
        if endpoint not in self.metrics or not self.metrics[endpoint]:
            return {}
        
        times = [m.response_time_ms for m in self.metrics[endpoint]]
        successes = sum(1 for m in self.metrics[endpoint] if m.success)
        total = len(self.metrics[endpoint])
        
        return {
            "endpoint": endpoint,
            "count": total,
            "success_count": successes,
            "error_count": total - successes,
            "error_rate": (total - successes) / total * 100,
            "min_ms": min(times),
            "max_ms": max(times),
            "mean_ms": statistics.mean(times),
            "median_ms": statistics.median(times),
            "p50_ms": self.get_percentile(endpoint, 50),
            "p90_ms": self.get_percentile(endpoint, 90),
            "p95_ms": self.get_percentile(endpoint, 95),
            "p99_ms": self.get_percentile(endpoint, 99),
            "stdev_ms": statistics.stdev(times) if len(times) > 1 else 0
        }
    
    def export_to_json(self, filename: str):
        data = {
            "export_time": time.time(),
            "duration_seconds": time.time() - self.start_time,
            "endpoints": [self.get_statistics(ep) for ep in self.metrics.keys()]
        }
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)


def export_to_prometheus_format(collector: MetricsCollector) -> str:
    output = []
    
    for endpoint in collector.metrics.keys():
        stats = collector.get_statistics(endpoint)
        
        output.append(f'# HELP erp_response_time_ms Response time in milliseconds')
        output.append(f'# TYPE erp_response_time_ms histogram')
        
        for percentile in [50, 90, 95, 99]:
            value = collector.get_percentile(endpoint, percentile)
            output.append(f'erp_response_time_ms{{endpoint="{endpoint}",percentile="p{percentile}"}} {value}')
        
        output.append(f'erp_request_count{{endpoint="{endpoint}"}} {stats["count"]}')
        output.append(f'erp_error_rate{{endpoint="{endpoint}"}} {stats["error_rate"]}')
    
    return '\n'.join(output)
```

### 6.2 Throughput Metrics

| Metric | Definition | Collection Method |
|--------|------------|-------------------|
| Requests/Second | Total HTTP requests per second | Web server logs |
| Transactions/Second | Business transactions per second | Application logs |
| Sales Orders/Hour | Orders created per hour | Database query |
| API Calls/Minute | External API calls per minute | API gateway logs |
| Report Generation Rate | Reports per hour | Application metrics |

### 6.3 Error Rate Metrics

| Error Category | Definition | Target |
|----------------|------------|--------|
| HTTP 5xx Rate | Server errors percentage | < 0.1% |
| HTTP 4xx Rate | Client errors percentage | < 1% |
| Timeout Rate | Request timeout percentage | < 0.5% |
| Database Error Rate | DB error percentage | < 0.01% |
| Business Logic Error | Application error percentage | < 0.1% |

### 6.4 Resource Utilization Metrics

#### 6.4.1 CPU Metrics

| Metric | Target | Alert | Critical |
|--------|--------|-------|----------|
| Average CPU | < 50% | > 70% | > 90% |
| Peak CPU | < 70% | > 85% | > 95% |
| Load Average | < CPU cores x 0.7 | > CPU cores | > CPU cores x 2 |
| I/O Wait | < 5% | > 10% | > 20% |

#### 6.4.2 Memory Metrics

| Metric | Target | Alert | Critical |
|--------|--------|-------|----------|
| Used Memory | < 60% | > 80% | > 90% |
| Odoo Process | < 2GB | > 3GB | > 4GB |
| PostgreSQL | < 4GB | > 6GB | > 8GB |
| Cache Hit Ratio | > 99% | < 95% | < 90% |
| Swap Usage | 0% | > 10% | > 25% |

#### 6.4.3 Disk I/O Metrics

| Metric | Target | Alert | Critical |
|--------|--------|-------|----------|
| Read IOPS | < 500 | > 1000 | > 2000 |
| Write IOPS | < 300 | > 800 | > 1500 |
| Read Latency | < 5ms | > 10ms | > 20ms |
| Write Latency | < 5ms | > 10ms | > 20ms |
| Disk Usage | < 70% | > 85% | > 95% |

### 6.5 Database Metrics

| Metric | Target | Alert | Critical |
|--------|--------|-------|----------|
| Active Connections | < 80% of max | > 90% | > 95% |
| Idle Connections | < 20 | > 50 | > 100 |
| Query Time (avg) | < 10ms | > 50ms | > 100ms |
| Query Time (max) | < 1s | > 5s | > 10s |
| Lock Waits | 0/min | > 10/min | > 50/min |
| Deadlocks | 0 | > 0 | > 5/day |
| Replication Lag | < 5s | > 30s | > 60s |

---

## 7. PERFORMANCE TEST ENVIRONMENT

### 7.1 Hardware Specifications

#### 7.1.1 Production Environment Reference

| Component | Production Spec | Test Environment Spec | Notes |
|-----------|----------------|----------------------|-------|
| Application Servers | 3x (4 vCPU, 8GB RAM) | 2x (4 vCPU, 8GB RAM) | Scale down for cost |
| Database Server | 1x (8 vCPU, 32GB RAM, SSD) | 1x (8 vCPU, 32GB RAM, SSD) | Match production |
| Read Replica | 2x (4 vCPU, 16GB RAM) | 1x (4 vCPU, 16GB RAM) | Single replica |
| Cache/Session | 1x (2 vCPU, 4GB RAM) | 1x (2 vCPU, 4GB RAM) | Redis cluster |
| Load Balancer | 1x (2 vCPU, 4GB RAM) | 1x (2 vCPU, 4GB RAM) | Nginx |

#### 7.1.2 Test Environment Configuration

```yaml
# docker-compose.test.yml
version: '3.8'

services:
  odoo-test:
    build: ./odoo
    deploy:
      replicas: 2
      resources:
        limits:
          cpus: '4'
          memory: 8G
    environment:
      - HOST=db-test
      - USER=odoo
      - PASSWORD=${DB_PASSWORD}
      - DB_NAME=smart_distribution_test
    volumes:
      - ./addons:/mnt/extra-addons
    depends_on:
      - db-test
      - redis-test

  db-test:
    image: postgres:15
    deploy:
      resources:
        limits:
          cpus: '8'
          memory: 32G
    environment:
      - POSTGRES_DB=smart_distribution_test
      - POSTGRES_PASSWORD=${DB_PASSWORD}
      - POSTGRES_USER=odoo
    volumes:
      - postgres-data:/var/lib/postgresql/data
      - ./postgresql.conf:/etc/postgresql/postgresql.conf
    command: postgres -c config_file=/etc/postgresql/postgresql.conf

  redis-test:
    image: redis:7-alpine
    deploy:
      resources:
        limits:
          cpus: '2'
          memory: 4G
    volumes:
      - redis-data:/data

  nginx-test:
    image: nginx:alpine
    ports:
      - "8080:80"
      - "8443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
    depends_on:
      - odoo-test

volumes:
  postgres-data:
  redis-data:
```

### 7.2 Database Size and Data Volume

#### 7.2.1 Representative Data Sets

| Entity | Production Volume | Test Volume | Generation Method |
|--------|------------------|-------------|-------------------|
| Products | 500+ SKUs | 500+ SKUs | Production data clone |
| Customers | 500+ | 500+ | Anonymized production |
| Suppliers | 50+ | 50+ | Production data clone |
| Sales Orders | 10,000+/year | 50,000 | Synthetic generation |
| LCs | 200+/year | 1,000 | Synthetic generation |
| Inventory Transactions | 100,000+/year | 500,000 | Synthetic generation |
| Financial Transactions | 50,000+/year | 200,000 | Synthetic generation |

#### 7.2.2 Data Generation Script

```python
# generate_test_data.py
"""Generate representative test data for performance testing"""

import random
from datetime import datetime, timedelta
from odoo import api, SUPERUSER_ID

def generate_test_data(env, scale_factor=1):
    """
    Generate test data scaled by factor
    scale_factor: 1 = minimal, 5 = normal, 10 = stress test
    """
    
    # Generate products if needed
    existing_products = env['product.product'].search_count([])
    target_products = 500 * scale_factor
    
    if existing_products < target_products:
        print(f"Generating {target_products - existing_products} products...")
        generate_products(env, target_products - existing_products)
    
    # Generate sales orders
    target_orders = 10000 * scale_factor
    existing_orders = env['sale.order'].search_count([])
    
    if existing_orders < target_orders:
        print(f"Generating {target_orders - existing_orders} sales orders...")
        generate_sales_orders(env, target_orders - existing_orders)
    
    # Generate LCs
    target_lcs = 200 * scale_factor
    existing_lcs = env['lc.management'].search_count([])
    
    if existing_lcs < target_lcs:
        print(f"Generating {target_lcs - existing_lcs} LCs...")
        generate_lcs(env, target_lcs - existing_lcs)
    
    print("Test data generation complete!")


def generate_products(env, count):
    """Generate test products"""
    categories = env['product.category'].search([])
    uom = env.ref('uom.product_uom_unit')
    
    products = []
    for i in range(count):
        product = {
            'name': f'Test Product {i+1}',
            'default_code': f'TEST-{i+1:06d}',
            'categ_id': random.choice(categories).id if categories else 1,
            'uom_id': uom.id,
            'uom_po_id': uom.id,
            'type': 'product',
            'list_price': random.uniform(10, 1000),
            'standard_price': random.uniform(5, 800),
            'sale_ok': True,
            'purchase_ok': True,
        }
        products.append(product)
    
    # Batch create
    batch_size = 100
    for i in range(0, len(products), batch_size):
        batch = products[i:i+batch_size]
        env['product.product'].create(batch)
        env.cr.commit()
        print(f"  Created {min(i+batch_size, len(products))}/{len(products)} products")


def generate_sales_orders(env, count):
    """Generate test sales orders"""
    customers = env['res.partner'].search([('customer_rank', '>', 0)])
    products = env['product.product'].search([('sale_ok', '=', True)])
    
    if not customers or not products:
        print("  Skipping: No customers or products found")
        return
    
    batch_size = 50
    for i in range(0, count, batch_size):
        for j in range(min(batch_size, count - i)):
            order_lines = []
            for _ in range(random.randint(1, 5)):
                product = random.choice(products)
                order_lines.append((0, 0, {
                    'product_id': product.id,
                    'product_uom_qty': random.randint(1, 100)
                }))
            
            order = env['sale.order'].create({
                'partner_id': random.choice(customers).id,
                'order_line': order_lines,
                'date_order': datetime.now() - timedelta(days=random.randint(0, 365))
            })
            
            # Randomly confirm some orders
            if random.random() > 0.3:
                order.action_confirm()
        
        env.cr.commit()
        print(f"  Created {min(i+batch_size, count)}/{count} orders")


def generate_lcs(env, count):
    """Generate test LCs"""
    banks = env['res.bank'].search([])
    suppliers = env['res.partner'].search([('supplier_rank', '>', 0)])
    
    if not banks or not suppliers:
        print("  Skipping: No banks or suppliers found")
        return
    
    for i in range(count):
        lc = env['lc.management'].create({
            'name': f'LC-TEST-{i+1:06d}',
            'bank_id': random.choice(banks).id,
            'supplier_id': random.choice(suppliers).id,
            'amount_usd': random.randint(10000, 100000),
            'lc_date': datetime.now() - timedelta(days=random.randint(0, 365)),
            'expiry_date': datetime.now() + timedelta(days=random.randint(30, 180)),
            'incoterm': random.choice(['FOB', 'CIF', 'CFR', 'EXW']),
            'currency_id': 2,  # USD
            'state': random.choice(['draft', 'submitted', 'opened', 'documents_received'])
        })
    
    env.cr.commit()
    print(f"  Created {count} LCs")


if __name__ == '__main__':
    import odoo
    from odoo.tools.config import config
    
    # Initialize Odoo
    config.parse_config(['-c', '/etc/odoo/odoo.conf'])
    odoo.service.server.load_server_wide_modules()
    
    # Create environment
    registry = odoo.registry('smart_distribution_test')
    with registry.cursor() as cr:
        env = api.Environment(cr, SUPERUSER_ID, {})
        generate_test_data(env, scale_factor=5)
```

### 7.3 Network Configuration

#### 7.3.1 Network Latency Simulation

```python
# network_simulation.py
"""Simulate realistic network conditions for Bangladesh users"""

import time
import random

class NetworkSimulator:
    """Simulate network conditions typical for Bangladesh"""
    
    # Typical network conditions in Bangladesh
    CONDITIONS = {
        'office_fiber': {'latency': (10, 30), 'jitter': 5, 'packet_loss': 0.001},
        'office_broadband': {'latency': (30, 80), 'jitter': 15, 'packet_loss': 0.01},
        'mobile_4g': {'latency': (50, 150), 'jitter': 30, 'packet_loss': 0.02},
        'mobile_3g': {'latency': (100, 300), 'jitter': 50, 'packet_loss': 0.05},
        'field_office': {'latency': (80, 200), 'jitter': 40, 'packet_loss': 0.03}
    }
    
    def __init__(self, condition='office_broadband'):
        self.condition = self.CONDITIONS.get(condition, self.CONDITIONS['office_broadband'])
    
    def simulate_latency(self):
        """Add simulated network latency"""
        latency = random.uniform(*self.condition['latency'])
        jitter = random.uniform(-self.condition['jitter'], self.condition['jitter'])
        time.sleep((latency + jitter) / 1000)
    
    def should_drop_packet(self):
        """Determine if packet should be dropped"""
        return random.random() < self.condition['packet_loss']


# Integration with Locust
class NetworkAwareUser(HttpUser):
    """User with network simulation"""
    
    def __init__(self, environment):
        super().__init__(environment)
        self.network = NetworkSimulator('office_broadband')
    
    def request(self, method, url, **kwargs):
        # Simulate network latency
        self.network.simulate_latency()
        
        # Simulate packet loss
        if self.network.should_drop_packet():
            raise Exception("Simulated packet loss")
        
        return super().request(method, url, **kwargs)
```

### 7.4 Monitoring Tools

#### 7.4.1 Prometheus Configuration

```yaml
# prometheus.yml
global:
  scrape_interval: 15s
  evaluation_interval: 15s

alerting:
  alertmanagers:
    - static_configs:
        - targets: ['alertmanager:9093']

rule_files:
  - /etc/prometheus/rules/*.yml

scrape_configs:
  - job_name: 'prometheus'
    static_configs:
      - targets: ['localhost:9090']

  - job_name: 'odoo-app'
    static_configs:
      - targets: ['odoo-test:8069']
    metrics_path: /metrics
    scrape_interval: 5s

  - job_name: 'postgres'
    static_configs:
      - targets: ['postgres-exporter:9187']

  - job_name: 'node-exporter'
    static_configs:
      - targets: ['node-exporter:9100']

  - job_name: 'nginx'
    static_configs:
      - targets: ['nginx-exporter:9113']

  - job_name: 'redis'
    static_configs:
      - targets: ['redis-exporter:9121']
```

#### 7.4.2 Grafana Dashboard Configuration

```json
{
  "dashboard": {
    "title": "Smart Distribution ERP - Performance",
    "tags": ["odoo", "performance", "smart-distribution"],
    "timezone": "Asia/Dhaka",
    "panels": [
      {
        "id": 1,
        "title": "Response Time (p95)",
        "type": "graph",
        "targets": [
          {
            "expr": "histogram_quantile(0.95, rate(erp_response_time_ms_bucket[5m]))",
            "legendFormat": "{{endpoint}}"
          }
        ],
        "yAxes": [{"unit": "ms"}],
        "alert": {
          "conditions": [
            {
              "evaluator": {"params": [3000], "type": "gt"},
              "operator": {"type": "and"},
              "query": {"params": ["A", "5m", "now"]},
              "reducer": {"type": "avg"}
            }
          ]
        }
      },
      {
        "id": 2,
        "title": "Request Rate",
        "type": "graph",
        "targets": [
          {
            "expr": "rate(erp_request_count[1m])",
            "legendFormat": "{{endpoint}}"
          }
        ],
        "yAxes": [{"unit": "reqps"}]
      },
      {
        "id": 3,
        "title": "Error Rate",
        "type": "singlestat",
        "targets": [
          {
            "expr": "sum(rate(erp_error_rate[5m])) / sum(rate(erp_request_count[5m])) * 100"
          }
        ],
        "gauge": {"show": true, "thresholds": [0.1, 0.5, 1.0]}
      },
      {
        "id": 4,
        "title": "Active Users",
        "type": "singlestat",
        "targets": [
          {
            "expr": "odoo_active_sessions"
          }
        ]
      },
      {
        "id": 5,
        "title": "Database Connections",
        "type": "graph",
        "targets": [
          {
            "expr": "pg_stat_activity_count{datname=\"smart_distribution_prod\"}"
          }
        ]
      },
      {
        "id": 6,
        "title": "Cache Hit Ratio",
        "type": "singlestat",
        "targets": [
          {
            "expr": "pg_stat_database_blks_hit / (pg_stat_database_blks_hit + pg_stat_database_blks_read)"
          }
        ]
      }
    ]
  }
}
```

---

## 8. PERFORMANCE ISSUES REMEDIATION

### 8.1 Bottleneck Identification Process

#### 8.1.1 Identification Workflow

```
1. Monitor Performance Metrics
        |
        v
2. Detect Anomaly (Threshold Breach)
        |
        v
3. Classify Issue Type
   - CPU bound?
   - Memory bound?
   - I/O bound?
   - Network bound?
   - Database bound?
        |
        v
4. Drill Down Analysis
   - Application profiling
   - Database query analysis
   - System resource monitoring
        |
        v
5. Root Cause Identification
        |
        v
6. Implement Fix
        |
        v
7. Retest and Validate
        |
        v
8. Document Resolution
```

#### 8.1.2 Common Bottleneck Patterns

| Symptom | Likely Cause | Investigation Tools |
|---------|-------------|---------------------|
| High CPU, Low DB activity | Python code inefficiency | cProfile, line_profiler |
| High DB CPU, Slow queries | Missing indexes, N+1 queries | EXPLAIN ANALYZE, pg_stat_statements |
| High Memory usage | Memory leaks, Large datasets | memory_profiler, objgraph |
| Slow page loads, High I/O wait | Disk bottleneck | iostat, pg_stat_user_tables |
| Connection timeouts | Connection pool exhaustion | pg_stat_activity, netstat |
| Network latency | Infrastructure/ISP issues | ping, traceroute, mtr |

### 8.2 Optimization Techniques

#### 8.2.1 Caching Strategies

```python
# odoo_caching_optimizations.py

# 1. ORM Cache Decorators
from odoo import api, models
from odoo.tools import ormcache

class ResPartner(models.Model):
    _inherit = 'res.partner'
    
    @ormcache('self.id')
    def get_credit_limit(self):
        """Cache credit limit calculation"""
        return self.credit_limit
    
    @api.model
    @ormcache()
    def get_all_customers(self):
        """Cache customer list"""
        return self.search([('customer_rank', '>', 0)]).ids


# 2. HTTP Response Caching (Controller)
from odoo import http
from odoo.http import request

class CustomerPortal(http.Controller):
    
    @http.route('/portal/customers', type='http', auth='user', website=True)
    def customer_list(self, **kw):
        # Cache for 5 minutes
        return request.render('portal.customer_list', {
            'customers': request.env['res.partner'].get_all_customers()
        }, headers={'Cache-Control': 'max-age=300'})


# 3. Redis Cache Backend Configuration
# odoo.conf
cache_mode = redis
redis_host = localhost
redis_port = 6379
redis_db = 1
redis_password = 
limit_time_cpu = 60
limit_time_real = 120
```

#### 8.2.2 Database Indexing

```sql
-- Critical Indexes for Smart Distribution ERP

-- 1. Sales Order Indexes
CREATE INDEX CONCURRENTLY idx_sale_order_date_state 
ON sale_order(date_order DESC, state) 
WHERE state NOT IN ('cancel');

CREATE INDEX CONCURRENTLY idx_sale_order_partner_date 
ON sale_order(partner_id, date_order DESC);

-- 2. LC Management Indexes
CREATE INDEX CONCURRENTLY idx_lc_management_expiry 
ON lc_management(expiry_date) 
WHERE state NOT IN ('closed', 'cancelled');

CREATE INDEX CONCURRENTLY idx_lc_management_supplier 
ON lc_management(supplier_id, lc_date DESC);

-- 3. Inventory Indexes
CREATE INDEX CONCURRENTLY idx_stock_quant_product_location 
ON stock_quant(product_id, location_id) 
WHERE quantity > 0;

CREATE INDEX CONCURRENTLY idx_stock_quant_location_usage 
ON stock_quant(location_id) 
INCLUDE (product_id, quantity);

-- 4. Product Search Indexes
CREATE INDEX CONCURRENTLY idx_product_template_name_trgm 
ON product_template USING gin(name gin_trgm_ops);

-- 5. Composite Index for Common Queries
CREATE INDEX CONCURRENTLY idx_sale_order_line_order_product 
ON sale_order_line(order_id, product_id);

-- 6. Partial Index for Active Records
CREATE INDEX CONCURRENTLY idx_account_move_active 
ON account_move(date, state) 
WHERE state = 'posted';
```

#### 8.2.3 Query Optimization

```python
# query_optimizations.py

# 1. Avoid N+1 Queries - Use prefetch
# BAD: N+1 queries
for order in self.env['sale.order'].search([]):
    print(order.partner_id.name)  # Query for each order

# GOOD: Single query with prefetch
orders = self.env['sale.order'].search([])
orders.mapped('partner_id.name')  # Batched query


# 2. Use read_group for aggregations
# BAD: Loading all records
orders = self.env['sale.order'].search([])
total = sum(order.amount_total for order in orders)

# GOOD: Database aggregation
result = self.env['sale.order'].read_group(
    domain=[],
    fields=['amount_total:sum'],
    groupby=[]
)
total = result[0]['amount_total']


# 3. Use filtered instead of search when possible
# BAD: Additional search
products = self.env['product.product'].search([])
for product in products:
    stock = self.env['stock.quant'].search([
        ('product_id', '=', product.id)
    ])

# GOOD: Prefetch and filter
quants = self.env['stock.quant'].search([])
for product in products:
    stock = quants.filtered(lambda q: q.product_id == product)


# 4. Batch operations
# BAD: Individual creates
for i in range(1000):
    self.env['note.note'].create({'name': f'Note {i}'})

# GOOD: Batch create
self.env['note.note'].create([
    {'name': f'Note {i}'} for i in range(1000)
])
```

### 8.3 Retest Procedures

#### 8.3.1 Regression Testing Protocol

| Step | Action | Criteria |
|------|--------|----------|
| 1 | Document baseline metrics | Before optimization |
| 2 | Implement optimization | Code/database changes |
| 3 | Unit test the fix | Pass all unit tests |
| 4 | Run targeted performance test | Improvement > 20% |
| 5 | Run full regression suite | No degradation |
| 6 | Run endurance test (2 hours) | Stable performance |
| 7 | Compare before/after metrics | Document improvement |
| 8 | Update performance baseline | New target values |

#### 8.3.2 Performance Regression Test Script

```python
# performance_regression_test.py
"""Automated performance regression testing"""

import json
import sys
from datetime import datetime

class PerformanceRegressionTest:
    """Compare performance metrics before and after optimization"""
    
    def __init__(self, baseline_file, current_file):
        with open(baseline_file) as f:
            self.baseline = json.load(f)
        with open(current_file) as f:
            self.current = json.load(f)
        
        self.results = []
    
    def compare_endpoint(self, endpoint_name):
        """Compare metrics for a specific endpoint"""
        baseline_ep = next(
            (ep for ep in self.baseline['endpoints'] if ep['endpoint'] == endpoint_name),
            None
        )
        current_ep = next(
            (ep for ep in self.current['endpoints'] if ep['endpoint'] == endpoint_name),
            None
        )
        
        if not baseline_ep or not current_ep:
            return None
        
        comparison = {
            'endpoint': endpoint_name,
            'baseline_p95': baseline_ep['p95_ms'],
            'current_p95': current_ep['p95_ms'],
            'improvement_pct': ((baseline_ep['p95_ms'] - current_ep['p95_ms']) / baseline_ep['p95_ms']) * 100,
            'baseline_error_rate': baseline_ep['error_rate'],
            'current_error_rate': current_ep['error_rate'],
            'regression': current_ep['p95_ms'] > baseline_ep['p95_ms'] * 1.1  # 10% threshold
        }
        
        return comparison
    
    def run_comparison(self):
        """Run full comparison across all endpoints"""
        endpoints = set(
            ep['endpoint'] for ep in self.baseline['endpoints']
        ) | set(
            ep['endpoint'] for ep in self.current['endpoints']
        )
        
        for endpoint in endpoints:
            result = self.compare_endpoint(endpoint)
            if result:
                self.results.append(result)
        
        return self.results
    
    def generate_report(self):
        """Generate regression test report"""
        regressions = [r for r in self.results if r['regression']]
        improvements = [r for r in self.results if r['improvement_pct'] > 10]
        
        report = {
            'timestamp': datetime.now().isoformat(),
            'summary': {
                'total_endpoints': len(self.results),
                'regressions': len(regressions),
                'significant_improvements': len(improvements)
            },
            'regressions': regressions,
            'improvements': improvements,
            'all_results': self.results
        }
        
        return report
    
    def assert_no_regression(self):
        """Fail if any significant regression found"""
        regressions = [r for r in self.results if r['regression']]
        if regressions:
            print("PERFORMANCE REGRESSIONS DETECTED:")
            for r in regressions:
                print(f"  {r['endpoint']}: {r['baseline_p95']:.0f}ms -> {r['current_p95']:.0f}ms "
                      f"({r['improvement_pct']:+.1f}%)")
            sys.exit(1)
        else:
            print("No significant performance regressions detected.")
            sys.exit(0)


if __name__ == '__main__':
    import argparse
    
    parser = argparse.ArgumentParser()
    parser.add_argument('baseline', help='Baseline metrics JSON file')
    parser.add_argument('current', help='Current metrics JSON file')
    parser.add_argument('--report', help='Output report file')
    args = parser.parse_args()
    
    test = PerformanceRegressionTest(args.baseline, args.current)
    test.run_comparison()
    
    report = test.generate_report()
    
    if args.report:
        with open(args.report, 'w') as f:
            json.dump(report, f, indent=2)
    
    test.assert_no_regression()
```

---

## 9. PERFORMANCE TEST REPORT FORMAT

### 9.1 Executive Summary Template

```markdown
# Performance Test Report
## Smart Distribution ERP Implementation

**Test Date:** [Date]  
**Test Environment:** [Environment Name]  
**Test Duration:** [Duration]  
**Test Engineer:** [Name]  

---

### Executive Summary

**Overall Status:** [PASS / CONDITIONAL PASS / FAIL]

**Key Findings:**
- System successfully handles [X] concurrent users
- Average response time: [X]ms (Target: < 3000ms)
- p95 response time: [X]ms (Target: < 5000ms)
- Error rate: [X]% (Target: < 0.1%)
- Database performance: [Status]

**Critical Issues:** [Count]
**Warning Issues:** [Count]
**Recommendations:** [Count]

---

### Test Scope

**Modules Tested:**
- Sales & CRM
- Inventory Management
- LC Management
- Landing Cost Calculation
- Accounting
- Manufacturing

**Test Scenarios Executed:**
- Load Testing: 10 scenarios
- Scenario-Based Testing: 15 scenarios
- Database Testing: 5 scenarios
- Total: 30 scenarios

---

### Performance Metrics Summary

| Metric | Target | Actual | Status |
|--------|--------|--------|--------|
| Page Load (p95) | < 3s | [Value] | [Icon] |
| API Response (p95) | < 1s | [Value] | [Icon] |
| DB Query (p95) | < 500ms | [Value] | [Icon] |
| Concurrent Users | 70+ | [Value] | [Icon] |
| Error Rate | < 0.1% | [Value] | [Icon] |
| CPU Usage (Peak) | < 80% | [Value] | [Icon] |
| Memory Usage (Peak) | < 85% | [Value] | [Icon] |

---

### Bottlenecks Identified

| Priority | Component | Issue | Impact | Recommendation |
|----------|-----------|-------|--------|----------------|
| High | [Component] | [Description] | [Impact] | [Action] |
| Medium | [Component] | [Description] | [Impact] | [Action] |
| Low | [Component] | [Description] | [Impact] | [Action] |

---

### Recommendations

1. **[Priority]** [Recommendation description]
2. **[Priority]** [Recommendation description]
3. **[Priority]** [Recommendation description]

---

### Appendices

- Appendix A: Detailed Metrics
- Appendix B: Test Scripts
- Appendix C: Database Analysis
- Appendix D: System Resource Graphs
```

### 9.2 Detailed Metrics Table Format

| Endpoint/Operation | Count | Min | Max | Mean | p50 | p90 | p95 | p99 | Error Rate | Status |
|-------------------|-------|-----|-----|------|-----|-----|-----|-----|------------|--------|
| Login | 1000 | 120 | 450 | 180 | 175 | 280 | 320 | 400 | 0.0% | PASS |
| Dashboard Load | 1000 | 800 | 3500 | 1200 | 1150 | 1800 | 2100 | 2800 | 0.0% | PASS |
| Sales Order Create | 500 | 500 | 8500 | 1800 | 1600 | 3200 | 4500 | 6800 | 0.2% | WARN |
| LC Calculation | 200 | 1500 | 25000 | 5200 | 4800 | 8500 | 12000 | 18000 | 0.5% | FAIL |

### 9.3 Performance Test Report Generation Script

```python
# generate_performance_report.py
"""Generate performance test report from metrics data"""

import json
from datetime import datetime
from jinja2 import Template

REPORT_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Performance Test Report - Smart Distribution ERP</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; }
        h1 { color: #333; }
        h2 { color: #666; border-bottom: 2px solid #ddd; padding-bottom: 10px; }
        table { border-collapse: collapse; width: 100%; margin: 20px 0; }
        th, td { border: 1px solid #ddd; padding: 12px; text-align: left; }
        th { background-color: #4CAF50; color: white; }
        tr:nth-child(even) { background-color: #f2f2f2; }
        .pass { color: green; font-weight: bold; }
        .warn { color: orange; font-weight: bold; }
        .fail { color: red; font-weight: bold; }
        .metric-card { 
            display: inline-block; 
            margin: 10px; 
            padding: 20px; 
            border: 1px solid #ddd; 
            border-radius: 5px;
            min-width: 200px;
        }
        .metric-value { font-size: 32px; font-weight: bold; }
        .metric-label { font-size: 14px; color: #666; }
    </style>
</head>
<body>
    <h1>Performance Test Report</h1>
    <h2>Smart Distribution ERP Implementation</h2>
    
    <div class="summary">
        <p><strong>Test Date:</strong> {{ report_date }}</p>
        <p><strong>Environment:</strong> {{ environment }}</p>
        <p><strong>Duration:</strong> {{ duration }}</p>
        <p><strong>Overall Status:</strong> <span class="{{ overall_status|lower }}">{{ overall_status }}</span></p>
    </div>
    
    <h2>Key Metrics</h2>
    <div class="metrics">
        {% for metric in key_metrics %}
        <div class="metric-card">
            <div class="metric-value {{ metric.status|lower }}">{{ metric.value }}</div>
            <div class="metric-label">{{ metric.name }}</div>
            <div class="metric-label">Target: {{ metric.target }}</div>
        </div>
        {% endfor %}
    </div>
    
    <h2>Detailed Results</h2>
    <table>
        <thead>
            <tr>
                <th>Endpoint</th>
                <th>Requests</th>
                <th>Mean (ms)</th>
                <th>p95 (ms)</th>
                <th>p99 (ms)</th>
                <th>Error Rate</th>
                <th>Status</th>
            </tr>
        </thead>
        <tbody>
            {% for result in results %}
            <tr>
                <td>{{ result.endpoint }}</td>
                <td>{{ result.count }}</td>
                <td>{{ "%.0f"|format(result.mean_ms) }}</td>
                <td>{{ "%.0f"|format(result.p95_ms) }}</td>
                <td>{{ "%.0f"|format(result.p99_ms) }}</td>
                <td>{{ "%.2f"|format(result.error_rate) }}%</td>
                <td class="{{ result.status|lower }}">{{ result.status }}</td>
            </tr>
            {% endfor %}
        </tbody>
    </table>
    
    <h2>Bottlenecks Identified</h2>
    {% if bottlenecks %}
    <table>
        <thead>
            <tr>
                <th>Priority</th>
                <th>Component</th>
                <th>Issue</th>
                <th>Recommendation</th>
            </tr>
        </thead>
        <tbody>
            {% for bottleneck in bottlenecks %}
            <tr>
                <td>{{ bottleneck.priority }}</td>
                <td>{{ bottleneck.component }}</td>
                <td>{{ bottleneck.issue }}</td>
                <td>{{ bottleneck.recommendation }}</td>
            </tr>
            {% endfor %}
        </tbody>
    </table>
    {% else %}
    <p>No significant bottlenecks identified.</p>
    {% endif %}
    
    <h2>Recommendations</h2>
    <ol>
        {% for rec in recommendations %}
        <li><strong>[{{ rec.priority }}]</strong> {{ rec.description }}</li>
        {% endfor %}
    </ol>
    
    <footer>
        <p>Report generated on {{ report_date }} by Smart Distribution ERP Performance Testing Framework</p>
    </footer>
</body>
</html>
'''

def generate_report(metrics_file, output_file):
    """Generate HTML report from metrics JSON"""
    
    with open(metrics_file) as f:
        data = json.load(f)
    
    # Calculate status for each endpoint
    for result in data['results']:
        if result['error_rate'] > 0.5 or result['p95_ms'] > 5000:
            result['status'] = 'FAIL'
        elif result['error_rate'] > 0.1 or result['p95_ms'] > 3000:
            result['status'] = 'WARN'
        else:
            result['status'] = 'PASS'
    
    # Determine overall status
    fail_count = sum(1 for r in data['results'] if r['status'] == 'FAIL')
    overall_status = 'FAIL' if fail_count > 0 else 'PASS'
    
    template = Template(REPORT_TEMPLATE)
    html = template.render(
        report_date=datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        environment=data.get('environment', 'Test'),
        duration=data.get('duration', 'N/A'),
        overall_status=overall_status,
        key_metrics=data.get('key_metrics', []),
        results=data['results'],
        bottlenecks=data.get('bottlenecks', []),
        recommendations=data.get('recommendations', [])
    )
    
    with open(output_file, 'w') as f:
        f.write(html)
    
    print(f"Report generated: {output_file}")

if __name__ == '__main__':
    import sys
    if len(sys.argv) != 3:
        print("Usage: python generate_performance_report.py <metrics.json> <output.html>")
        sys.exit(1)
    
    generate_report(sys.argv[1], sys.argv[2])
```

---

## 10. APPENDICES

### Appendix A: Test Data Files

#### A.1 User Credentials CSV Format (users.csv)

```csv
username,password,db,role
sales01,test123,smart_distribution_test,sales
sales02,test123,smart_distribution_test,sales
sales03,test123,smart_distribution_test,sales
warehouse01,test123,smart_distribution_test,warehouse
warehouse02,test123,smart_distribution_test,warehouse
import01,test123,smart_distribution_test,import
finance01,test123,smart_distribution_test,finance
admin,admin123,smart_distribution_test,admin
```

#### A.2 Test Configuration Files

```json
// test_config.json
{
  "environments": {
    "staging": {
      "base_url": "https://staging.smartdistributionbd.com",
      "database": "smart_distribution_staging",
      "concurrent_users": 50
    },
    "production": {
      "base_url": "https://erp.smartdistributionbd.com",
      "database": "smart_distribution_prod",
      "concurrent_users": 70
    }
  },
  "test_scenarios": {
    "normal_load": {
      "users": 20,
      "duration": 7200,
      "ramp_up": 300
    },
    "peak_load": {
      "users": 70,
      "duration": 14400,
      "ramp_up": 600
    },
    "stress_test": {
      "users": 150,
      "duration": 3600,
      "ramp_up": 900
    }
  }
}
```

### Appendix B: Running the Tests

#### B.1 JMeter Execution Commands

```bash
# Run with GUI (for development)
./jmeter.sh -t SD_Login_Dashboard.jmx

# Run in headless mode (for CI/CD)
./jmeter.sh -n -t SD_Login_Dashboard.jmx \
  -l results/login_dashboard.jtl \
  -e -o results/dashboard \
  -Jbase_url=erp.smartdistributionbd.com \
  -Jthreads=20 \
  -Jduration=3600

# Run all test plans
for plan in *.jmx; do
  ./jmeter.sh -n -t "$plan" -l "results/$(basename $plan .jmx).jtl"
done
```

#### B.2 Locust Execution Commands

```bash
# Run with web UI
locust -f locust_erp_load.py --host=https://erp.smartdistributionbd.com

# Run headless with specific load
locust -f locust_erp_load.py \
  --headless \
  --users 70 \
  --spawn-rate 5 \
  --run-time 4h \
  --host=https://erp.smartdistributionbd.com \
  --csv=results/erp_load

# Run distributed (multiple workers)
# Master
locust -f locust_erp_load.py --master --host=https://erp.smartdistributionbd.com

# Workers (run on multiple machines)
locust -f locust_erp_load.py --worker --master-host=<master-ip>
```

### Appendix C: Quick Reference

| Task | Command | Reference |
|------|---------|-----------|
| Run normal load test | `locust -f locust_erp_load.py --users 20 --run-time 2h` | Section 4.2 |
| Run peak load test | `locust -f locust_erp_load.py --users 70 --run-time 4h` | Section 4.2 |
| Analyze DB queries | `psql -f query_set_2.sql` | Section 4.3 |
| Check index usage | Query 1.4 | Section 4.3 |
| Generate report | `python generate_performance_report.py` | Section 9.3 |
| Monitor in real-time | Grafana dashboard | Section 7.4 |

---

**Document End**

*This document is part of the Smart Distribution ERP Implementation project documentation. For questions or clarifications, contact the QA Lead or Enterprise Architect.*

**Document History:**
| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-02-03 | QA Lead | Initial draft |

