# Smart Delivery Management System

A console-based shipment management application developed in Python
using Object-Oriented Programming (OOP). This version extends the
original project from Assignment 01 to support multiple shipment types,
inheritance, shipment removal, and delivery-center management.

## Project Overview

The system allows a delivery center to register and manage three kinds
of shipments:

-   **Standard Shipment**
-   **Express Shipment**
-   **International Shipment**

The program collects shipment information from the user, stores
shipments in a delivery center, displays all shipments, searches by
tracking code, removes a shipment, and displays the remaining shipments.

## Assignment 02 Requirements Implemented

The project builds on the original `Shipment` class and extends it with
the following functionality:

1.  Reuse the shipment and delivery-address concepts from Assignment 01.
2.  Create three shipment types using inheritance.
3.  Store up to 20 shipments in a delivery center.
4.  Keep indexer-like access to shipments.
5.  Add and remove shipments.
6.  Print all shipments.
7.  In the main program, create one shipment of each type, display them,
    search for a shipment, remove a shipment, and display the remaining
    shipments.

## Shipment Types

### 1. StandardShipment

Inherits from `Shipment` and uses the standard shipment cost
calculation:

`Estimated Cost = Delivery Fee + (Weight × 5)`

It does not add any extra properties.

### 2. ExpressShipment

Inherits from `Shipment` and adds:

-   `extra_fee`: an additional fee that must be greater than or equal to
    zero.

Its estimated cost is:

`Estimated Cost = Delivery Fee + (Weight × 5) + Extra Fee`

The class overrides `estimated_cost` and `print_shipment()` to include
express-shipment information.

### 3. InternationalShipment

Inherits from `Shipment` and adds:

-   `destination_country`: the destination country; it cannot be empty
    or whitespace.
-   `customs_fee`: a customs fee that must be greater than or equal to
    zero.

Its estimated cost is:

`Estimated Cost = Delivery Fee + (Weight × 5) + Customs Fee`

The class overrides `estimated_cost` and `print_shipment()` to include
international-shipment information.

## Main Classes

### `DeliveryAddress`

Represents a shipment destination and stores:

-   `city`
-   `street`
-   `building_number`

The `get_full_address()` method returns the address as one formatted
string.

### `Shipment`

The base class shared by all shipment types. It stores:

-   `tracking_code` --- read-only property.
-   `description` --- must not be empty or whitespace.
-   `weight` --- must be greater than zero.
-   `delivery_fee` --- must be greater than zero.
-   `destination` --- a `DeliveryAddress` object with non-empty city and
    street.

It also provides:

-   `estimated_cost` --- the standard calculated shipment cost.
-   `update_delivery_fee(new_fee)` --- updates the delivery fee through
    its validated property.
-   `print_shipment()` --- displays the shipment details.

### `DeliveryCenter`

Manages shipments for a named delivery center. It contains a private
list with a maximum capacity of 20 shipments.

Its main features are:

-   `center_name` --- the delivery center name.
-   `add_shipment(shipment)` --- adds a valid `Shipment` object to the
    first available position. Returns `True` when added and `False` when
    it cannot be added.
-   `__getitem__(index)` --- retrieves a shipment at a valid index;
    returns `None` for an invalid index.
-   `__setitem__(index, shipment)` --- replaces a shipment at a valid
    index.
-   `remove_shipment(tracking_code)` --- removes the shipment matching
    the tracking code and returns `True`; returns `False` if no matching
    shipment is found.
-   `print_all_shipments()` --- displays all stored shipments.

## OOP Concepts Demonstrated

-   **Classes and Objects:** The project models addresses, shipments,
    and delivery centers using classes.
-   **Encapsulation:** Shipment and delivery-center data are stored
    using private attributes and accessed through properties or methods.
-   **Inheritance:** `StandardShipment`, `ExpressShipment`, and
    `InternationalShipment` inherit from the `Shipment` base class.
-   **Polymorphism / Method Overriding:** Express and international
    shipments override `estimated_cost` and `print_shipment()` to
    provide type-specific behavior.
-   **Properties and Validation:** Properties validate descriptions,
    weights, delivery fees, destination information, extra fees, customs
    fees, and destination countries.
-   **Special Methods:** `__getitem__()` and `__setitem__()` provide
    index-based access to the shipment collection.

## Program Workflow

1.  Ask the user for the delivery center name.
2.  Create a `DeliveryCenter`.
3.  Read the details for one standard shipment and add it.
4.  Read the details for one express shipment, including its extra fee,
    and add it.
5.  Read the details for one international shipment, including its
    destination country and customs fee, and add it.
6.  Display all shipments in the delivery center.
7.  Ask for a tracking code and search for the matching shipment.
8.  Ask for a tracking code and attempt to remove that shipment.
9.  Display the shipments that remain.

## Technologies Used

-   **Language:** Python 3
-   **Programming approach:** Object-Oriented Programming
-   **External packages:** None required by the current code

## How to Run

### Requirements

-   Python 3 installed.
-   Visual Studio Code or another editor/terminal.

### Steps

1.  Download or clone this repository.
2.  Open the project folder in Visual Studio Code.
3.  Open a terminal in the project folder.
4.  Run the Assignment 02 Python file:

``` bash
python "assignment oop(1).py"
```

On Windows, you can also use:

``` bash
py "assignment oop(1).py"
```

If you rename the Python file, use the new filename in the command.

## Input Validation

The program includes helper functions that repeatedly request input
until the user enters:

-   A non-empty value for required text fields.
-   A number greater than zero for weight and delivery fee.
-   A number greater than or equal to zero for extra fee and customs
    fee.

The shipment properties also validate their corresponding values when
objects are created or updated.

## Project Structure

``` text
Smart-Delivery-Management-System/
│
├── assignment oop(1).py   # Assignment 02 implementation
└── README.md              # Project documentation
```

The repository may also contain the original Assignment 01
implementation if it is submitted alongside Assignment 02.

## Conclusion

The Smart Delivery Management System demonstrates how OOP concepts can
be applied to a practical shipment-management scenario. By extending a
base shipment class through inheritance, the application supports
different shipment types while keeping shared data and behavior in one
place. The delivery center provides a simple way to add, access, search,
remove, and display shipments.

------------------------------------------------------------------------

**Project:** Smart Delivery Management System\
**Course Topic:** Object-Oriented Programming (OOP)\
**Programming Language:** Python 3
