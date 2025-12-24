# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a BDD (Behavior-Driven Development) research project from SDD.TW (臺灣規格驅動開發研究組織), focused on AI-assisted specification-driven development. The project demonstrates backend development automation from BDD feature files to working code.

**Core Philosophy**: Strict BDD methodology with incremental development - one scenario at a time, following Red-Green-Refactor cycle rigorously.

## Development Commands

### Running Tests
```bash
# Run all BDD scenarios
behave

# Run specific feature
behave features/order.feature

# Run scenarios with specific tag
behave --tags=@pricing_discount

# Skip scenarios with tag
behave --tags=~@skip

# Run with verbose output
behave --no-capture
```

### Virtual Environment
```bash
# Create virtual environment
python3 -m venv .venv

# Activate (macOS/Linux)
source .venv/bin/activate

# Activate (Windows)
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Running Unit Tests
```bash
# Run pytest tests (if any)
pytest

# Run specific test file
pytest tests/test_order.py

# Run with coverage
pytest --cov=src
```

## Architecture & Structure

### Directory Layout
```
src/                    # Source code root - all business logic
features/               # BDD feature files (Gherkin syntax)
features/steps/         # Step definitions linking features to code
```

### Core Domain Model

**OrderService** (service layer):
- Entry point for all order operations
- Implements promotion/discount logic
- `create_order(items)` → creates Order from item data
- `calculate_order(order)` → applies pricing rules and calculates totals

**Order** (aggregate root):
- Contains `items: List[OrderItem]`
- Tracks `original_amount`, `discount`, `total_amount`
- Aggregates all order items and pricing information

**OrderItem** (value object):
- Links `Product` with `quantity`
- Represents line items in an order

**Product** (entity):
- Contains `name`, `unit_price`, `category`
- Basic product information

### Current Pricing Logic
Located in `OrderService.calculate_order()`:
- **Every 10 identical products**: 20% discount (pay 80% for sets of 10)
- Discount applies per product across multiple sets (e.g., 27 items = 2 sets discounted + 7 regular price)
- Calculation: `discounted_sets * 10 * unit_price * 0.8 + remaining * unit_price`

## BDD Development Process (CRITICAL)

**MUST follow this exact sequence for each scenario - NO shortcuts:**

### 1. Walking Skeleton First
- Ensure behave runs successfully
- At least one scenario executes (even if failing)
- Verify test framework is working properly

### 2. Per-Scenario Development Loop
**For EACH scenario, execute in strict order:**

#### A. Red Phase (Make it Fail)
1. Mark ALL other scenarios with `@skip` tag
2. Write step definitions (given/when/then) for THIS scenario only
3. Create class/method stubs (no implementation)
4. Run `behave` and confirm:
   - Test FAILS (not framework error)
   - Failure is due to value mismatch (expected vs actual)
   - **Stop here until confirmed** - do NOT proceed to implementation

#### B. Green Phase (Make it Pass)
1. Implement ONLY the code needed to pass THIS scenario
2. Run `behave` and confirm ALL tests pass
3. **Verify from test report**: state exact number of passed tests
4. If any test fails, fix and re-run until all pass

#### C. Refactor Phase (Make it Clean)
1. Review code for clean code principles
2. If refactoring needed, refactor THEN re-run tests
3. Confirm all tests still pass after refactoring
4. Only proceed to next scenario when tests pass

### 3. Minimal Incremental Principle
- ONE scenario at a time, NEVER batch implementation
- ALWAYS confirm test failure before implementing
- ALWAYS confirm test success before refactoring
- ALWAYS confirm tests pass after refactoring

## Design References

- **ERD.png**: Entity Relationship Diagram showing data model
- **OOD.png**: Object-Oriented Design class diagram
- **BDD.prompt**: Contains full BDD development guidelines

**Note**: ERD and OOD diagrams are baselines - you may add classes, attributes, or behaviors as needed, but understand the existing design first.

## Critical Rules

1. **Strict BDD Compliance**: Never skip steps, never batch scenarios, always verify test results
2. **Test-First Always**: Write tests before implementation, confirm failure before coding
3. **Promotion Logic Location**: ALL discount/promotion logic belongs in `OrderService`
4. **One Scenario at a Time**: Use `@skip` tag to isolate scenarios during development
5. **Verification Required**: Always state test pass/fail counts from behave output
6. **Clean Code**: Refactor only after tests pass, re-test after refactoring

## Language & Framework

- **Python 3.11+** required
- **Behave**: BDD test framework (primary)
- **pytest**: Native test framework (secondary)
- All source code is pure module code (no web framework, no database)
