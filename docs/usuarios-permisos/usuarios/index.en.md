# Managing local users

A user account identifies a person or service within the operating system and sets the conditions under which they can access its resources.

In Linux, each user has a numeric identifier, an access configuration and membership of one or more groups.

## Types of users

| Type | Characteristics |
| :--- | :--- |
| Administrator (`root`) | Has elevated privileges to administer the system. |
| System users | Accounts mainly intended for running services and processes. |
| Ordinary users | Accounts used for everyday work tasks. |

## Account lifecycle

In a company, user administration covers different operations, from when an employee joins to when they leave for good.

```mermaid
flowchart TD
    A[Account creation] --> B[Use]
    B --> C[Modification and maintenance]
    C --> D{Is it still needed?}
    D -->|Yes| B
    D -->|No| E[Review and data retention]
    E --> F[Account deletion]
```

## Contents of this section

- [Identifying and looking up users](identificacion.md)
- [Creating local accounts](creacion.md)
- [Switching identity and user environment](cambio-identidad.md)
- [Modifying and managing accounts](gestion-cuentas.md)
- [Deleting accounts and retaining data](eliminacion.md)

!!! info "Local and centralised administration"

    In this section we will work with local Debian accounts. Later we will study how to centralise identity management with OpenLDAP in a business environment.
