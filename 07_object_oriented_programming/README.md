# Object-Oriented Programming (OOP)

This module introduces the core concepts of Object-Oriented Programming (OOP) in Python using practical automotive examples.

Instead of learning OOP through abstract examples, each concept is demonstrated using vehicles, batteries, and health monitoring systems to simulate real-world automotive software.

---

## Topics Covered

### 1. Classes & Objects

Learn how to create reusable blueprints (classes) and instantiate real-world objects.

**File:**

```text
vehicle_class.py
```

---

### 2. Encapsulation

Protect important data using:

- Protected Attributes (`_`)
- Private Attributes (`__`)
- Getters
- Setters

This ensures vehicle information can be safely accessed and updated.

---

### 3. Inheritance

Learn how child classes inherit functionality from a parent class.

Example:

```text
Vehicle
│
├── ElectricVehicle
├── PetrolVehicle
└── HybridVehicle
```

**File:**

```text
inheritance.py
```

---

### 4. Polymorphism

Learn how different vehicle types respond differently to the same method call.

Example:

```python
vehicle.display()
```

Each vehicle displays its own information.

**File:**

```text
polymorphism.py
```

---

### 5. Composition

Learn the HAS-A relationship.

Instead of storing everything inside a Vehicle class:

```text
Vehicle
│
└── Battery
```

Composition creates smaller, reusable components that work together.

**File:**

```text
composition.py
```

---

# Learning Outcome

By completing this module, you'll understand:

- Classes
- Objects
- Constructors
- Methods
- Encapsulation
- Inheritance
- Method Overriding
- Polymorphism
- Composition

These concepts form the foundation for designing scalable Python applications.

---

# Automotive Relevance

Modern automotive software heavily relies on Object-Oriented Programming.

Examples include:

- Battery Management Systems (BMS)
- Vehicle Health Monitoring
- ADAS Software
- Sensor Management
- Fleet Management Platforms

The concepts learned in this module will be reused in **Project APEX**, where vehicle telemetry will be processed using object-oriented design.

---

**Author:** Venkatesan PRS