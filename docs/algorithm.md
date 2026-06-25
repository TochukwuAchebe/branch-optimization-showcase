# Algorithm Explanation

Status: illustrative algorithm

## Ranking Formula

```text
score = estimated_wait_minutes + estimated_travel_minutes + service_penalty + load_penalty
```

Lowest score wins.

## Inputs

- Current queue length
- Average handling time
- Available staff count
- Distance/travel estimate
- Required service availability
- Branch load threshold

## Constraints

- Branch must be open.
- Branch must offer required service.
- Branch must be within allowed distance.

## Tradeoffs

- Optimizing for shortest individual wait may overload a branch.
- Load balancing may route a customer farther away.
- Real systems need accessibility, customer preference, service urgency, and fairness considerations.
