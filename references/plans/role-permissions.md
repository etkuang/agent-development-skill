## Purpose

This plan records whether the signed-in user's role changes the tools and services the agent can call or the parameters it may use.

## Filename

`role-permissions`

## Creation Condition

The user role list in `task-scope` contains at least two distinct user roles.

## Update Conditions

Recheck when roles, a callable, parameter restrictions or an access decision change.

**Reference plans** — `task-scope`, `function-contracts`, `tools-and-services`

## Content Requirements

Use roles from [task scope](task-scope.md) and entry and parameter names from [tools and services](tools-and-services.md). Keep the differences the developer actually specifies.

## Format

### Deliverable 1 — Role permissions

**Format** — Plain text by default.

**Content and requirements** — Record the role differences the developer describes, preserving their wording and any specific parameter names or values they give. If the developer specifies where a permission check runs, record that location alongside the rule it enforces. If the developer says all roles use the same permissions, record that answer in one sentence.

**Example** — Support agents can call `list_tickets` with `scope=assigned_to_me`. Team leads can also pass `scope=team` and use the `assign_ticket` tool. The ticket service checks the requested scope before looking up tickets.
