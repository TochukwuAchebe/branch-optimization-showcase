# Architecture

Status: reference architecture

## System Context

```mermaid
flowchart TB
  Channels["Mobile app / web / kiosk"] --> RoutingAPI["Routing API"]
  RoutingAPI --> BranchService["Branch service"]
  RoutingAPI --> QueueService["Queue service"]
  RoutingAPI --> TravelService["Travel-time service"]
  RoutingAPI --> Recommendation["Recommendation engine"]
  Recommendation --> DecisionLog["Decision log"]
  Recommendation --> OpsDashboard["Operations dashboard"]
```

## Components

- Branch service: branch location, hours, services.
- Queue service: current tickets, service capacity, historical wait.
- Travel service: estimated travel time from customer location.
- Recommendation engine: ranks branches.
- Dashboard: operational load, alerts, and staffing recommendations.
- Decision log: audit of recommendations.
