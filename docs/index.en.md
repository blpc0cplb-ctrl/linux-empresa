---
template: home.html
hide:
  - navigation
  - toc
---

# Welcome to Migration

Migration is a fictional company specialising in IT services, systems and network administration, and information security.

To broaden its technological capabilities, the organisation has decided to gradually introduce Linux on certain workstations and servers.

Until now, most employees have carried out their daily tasks in Windows environments. Adopting Linux brings new training needs, especially in using tools, organising files and administering resources and services.

This guide has been written to support that adaptation process.

## A guide for different profiles

=== "Employees"

    For those who are starting to use Linux and need to become familiar with its tools, applications and everyday operations.

=== "Support staff"

    For those who provide technical assistance and need to manage accounts, files, permissions and applications.

=== "System administrators"

    For those who need to understand service administration, network configuration, security and enterprise integration.

## Our learning path

```mermaid
flowchart TD
    A["Getting to know Linux"] --> B["Installation and first steps"]
    B --> C["Files and directories"]
    C --> D["Users, groups and permissions"]
    D --> E["System administration"]
    E --> F["Networks and security"]
    F --> G["Integration into the business environment"]
```

## Goals of the guide

- Make it easier for employees coming from Windows to adapt.
- Develop autonomy in the use of Linux.
- Understand how the system is organised and administered.
- Manage users, groups and resources securely.
- Learn about the main services of an enterprise infrastructure.
- Apply good security and maintenance practices.

## Methodology and working environment

The documentation combines theoretical explanations, command examples, diagrams, tables and practical procedures.

| Element | Technology used |
| :--- | :--- |
| Reference operating system | Debian GNU/Linux 13 |
| Virtualisation | Oracle VirtualBox |
| Content editing | Visual Studio Code |
| Documentation | Markdown |
| Site generation | MkDocs |
| Visual design | Material for MkDocs |
| Version control | Git and GitHub |

!!! info "Scope of the documentation"

    The practical exercises carried out in the lab are accompanied by screenshots and explanations of the results obtained.

    Other procedures are presented as reference scenarios that should be adapted to the characteristics of each infrastructure.

## About the project

This guide has been developed as an academic project for the Network and Internet Services module in the second year of the Network Computer Systems Administration (ASIR) vocational programme.

**Authors:** Alberto Ruiz Galera and Blanca Pacheco Cabrera

**Academic year:** 2026/2027
