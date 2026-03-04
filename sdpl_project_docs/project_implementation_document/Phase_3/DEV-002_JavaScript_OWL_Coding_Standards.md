# JAVASCRIPT/OWL CODING STANDARDS DOCUMENT
## Smart Distribution ERP Implementation
### DEV-002 | Phase 3: Development Standards & Database

---

**Document Control**
| Attribute | Details |
|-----------|---------|
| Document ID | DEV-002 |
| Version | 1.0 |
| Status | Final |
| Author | Lead Enterprise Architect |
| Date | February 03, 2026 |
| Classification | Internal - Technical Standard |

---

## TABLE OF CONTENTS

1. [Executive Summary](#1-executive-summary)
2. [JavaScript ES6+ Standards](#2-javascript-es6-standards)
3. [OWL Framework Standards](#3-owl-framework-standards)
4. [QWeb Template Standards](#4-qweb-template-standards)
5. [Component Architecture](#5-component-architecture)
6. [State Management](#6-state-management)
7. [Code Quality Standards](#7-code-quality-standards)
8. [Frontend Performance](#8-frontend-performance)
9. [Testing Standards](#9-testing-standards)
10. [Security Standards](#10-security-standards)
11. [Appendices](#11-appendices)

---

## 1. EXECUTIVE SUMMARY

### 1.1 Purpose

This document establishes the definitive JavaScript and OWL (Odoo Web Library) coding standards for the Smart Distribution ERP Implementation project. All frontend code developed for Odoo 19 Community Edition MUST adhere to these standards.

### 1.2 Technology Context

| Technology | Version | Purpose |
|------------|---------|---------|
| OWL Framework | 2.x | Reactive UI framework |
| JavaScript | ES2022+ | Programming language |
| QWeb | Native | Template engine |
| jQuery | 3.6.x | DOM manipulation (legacy support) |
| Bootstrap | 4.6.x | CSS framework |

### 1.3 Quality Gates

All JavaScript code MUST pass:
- ESLint with project configuration
- 80% minimum code coverage
- No console.log in production code
- Maximum 20 lines per function (preferred)

---

## 2. JAVASCRIPT ES6+ STANDARDS

### 2.1 Modern JavaScript Features

**MANDATORY:** Use ES6+ features for cleaner, more maintainable code.

#### 2.1.1 Arrow Functions

```javascript
// CORRECT - Use arrow functions for callbacks
const openLCs = lcList.filter(lc => lc.state === 'opened');
const totalValue = lcList.reduce((sum, lc) => sum + lc.value, 0);

// CORRECT - Arrow functions preserve 'this' context
class LCDashboard extends Component {
    setup() {
        this.state = useState({ count: 0 });
        
        // Arrow function preserves 'this'
        this.handleClick = () => {
            this.state.count++;
        };
    }
}

// INCORRECT - Traditional function loses context
function handleClick() {
    this.state.count++; // 'this' is undefined
}
```

#### 2.1.2 Destructuring

```javascript
// CORRECT - Object destructuring
const { name, lc_value, state } = this.props.record;

// CORRECT - Nested destructuring
const { data: { partner_id, bank_id } } = response;

// CORRECT - Array destructuring
const [firstLC, secondLC] = this.state.lcList;

// CORRECT - Parameter destructuring
function renderLCCard({ name, state, value }) {
    return `<div>${name} - ${state} - ${value}</div>`;
}
```

#### 2.1.3 Template Literals

```javascript
// INCORRECT - String concatenation
const message = 'LC ' + lcNumber + ' has been submitted to ' + bankName;

// CORRECT - Template literal
const message = `LC ${lcNumber} has been submitted to ${bankName}`;

// CORRECT - Multi-line strings
const html = `
    <div class="lc-card">
        <h3>${lc.name}</h3>
        <span class="badge ${lc.state}">${lc.state}</span>
    </div>
`;
```

#### 2.1.4 Async/Await

```javascript
// CORRECT - Async/await for asynchronous operations
async loadDashboardData() {
    this.state.loading = true;
    
    try {
        const [lcData, statsData] = await Promise.all([
            this.orm.searchRead('lc.management', [], ['name', 'state', 'lc_value']),
            this.orm.call('lc.management', 'get_dashboard_stats', []),
        ]);
        
        this.state.lcList = lcData;
        this.state.stats = statsData;
    } catch (error) {
        this.notification.add('Failed to load data', { type: 'danger' });
        console.error(error);
    } finally {
        this.state.loading = false;
    }
}

// INCORRECT - Callback chains
loadData() {
    this.orm.searchRead('lc.management', [], []).then(data => {
        return this.processData(data);
    }).then(processed => {
        this.state.data = processed;
    }).catch(error => {
        console.error(error);
    });
}
```

### 2.2 Variable Declarations

**ALWAYS** use `const` by default, `let` when reassignment needed. **NEVER** use `var`.

```javascript
// CORRECT
const LC_STATES = ['draft', 'submitted', 'opened'];
const dashboard = new LCDashboard();

let currentCount = 0;
currentCount = 5; // Reassignment allowed with let

// INCORRECT
var count = 0; // Never use var
const max = 100;
max = 200; // Error: cannot reassign const
```

### 2.3 Object and Array Operations

```javascript
// CORRECT - Spread operator for immutability
const newLC = { ...existingLC, state: 'submitted' };
const updatedList = [...lcList, newLC];

// CORRECT - Array methods
const openLCs = lcList.filter(lc => lc.state === 'opened');
const totalValue = lcList.reduce((sum, lc) => sum + lc.lc_value, 0);
const foundLC = lcList.find(lc => lc.id === targetId);
const hasOverdue = lcList.some(lc => lc.is_overdue);
const allValid = lcList.every(lc => lc.lc_value > 0);

// CORRECT - Object operations
const keys = Object.keys(lcData);
const values = Object.values(lcData);
const entries = Object.entries(lcData);

const mergedConfig = { ...defaultConfig, ...userConfig };
```

### 2.4 Class Definitions

```javascript
// CORRECT - ES6 class with proper structure
/** @odoo-module **/

import { Component, useState, onWillStart, onWillUpdateProps } from "@odoo/owl";
import { registry } from "@web/core/registry";

export class LCWidget extends Component {
    // ====================
    // Static Properties
    // ====================
    static template = "sd_lc_management.LCWidget";
    static components = { LCCard, LCFilter };
    static props = {
        record: Object,
        readonly: { type: Boolean, optional: true },
    };
    
    // ====================
    // Setup
    // ====================
    setup() {
        this.state = useState({
            expanded: false,
            loading: false,
            error: null,
        });
        
        this.orm = useService("orm");
        this.notification = useService("notification");
        this.dialog = useService("dialog");
        
        onWillStart(async () => {
            await this.loadInitialData();
        });
        
        onWillUpdateProps((nextProps) => {
            this.handlePropsChange(nextProps);
        });
    }
    
    // ====================
    // Getters
    // ====================
    get isExpanded() {
        return this.state.expanded && !this.state.loading;
    }
    
    get displayValue() {
        return this.formatCurrency(this.props.record.lc_value);
    }
    
    // ====================
    // Methods
    // ====================
    async loadInitialData() {
        // Implementation
    }
    
    handlePropsChange(nextProps) {
        // Implementation
    }
    
    formatCurrency(value) {
        return new Intl.NumberFormat('en-BD', {
            style: 'currency',
            currency: 'BDT',
        }).format(value);
    }
}

registry.category("widgets").add("lc_widget", LCWidget);
```

---

## 3. OWL FRAMEWORK STANDARDS

### 3.1 Component Structure

**FOLLOW** this standard component structure:

```javascript
/** @odoo-module **/

// ====================
// IMPORTS
// ====================
import { Component, useState, useRef, onMounted, onWillStart, onWillUnmount } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

// Import sub-components
import { SubComponentA } from "./sub_component_a";
import { SubComponentB } from "./sub_component_b";

// ====================
// COMPONENT DEFINITION
// ====================
export class MyComponent extends Component {
    // Static configuration
    static template = "module.MyComponent";
    static components = { SubComponentA, SubComponentB };
    static props = {
        requiredProp: String,
        optionalProp: { type: Number, optional: true },
        callback: { type: Function, optional: true },
    };
    static defaultProps = {
        optionalProp: 0,
    };
    
    // ====================
    // SETUP
    // ====================
    setup() {
        // Initialize state
        this.state = useState({
            data: null,
            loading: false,
            error: null,
        });
        
        // Initialize refs
        this.inputRef = useRef("input");
        
        // Initialize services
        this.orm = useService("orm");
        this.notification = useService("notification");
        this.action = useService("action");
        
        // Lifecycle hooks
        onWillStart(async () => {
            await this.loadData();
        });
        
        onMounted(() => {
            this.inputRef.el?.focus();
        });
        
        onWillUnmount(() => {
            this.cleanup();
        });
    }
    
    // ====================
    // COMPUTED PROPERTIES
    // ====================
    get isReady() {
        return !this.state.loading && !this.state.error;
    }
    
    get displayData() {
        return this.state.data || [];
    }
    
    // ====================
    // EVENT HANDLERS
    // ====================
    onClickSubmit() {
        this.submitData();
    }
    
    onInputChange(ev) {
        this.state.value = ev.target.value;
    }
    
    async onKeydownEnter(ev) {
        if (ev.key === 'Enter') {
            await this.submitData();
        }
    }
    
    // ====================
    // BUSINESS LOGIC
    // ====================
    async loadData() {
        this.state.loading = true;
        try {
            const result = await this.orm.searchRead(
                'model.name',
                [],
                ['field1', 'field2'],
                { limit: 100 }
            );
            this.state.data = result;
        } catch (error) {
            this.state.error = error;
            this.notification.add('Failed to load data', { type: 'danger' });
        } finally {
            this.state.loading = false;
        }
    }
    
    async submitData() {
        // Implementation
    }
    
    cleanup() {
        // Cleanup resources
    }
}

// ====================
// REGISTRATION
// ====================
registry.category("actions").add("module.my_component", MyComponent);
```

### 3.2 Component Naming Conventions

| Type | Convention | Example |
|------|------------|---------|
| Component Class | PascalCase | `LCDashboard`, `CostCalculator` |
| Template ID | module.ComponentName | `sd_lc_management.LCDashboard` |
| File Name | snake_case | `lc_dashboard.js`, `cost_calculator.xml` |
| Event Handlers | on + Event + Action | `onClickSubmit`, `onInputChange` |
| Private Methods | Leading underscore | `_validateInput`, `_formatData` |
| Getters | Nouns/Adjectives | `isValid`, `displayValue` |

### 3.3 Props Definition

**ALWAYS** define props with proper types:

```javascript
static props = {
    // Required props
    recordId: Number,
    record: Object,
    
    // Optional with default
    readonly: { type: Boolean, optional: true },
    limit: { type: Number, optional: true },
    
    // Complex types
    config: {
        type: Object,
        shape: {
            showHeader: Boolean,
            pageSize: Number,
        },
        optional: true,
    },
    
    // Functions
    onUpdate: { type: Function, optional: true },
    onDelete: { type: Function, optional: true },
    
    // Arrays
    items: {
        type: Array,
        element: Object,
        optional: true,
    },
};

static defaultProps = {
    readonly: false,
    limit: 80,
    config: {
        showHeader: true,
        pageSize: 20,
    },
    items: [],
};
```

### 3.4 Lifecycle Hooks

**USE** appropriate lifecycle hooks:

```javascript
setup() {
    // Setup - Called before initial rendering
    
    onWillStart(async () => {
        // Before first render - async data loading
        await this.loadData();
    });
    
    onMounted(() => {
        // After DOM insertion - DOM manipulation
        this.chart = new Chart(this.canvasRef.el);
    });
    
    onWillUpdateProps((nextProps) => {
        // Before props update - prepare for new props
        this.prepareUpdate(nextProps);
    });
    
    onPatched(() => {
        // After DOM update - sync with external libraries
        this.chart.update();
    });
    
    onWillUnmount(() => {
        // Before destruction - cleanup
        this.chart.destroy();
        this.eventListeners.forEach(remove => remove());
    });
    
    onError((error) => {
        // Error boundary - handle child component errors
        this.handleError(error);
    });
}
```

### 3.5 Service Usage

**USE** services through the `useService` hook:

```javascript
setup() {
    // Core services
    this.orm = useService("orm");
    this.rpc = useService("rpc");
    this.notification = useService("notification");
    this.dialog = useService("dialog");
    this.action = useService("action");
    this.router = useService("router");
    this.user = useService("user");
    
    // Custom services
    this.lcService = useService("lc");
}

// ORM Service usage
async fetchData() {
    // searchRead
    const records = await this.orm.searchRead(
        'lc.management',
        [['state', '=', 'opened']],
        ['name', 'lc_value', 'state'],
        { limit: 100, order: 'create_date desc' }
    );
    
    // read
    const record = await this.orm.read('lc.management', [recordId], ['name']);
    
    // create
    const newId = await this.orm.create('lc.management', [values]);
    
    // write
    await this.orm.write('lc.management', [recordId], values);
    
    // unlink
    await this.orm.unlink('lc.management', [recordId]);
    
    // call method
    const result = await this.orm.call(
        'lc.management',
        'action_submit_to_bank',
        [recordId],
        { context: { key: value } }
    );
}
```

---

## 4. QWEB TEMPLATE STANDARDS

### 4.1 Template Structure

```xml
<?xml version="1.0" encoding="UTF-8"?>
<templates xml:space="preserve">
    
    <!-- Main Component Template -->
    <t t-name="sd_lc_management.LCDashboard">
        <div class="o_lc_dashboard">
            <!-- Header Section -->
            <div class="o_lc_dashboard_header">
                <h1>LC Dashboard</h1>
            </div>
            
            <!-- Loading State -->
            <t t-if="state.loading">
                <div class="o_spinner">
                    <i class="fa fa-spinner fa-spin"/>
                    <span>Loading...</span>
                </div>
            </t>
            
            <!-- Error State -->
            <t t-elif="state.error">
                <div class="o_error">
                    <i class="fa fa-exclamation-triangle"/>
                    <span t-esc="state.error.message"/>
                </div>
            </t>
            
            <!-- Content -->
            <t t-else="">
                <div class="o_lc_dashboard_content">
                    <!-- Statistics Cards -->
                    <div class="o_lc_stats">
                        <t t-foreach="state.stats" t-as="stat" t-key="stat.id">
                            <StatCard stat="stat"/>
                        </t>
                    </div>
                    
                    <!-- LC List -->
                    <div class="o_lc_list">
                        <t t-foreach="state.lcList" t-as="lc" t-key="lc.id">
                            <LCCard 
                                record="lc" 
                                onClick="() => this.onSelectLC(lc)"
                            />
                        </t>
                    </div>
                </div>
            </t>
        </div>
    </t>
    
    <!-- Sub-component Template -->
    <t t-name="sd_lc_management.LCCard">
        <div 
            class="o_lc_card" 
            t-att-class="{ 'o_selected': props.record.id === state.selectedId }"
            t-on-click="props.onClick"
        >
            <div class="o_lc_card_header">
                <span class="o_lc_number" t-esc="props.record.name"/>
                <span 
                    class="o_lc_state badge" 
                    t-att-class="`badge-${props.record.state}`"
                    t-esc="props.record.state"
                />
            </div>
            <div class="o_lc_card_body">
                <div class="o_lc_value">
                    <span t-esc="formatCurrency(props.record.lc_value)"/>
                </div>
            </div>
        </div>
    </t>
    
</templates>
```

### 4.2 QWeb Directives

```xml
<!-- Variable Output -->
<span t-esc="variableName"/>          <!-- Escaped output (safe) -->
<span t-raw="htmlContent"/>           <!-- Raw HTML (use sparingly) -->
<span t-out="variableName"/>          <!-- Same as t-esc -->

<!-- Conditionals -->
<t t-if="condition">
    <span>Shown when true</span>
</t>

<t t-elif="otherCondition">
    <span>Shown when other is true</span>
</t>

<t t-else="">
    <span>Default content</span>
</t>

<!-- Loops -->
<t t-foreach="items" t-as="item" t-key="item.id">
    <div t-esc="item.name"/>
</t>

<!-- t-key is mandatory for lists -->
<t t-foreach="state.records" t-as="record" t-key="record.id">
    <RecordCard record="record"/>
</t>

<!-- Dynamic Attributes -->
<div t-att-id="record.id"/>
<div t-att-class="{ 'active': isActive, 'disabled': isDisabled }"/>
<div t-att-style="{ color: textColor, fontSize: fontSize }"/>
<div t-attf-class="lc-card {{ record.state }}"/>

<!-- Event Handling -->
<button t-on-click="onClick">Click me</button>
<button t-on-click="() => this.handleClick(param)">With param</button>
<input t-on-input="onInput" t-on-keydown="onKeydown"/>
<form t-on-submit.prevent="onSubmit">

<!-- Refs -->
<input t-ref="inputRef"/>
<div t-ref="root"/>

<!-- Dynamic Components -->
<t t-component="dynamicComponentName" props="componentProps"/>

<!-- Debugging -->
<t t-debug=""/>  <!-- Debugger breakpoint -->
<t t-log="variable"/>  <!-- Console log -->
```

### 4.3 Template Naming Conventions

```xml
<!-- Main component: module.ComponentName -->
<t t-name="sd_lc_management.LCDashboard">

<!-- Sub-component: module.ComponentName_SubComponent -->
<t t-name="sd_lc_management.LCDashboard_StatCard">

<!-- Dialog: module.Dialog_Name -->
<t t-name="sd_lc_management.Dialog_LCDetails">

<!-- Widget: module.widget_WidgetName -->
<t t-name="sd_lc_management.widget_lc_status">
```

---

## 5. COMPONENT ARCHITECTURE

### 5.1 Container/Presentational Pattern

```javascript
// Container Component - Handles data and business logic
export class LCDashboardContainer extends Component {
    static template = "sd_lc_management.LCDashboardContainer";
    static components = { LCDashboardView };
    
    setup() {
        this.state = useState({
            lcList: [],
            stats: {},
            loading: false,
            filters: {},
        });
        
        this.orm = useService("orm");
        
        onWillStart(async () => {
            await this.loadData();
        });
    }
    
    async loadData() {
        this.state.loading = true;
        const [lcList, stats] = await Promise.all([
            this.orm.searchRead('lc.management', this.getDomain(), []),
            this.orm.call('lc.management', 'get_dashboard_stats', []),
        ]);
        this.state.lcList = lcList;
        this.state.stats = stats;
        this.state.loading = false;
    }
    
    getDomain() {
        // Build domain from filters
        return [['state', 'in', this.state.filters.states || []]];
    }
    
    async onFilterChange(filters) {
        this.state.filters = filters;
        await this.loadData();
    }
    
    onSelectLC(lc) {
        this.action.doAction({
            type: 'ir.actions.act_window',
            res_model: 'lc.management',
            res_id: lc.id,
            views: [[false, 'form']],
        });
    }
}

// Presentational Component - Renders UI
export class LCDashboardView extends Component {
    static template = "sd_lc_management.LCDashboardView";
    static components = { LCFilter, LCList, LCStats };
    static props = {
        lcList: Array,
        stats: Object,
        loading: Boolean,
        onFilterChange: Function,
        onSelectLC: Function,
    };
}
```

### 5.2 Reusable Component Library

```javascript
// components/sd_button/sd_button.js
export class SdButton extends Component {
    static template = "sd_components.SdButton";
    static props = {
        label: String,
        variant: { type: String, optional: true, validate: v => ['primary', 'secondary', 'danger'].includes(v) },
        size: { type: String, optional: true, validate: v => ['sm', 'md', 'lg'].includes(v) },
        disabled: { type: Boolean, optional: true },
        loading: { type: Boolean, optional: true },
        onClick: { type: Function, optional: true },
        icon: { type: String, optional: true },
    };
    static defaultProps = {
        variant: 'primary',
        size: 'md',
        disabled: false,
        loading: false,
    };
    
    get classes() {
        return `btn btn-${this.props.variant} btn-${this.props.size} ${
            this.props.loading ? 'o_loading' : ''
        }`;
    }
}

// components/sd_card/sd_card.js
export class SdCard extends Component {
    static template = "sd_components.SdCard";
    static props = {
        title: { type: String, optional: true },
        body: { type: String, optional: true },
        footer: { type: String, optional: true },
        slots: { type: Object, optional: true },
    };
}
```

---

## 6. STATE MANAGEMENT

### 6.1 useState Hook

```javascript
setup() {
    // Local component state
    this.state = useState({
        // Data state
        records: [],
        selectedId: null,
        
        // UI state
        loading: false,
        error: null,
        expanded: false,
        
        // Form state
        formData: {
            name: '',
            value: 0,
        },
        formErrors: {},
    });
}

// State updates are reactive
updateRecord(id, data) {
    const record = this.state.records.find(r => r.id === id);
    if (record) {
        Object.assign(record, data);
    }
}
```

### 6.2 State Immutability

```javascript
// CORRECT - Immutable updates
addRecord(record) {
    this.state.records = [...this.state.records, record];
}

updateRecord(id, updates) {
    this.state.records = this.state.records.map(r =>
        r.id === id ? { ...r, ...updates } : r
    );
}

removeRecord(id) {
    this.state.records = this.state.records.filter(r => r.id !== id);
}

// INCORRECT - Mutating state directly
addRecord(record) {
    this.state.records.push(record); // Don't do this
}
```

---

## 7. CODE QUALITY STANDARDS

### 7.1 ESLint Configuration

```json
{
  "env": {
    "browser": true,
    "es2022": true,
    "node": true
  },
  "extends": ["eslint:recommended"],
  "globals": {
    "odoo": "readonly",
    "owl": "readonly",
    "QWeb": "readonly"
  },
  "parserOptions": {
    "ecmaVersion": 2022,
    "sourceType": "module"
  },
  "rules": {
    "no-unused-vars": ["error", { "argsIgnorePattern": "^_" }],
    "no-console": ["warn", { "allow": ["error", "warn"] }],
    "prefer-const": "error",
    "no-var": "error",
    "object-shorthand": "error",
    "prefer-template": "error"
  }
}
```

### 7.2 Function Size Limits

**LIMIT:** Maximum 20 lines per function (preferred), absolute maximum 50 lines.

```javascript
// CORRECT - Small, focused functions
async loadDashboard() {
    this.state.loading = true;
    try {
        const data = await this.fetchData();
        this.updateState(data);
    } catch (error) {
        this.handleError(error);
    } finally {
        this.state.loading = false;
    }
}

async fetchData() {
    return this.orm.searchRead('lc.management', [], []);
}

updateState(data) {
    this.state.records = data;
}

handleError(error) {
    this.state.error = error;
    this.notification.add(error.message, { type: 'danger' });
}
```

---

## 8. FRONTEND PERFORMANCE

### 8.1 Rendering Optimization

```javascript
// Use t-key for lists to enable efficient diffing
<t t-foreach="state.items" t-as="item" t-key="item.id">
    <ItemComponent item="item"/>
</t>

// Use shouldUpdate to prevent unnecessary renders
static shouldUpdate(nextProps) {
    return nextProps.record.id !== this.props.record.id ||
           nextProps.record.state !== this.props.record.state;
}

// Lazy load heavy components
async loadHeavyComponent() {
    const { HeavyComponent } = await import("./heavy_component");
    this.state.HeavyComponent = HeavyComponent;
}
```

### 8.2 Memory Management

```javascript
setup() {
    this.eventListeners = [];
    this.intervals = [];
    
    onMounted(() => {
        const handler = () => this.refresh();
        window.addEventListener('focus', handler);
        this.eventListeners.push(() => window.removeEventListener('focus', handler));
    });
    
    onWillUnmount(() => {
        // Cleanup all listeners
        this.eventListeners.forEach(cleanup => cleanup());
        this.intervals.forEach(clearInterval);
    });
}
```

---

## 9. TESTING STANDARDS

### 9.1 Component Tests

```javascript
/** @odoo-module **/

import { getFixture, mount, click } from "@web/../tests/helpers/utils";
import { makeTestEnv } from "@web/../tests/helpers/mock_env";
import { LCDashboard } from "@sd_lc_management/components/lc_dashboard/lc_dashboard";

QUnit.module("LC Management - Components", () => {
    QUnit.module("LCDashboard", (hooks) => {
        let target;
        let env;
        
        hooks.beforeEach(async () => {
            target = getFixture();
            env = await makeTestEnv();
        });
        
        QUnit.test("renders loading state", async (assert) => {
            await mount(LCDashboard, target, { env, props: {} });
            
            assert.containsOnce(target, ".o_spinner");
            assert.containsNone(target, ".o_lc_list");
        });
        
        QUnit.test("renders LC list when data loaded", async (assert) => {
            env.services.orm = {
                searchRead: () => Promise.resolve([
                    { id: 1, name: "LC001", state: "opened" },
                ]),
            };
            
            await mount(LCDashboard, target, { env, props: {} });
            await new Promise(resolve => setTimeout(resolve, 0));
            
            assert.containsOnce(target, ".o_lc_list");
            assert.containsOnce(target, ".o_lc_card:contains(LC001)");
        });
        
        QUnit.test("clicking LC triggers onSelect", async (assert) => {
            assert.expect(1);
            
            env.services.orm = {
                searchRead: () => Promise.resolve([
                    { id: 1, name: "LC001", state: "opened" },
                ]),
            };
            
            const onSelect = (lc) => {
                assert.strictEqual(lc.id, 1);
            };
            
            await mount(LCDashboard, target, { 
                env, 
                props: { onSelect },
            });
            await new Promise(resolve => setTimeout(resolve, 0));
            
            await click(target, ".o_lc_card");
        });
    });
});
```

---

## 10. SECURITY STANDARDS

### 10.1 XSS Prevention

```javascript
// ALWAYS escape user input in templates
<span t-esc="userInput"/>  <!-- Safe: HTML escaped -->

// NEVER use t-raw with user input
<span t-raw="userInput"/>  <!-- DANGEROUS: XSS vulnerability -->

// If HTML is necessary, sanitize first
this.sanitizedHtml = DOMPurify.sanitize(userHtml);
```

### 10.2 Input Validation

```javascript
validateFormData(data) {
    const errors = {};
    
    if (!data.name || data.name.length < 3) {
        errors.name = 'Name must be at least 3 characters';
    }
    
    if (isNaN(data.value) || data.value <= 0) {
        errors.value = 'Value must be a positive number';
    }
    
    return {
        isValid: Object.keys(errors).length === 0,
        errors,
    };
}
```

---

## 11. APPENDICES

### Appendix A: File Structure

```
static/
├── src/
│   ├── components/
│   │   ├── lc_dashboard/
│   │   │   ├── lc_dashboard.js
│   │   │   ├── lc_dashboard.xml
│   │   │   ├── lc_dashboard.scss
│   │   │   └── tests/
│   │   │       └── lc_dashboard.test.js
│   │   ├── lc_card/
│   │   │   ├── lc_card.js
│   │   │   └── lc_card.xml
│   │   └── lc_filter/
│   │       ├── lc_filter.js
│   │       └── lc_filter.xml
│   ├── services/
│   │   └── lc_service.js
│   └── utils/
│       ├── formatters.js
│       └── validators.js
└── tests/
    └── setup.js
```

### Appendix B: Common Patterns

#### Debounce Pattern

```javascript
import { useDebounced } from "@web/core/utils/timing";

setup() {
    this.debouncedSearch = useDebounced(this.search, 300);
}

onInput(ev) {
    this.debouncedSearch(ev.target.value);
}
```

#### Notification Pattern

```javascript
async submitForm() {
    try {
        await this.orm.create('lc.management', [this.state.formData]);
        this.notification.add('LC created successfully', { type: 'success' });
        this.state.formData = {};
    } catch (error) {
        this.notification.add(error.message, { type: 'danger' });
    }
}
```

---

**End of Document - DEV-002 JavaScript/OWL Coding Standards**
