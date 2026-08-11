# Branch Optimization Showcase

Status: public sanitized showcase.

Last updated: 11 August 2026.

> Public sanitized showcase version based on real product experience.

This repository demonstrates a sanitized branch and queue optimization product. It is designed for operations teams that need wait-time prediction, queue optimization, travel-time estimation, branch load balancing, customer routing, and operational dashboards.

## Latest Related Evidence

Current platform work continues the same product-engineering pattern: translate operational signals into explainable decisions, expose evidence and confidence, and preserve auditable boundaries around automated actions. BuildAI's run outcomes and evaluation gates are the AI-platform counterpart to this operational decisioning example.

## What This Shows

- Wait time prediction
- Queue optimization
- Travel time estimation
- Branch load balancing
- Customer routing
- Operational dashboard concepts
- Mock branch and queue data
- API endpoint design
- Product case study

## Privacy Note

This repository intentionally avoids using private client names, real branch data, real financial data, production code, and proprietary implementation logic.

## Architecture

```mermaid
flowchart LR
  Customer["Customer app / kiosk"] --> API["Routing API"]
  API --> BranchData["Branch load data"]
  API --> QueueModel["Wait-time model"]
  API --> TravelModel["Travel-time estimator"]
  QueueModel --> Recommender["Branch recommender"]
  TravelModel --> Recommender
  Recommender --> Dashboard["Operations dashboard"]
  Recommender --> Customer
  API --> Audit["Decision log"]
```

## Repository Structure

```text
api/
  openapi.yaml
data/
  mock_branch_load.csv
docs/
  architecture.md
  algorithm.md
  dashboard-concept.md
  product-case-study.md
examples/
  optimizer.py
tests/
  test_optimizer.py
```

## Example Use Case

A customer wants to complete a service request. The product estimates nearby branch wait times and travel times, then recommends the best branch based on total expected completion time and service availability.
