# Users, groups and permissions

In a business environment, not every employee needs to access the same information or perform the same operations on the system.

Linux provides mechanisms to identify users, organise them into groups and set permissions on resources. This makes it possible to protect information and make work easier for the different departments of an organisation.

In this block we will learn to manage these elements with local administration tools, using representative situations from the company **Migration**.

## Learning objectives

By the end of this block, employees should be able to:

- Understand how Linux identifies users and groups.
- Look up and manage local user accounts.
- Organise users into work groups.
- Interpret the ownership and permissions of files and directories.
- Understand the difference between ordinary users and administrators.
- Apply the principle of least privilege.

## Structure of the block

| Section | Content |
| :--- | :--- |
| Users | Identifying, creating, modifying and deleting accounts. |
| Groups | Organising users and group membership. |
| Ownership | User and group that own resources. |
| Permissions | Controlling read, write, execute and access. |
| Administrative privileges | The root user, sudo and secure administration. |

## Practice environment

We will continue using Debian GNU/Linux on the virtual machine prepared in the previous chapters.

The user `migration` will act as the lab administrator, while the accounts created during the exercises will represent different company employees.

!!! warning "Administrative operations"

    Some commands in this chapter require elevated privileges and may change the system configuration.

    The procedures will be carried out in a controlled lab environment, using test accounts and documents.
