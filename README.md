# Smart Delivery Management System

## 1. Project Overview

The **Smart Delivery Management System** is a console-based Python
application designed to manage shipment information for a delivery
company. It allows the user to enter shipment details, store delivery
addresses, calculate estimated shipment costs, display shipment
information, and search for a shipment using its tracking code.

The project is implemented using **Object-Oriented Programming (OOP)**
concepts in Python.

## 2. Project Objectives

The main objectives of this project are to:

-   Represent delivery addresses and shipments using classes and
    objects.
-   Apply encapsulation through private-style attributes and properties.
-   Validate shipment descriptions and weights.
-   Calculate the estimated cost of each shipment.
-   Store and manage up to 10 shipments in a delivery center.
-   Retrieve and replace shipments using Python's indexing methods.
-   Search for a shipment by its tracking code.
-   Demonstrate copying an address object.

## 3. Main Features

-   **Shipment registration:** The program reads information for three
    shipments from the user.
-   **Address management:** Each shipment has a destination containing a
    city, street, and building number.
-   **Input validation:** Description must be a non-empty string, and
    weight must be a positive number when updated through its property.
-   **Estimated cost calculation:** The program calculates the estimated
    cost using the delivery fee and shipment weight.
-   **Shipment storage:** The delivery center can store up to 10
    shipments.
-   **Shipment display:** The program displays the details of stored
    shipments.
-   **Shipment search:** The user can search for a shipment by entering
    its tracking code.
-   **Address copy demonstration:** The program copies an address object
    and changes the copied object's city to demonstrate that the
    original address remains unchanged.

## 4. OOP Concepts Used

### 4.1 Classes and Objects

The project defines three main classes:

-   `DeliveryAddress`: Represents a delivery destination.
-   `Shipment`: Represents a shipment and its information.
-   `DeliveryCenter`: Stores and manages shipment objects.

Objects are created from these classes to represent addresses,
shipments, and the delivery center.

### 4.2 Encapsulation

The `Shipment` class uses attributes with leading underscores and public
properties to control access to its data.

-   `tracking_code`: Read-only property.
-   `description`: Read/write property with validation.
-   `weight`: Read/write property with positive-number validation.
-   `delivery_fee`: Public getter; direct assignment through its
    property is rejected.
-   `destination`: Read/write property that accepts a `DeliveryAddress`
    object.
-   `estimated_cost`: Calculated property.

### 4.3 Properties and Validation

Python's `@property` and setter decorators are used to control access to
shipment attributes. Invalid descriptions and weights are rejected with
an explanatory message.

### 4.4 Indexing Methods

The `DeliveryCenter` class implements:

-   `__getitem__()` to retrieve a shipment by index.
-   `__setitem__()` to replace a shipment at a valid index.

These methods provide indexer-like behavior in Python. An invalid index
returns `None` when retrieving a shipment and is ignored when setting
one.

### 4.5 Object Copying

The program uses Python's `copy.copy()` function to create a copy of a
`DeliveryAddress` object. It then changes the city in the copied object
and prints both addresses.

## 5. Classes Description

### DeliveryAddress

This class stores:

-   `city`
-   `street`
-   `building_number`

It includes the `get_full_address()` method, which returns the complete
address as a formatted string.

### Shipment

This class stores:

-   `tracking_code`
-   `description`
-   `weight`
-   `delivery_fee`
-   `destination`

It includes:

-   `update_delivery_fee(new_fee)`: Updates the delivery fee only if the
    new fee is greater than zero.

-   `print_shipment()`: Displays all shipment information, including the
    estimated cost.

-   `estimated_cost`: Calculates the cost using the formula:

    **Estimated Cost = Delivery Fee + (Weight × 5)**

### DeliveryCenter

This class stores up to 10 shipments in a private list.

It includes:

-   `add_shipment(shipment)`: Adds a shipment to the first available
    position and returns `True` if successful or `False` if the center
    is full.
-   `__getitem__(index)`: Retrieves a shipment by its position.
-   `__setitem__(index, shipment)`: Replaces a shipment at a valid
    position.

## 6. Technologies Used

-   **Programming Language:** Python
-   **Programming Paradigm:** Object-Oriented Programming (OOP)
-   **Python Module:** `copy` (used to demonstrate object copying)
-   **Application Type:** Console Application

No third-party packages are required by the current implementation.

## 7. How to Run the Project

### Requirements

-   Python 3 installed on your computer.
-   A terminal or code editor such as Visual Studio Code.

### Steps

1.  Download or clone this repository.
2.  Open the project folder in Visual Studio Code or a terminal.
3.  Open a terminal in the project folder.
4.  Run the following command:

``` bash
python "assignment oop.py"
```

If your system uses the `py` launcher on Windows, you can run:

``` bash
py "assignment oop.py"
```

## 8. Program Workflow

1.  The program creates a `DeliveryCenter` object.
2.  The user enters the information for three shipments:
    -   Tracking code
    -   Description
    -   Weight
    -   Delivery fee
    -   Destination city, street, and building number
3.  Each shipment is created and added to the delivery center.
4.  The program displays the stored shipments using indexing.
5.  The user enters a tracking code to search for a shipment.
6.  The matching shipment is displayed, or the program prints
    `Shipment not found.`
7.  Finally, the program demonstrates copying a delivery address and
    modifying the copied object.

## 9. Estimated Cost Example

For a shipment with:

-   Weight = 3
-   Delivery Fee = 100

The estimated cost is:

**100 + (3 × 5) = 115**

## 10. Conclusion

The Smart Delivery Management System demonstrates how Object-Oriented
Programming can be used to organize and manage shipment data in a simple
console application. It brings together classes, objects, encapsulation,
properties, validation, indexing methods, object copying, and basic
searching in one project.

The project provides a foundation that could be extended in the future
with features such as shipment status tracking, persistent data storage,
and a graphical user interface.

------------------------------------------------------------------------

**Project:** Smart Delivery Management System\
**Language:** Python\
**Course Topic:** Object-Oriented Programming (OOP)
