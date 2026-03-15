# Malpani Group GatePass Management System
## System Documentation Report

---

## 1. DATABASE DESIGN

### 1.1 User Table
| Field Name | Data Type | Size | Constraints |
|------------|-----------|------|-------------|
| id | Integer | - | Primary Key, Auto Increment |
| email | String | 120 | Unique, Not Null |
| password | String | 200 | Not Null |
| name | String | 100 | - |
| mobile | String | 20 | - |
| designation | String | 100 | - |
| location | String | 100 | - |

### 1.2 Employee Table
| Field Name | Data Type | Size | Constraints |
|------------|-----------|------|-------------|
| id | Integer | - | Primary Key, Auto Increment |
| code | String | 50 | Unique |
| first_name | String | 100 | - |
| middle_name | String | 100 | - |
| last_name | String | 100 | - |
| email | String | 120 | - |
| mobile | String | 20 | - |
| dob | Date | - | - |
| doj | Date | - | - |
| status | String | 20 | Default: Active/Inactive |
| gender | String | 10 | - |
| location | String | 100 | - |
| department | String | 100 | - |
| category | String | 50 | (STAFF/WORKER) |
| designation | String | 100 | - |
| user_profile | String | 100 | - |
| week_off | String | 20 | - |
| bank_ifsc | String | 20 | - |
| bank_account | String | 30 | - |
| company | String | 100 | - |
| grade | String | 20 | - |
| keka_code | String | 50 | - |
| ocode | String | 50 | - |

### 1.3 Gatepass Table
| Field Name | Data Type | Size | Constraints |
|------------|-----------|------|-------------|
| id | Integer | - | Primary Key, Auto Increment |
| gp_no | Integer | - | Unique, Not Null |
| emp_id | Integer | - | Foreign Key (Employee.id) |
| emp_name | String | 200 | - |
| type | String | 20 | (Official/Private) |
| from_location | String | 100 | - |
| to_location | String | 100 | - |
| from_dept | String | 100 | - |
| to_dept | String | 100 | - |
| reason | Text | - | - |
| out_time | DateTime | - | - |
| in_time | DateTime | - | - |
| posting_status | String | 20 | Default: Pending |
| created_at | DateTime | - | Default: Current Time |

### 1.4 TravelExpense Table
| Field Name | Data Type | Size | Constraints |
|------------|-----------|------|-------------|
| id | Integer | - | Primary Key, Auto Increment |
| emp_name | String | 200 | - |
| gender | String | 10 | - |
| date | DateTime | - | - |
| department | String | 100 | - |
| designation | String | 100 | - |
| from_location | String | 100 | - |
| to_location | String | 100 | - |
| travel_mode | String | 50 | - |
| amount | Float | - | - |
| status | String | 20 | Default: Pending |
| approved_by | String | 200 | - |
| approved_date | DateTime | - | - |
| remarks | Text | - | - |

### 1.5 FuelExpense Table
| Field Name | Data Type | Size | Constraints |
|------------|-----------|------|-------------|
| id | Integer | - | Primary Key, Auto Increment |
| emp_name | String | 200 | - |
| department | String | 100 | - |
| date | DateTime | - | - |
| vehicle_type | String | 50 | - |
| from_location | String | 100 | - |
| to_location | String | 100 | - |
| km | Float | - | - |
| amount | Float | - | - |
| status | String | 20 | Default: Pending |
| approved_by | String | 200 | - |
| approved_date | DateTime | - | - |
| remarks | Text | - | - |

### 1.6 FoodExpense Table
| Field Name | Data Type | Size | Constraints |
|------------|-----------|------|-------------|
| id | Integer | - | Primary Key, Auto Increment |
| emp_name | String | 200 | - |
| department | String | 100 | - |
| location | String | 100 | - |
| date | DateTime | - | - |
| meal_type | String | 50 | - |
| amount | Float | - | - |
| status | String | 20 | Default: Pending |
| approved_by | String | 200 | - |
| approved_date | DateTime | - | - |
| remarks | Text | - | - |

### 1.7 StationaryExpense Table
| Field Name | Data Type | Size | Constraints |
|------------|-----------|------|-------------|
| id | Integer | - | Primary Key, Auto Increment |
| emp_name | String | 200 | - |
| department | String | 100 | - |
| date | DateTime | - | - |
| item_category | String | 50 | - |
| items | Text | - | - |
| shop_name | String | 200 | - |
| amount | Float | - | - |
| status | String | 20 | Default: Pending |
| approved_by | String | 200 | - |
| approved_date | DateTime | - | - |
| remarks | Text | - | - |

### 1.8 HotelExpense Table
| Field Name | Data Type | Size | Constraints |
|------------|-----------|------|-------------|
| id | Integer | - | Primary Key, Auto Increment |
| emp_name | String | 200 | - |
| hotel_name | String | 200 | - |
| location | String | 100 | - |
| date | DateTime | - | - |
| room_type | String | 50 | - |
| amount | Float | - | - |
| status | String | 20 | Default: Pending |
| approved_by | String | 200 | - |
| approved_date | DateTime | - | - |
| remarks | Text | - | - |

### 1.9 MedicalExpense Table
| Field Name | Data Type | Size | Constraints |
|------------|-----------|------|-------------|
| id | Integer | - | Primary Key, Auto Increment |
| emp_name | String | 200 | - |
| date | DateTime | - | - |
| location | String | 100 | - |
| expense_type | String | 50 | - |
| amount | Float | - | - |
| status | String | 20 | Default: Pending |
| approved_by | String | 200 | - |
| approved_date | DateTime | - | - |
| remarks | Text | - | - |

### 1.10 Purchase Table
| Field Name | Data Type | Size | Constraints |
|------------|-----------|------|-------------|
| id | Integer | - | Primary Key, Auto Increment |
| category | String | 50 | - |
| emp_name | String | 200 | - |
| department | String | 100 | - |
| location | String | 100 | - |
| mobile | String | 20 | - |
| date | DateTime | - | - |
| shop_name | String | 200 | - |
| material_type | String | 50 | - |
| item_category | String | 50 | - |
| gift_type | String | 50 | - |
| holiday_type | String | 50 | - |
| purchase_type | String | 50 | - |
| amount | Float | - | - |
| items | Text | - | - |
| extra | Text | - | - |
| status | String | 20 | Default: Pending |
| approved_by | String | 200 | - |
| approved_date | DateTime | - | - |
| remarks | Text | - | - |

---

## 2. ER DIAGRAM (Entity-Relationship)

```
┌─────────────────┐
│     USER        │
├─────────────────┤
│ PK id           │
│ email           │
│ password        │
│ name            │
│ mobile          │
│ designation     │
│ location        │
└─────────────────┘
         │1        1
         │          
         │          
┌─────────────────┐
│   EMPLOYEE      │              <─ central 1‑to‑many hub
├─────────────────┤
│ PK id           │
│ FK user_id      │
│ code            │
│ first_name      │
│ middle_name     │
│ last_name       │
│ email           │
│ mobile          │
│ dob             │
│ doj             │
│ status          │
│ gender          │
│ location        │
│ department      │
│ category        │
│ designation     │
│ user_profile    │
│ week_off        │
│ bank_ifsc       │
│ bank_account    │
│ company         │
│ grade           │
│ keka_code       │
│ ocode           │
└─────────────────┘
     │1..* ┌──────────────────────┬──────────────────┬────────────┬─────────────┐
     │     │                      │                  │            │             │
     ▼     ▼                      ▼                  ▼            ▼             ▼
┌──────────┐  ┌──────────────┐  ┌──────────────┐  ┌──────────┐  ┌──────────┐  ┌───────────┐
│GATEPASS  │  │PURCHASE      │  │TRAVELEXPENSE │  │FOODEXPENSE│  │FUELEXPENSE│  │STATIONARY │
│FK emp_id │  │FK emp_id     │  │FK emp_id     │  │FK emp_id  │  │FK emp_id  │  │EXPENSE    │
└──────────┘  └──────────────┘  └──────────────┘  └──────────┘  └──────────┘  └───────────┘
     │
     │
     ▼
┌───────────────┐  ┌───────────────┐  ┌───────────────┐
│HOTELEXPENSE   │  │MEDICALEXPENSE │  │…other tables  │
│FK emp_id      │  │FK emp_id      │  │(e.g. additional│
└───────────────┘  └───────────────┘  │ expense types) │
                   │                  └───────────────┘
                   ▼
               (hierarchy continues)
```


---

## 3. CONTEXT DIAGRAM

```
                    ┌───────────────────────────────────────┐
                    │                                       │
                    │   MALPANI GATEPASS MANAGEMENT        │
                    │           SYSTEM                     │
                    │                                       │
    ┌──────────┐   │   ┌─────────────────────────────┐   │   ┌──────────┐
    │          │   │   │                             │   │   │          │
    │ EMPLOYEE │───┼──▶│                             │◀───┼───│    HR    │
    │          │   │   │    SYSTEM PROCESSES         │   │   │          │
    └──────────┘   │   │                             │   │   └──────────┘
                   │   │  - Gatepass Management      │   │
    ┌──────────┐   │   │  - Travel Expenses         │   │   ┌──────────┐
    │          │   │   │  - Fuel Expenses           │   │   │          │
    │MANAGER   │───┼──▶│  - Food Expenses           │◀───┼───│ADMINISTRATOR
    │          │   │   │  - Hotel Expenses          │   │   │          │
    └──────────┘   │   │  - Medical Expenses        │   │   └──────────┘
                   │   │  - Purchases               │   │
    ┌──────────┐   │   │  - Employee Management    │   │   ┌──────────┐
    │          │   │   │  - HR Approval Workflow    │   │   │          │
    │  USER    │───┼──▶│                             │◀───┼───│  DATABASE │
    │          │   │   │                             │   │   │          │
    └──────────┘   │   └─────────────────────────────┘   │   └──────────┘
                   │                                       │
                   └───────────────────────────────────────┘
```

---

## 4. DFD DIAGRAM (Data Flow Diagram)

### Level 0 - Context Diagram
```
                    ┌─────────────┐
                    │   External  │
                    │    Entity   │
                    └──────┬──────┘
                           │
                           ▼
                    ┌─────────────┐
                    │    SYSTEM   │
                    │   (GPMIS)   │
                    └──────┬──────┘
                           │
                           ▼
                    ┌─────────────┐
                    │   Database  │
                    └─────────────┘
```

### Level 1 - Main Processes
```
    ┌─────────────────────────────────────────────────────────────┐
    │                                                             │
    │  ┌──────────┐    ┌──────────┐    ┌──────────┐             │
    │  │ Gatepass │    │ Travel   │    │ Purchase │             │
    │  │ Process  │    │ Process  │    │ Process  │             │
    │  └────┬─────┘    └────┬─────┘    └────┬─────┘             │
    │       │               │               │                    │
    │       └───────────────┼───────────────┘                    │
    │                       │                                    │
    │                       ▼                                    │
    │              ┌─────────────────┐                          │
    │              │  HR Approval   │                          │
    │              │    Process     │                          │
    │              └────────┬────────┘                          │
    │                       │                                    │
    │                       ▼                                    │
    │              ┌─────────────────┐                          │
    │              │    Database     │                          │
    │              └─────────────────┘                          │
    │                                                             │
    └─────────────────────────────────────────────────────────────┘
```

### Level 2 - Detailed Process
```
    ┌──────────────────────────────────────────────────────────────────┐
    │                         USER INPUT                              │
    └──────────────────────────┬─────────────────────────────────────┘
                               │
                               ▼
    ┌────────────────────────────────────────────────────────────────┐
    │                      GATEPASS MODULE                           │
    │  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐    │
    │  │  Entry   │  │  Post    │  │  Close   │  │ Report   │    │
    │  └────┬─────┘  └────┬─────┘  └────┬─────┘  └────┬─────┘    │
    │       │              │              │              │           │
    └───────┼──────────────┼──────────────┼──────────────┼───────────┘
            │              │              │              │
            ▼              ▼              ▼              ▼
    ┌────────────────────────────────────────────────────────────────┐
    │                     GATEPASS DATABASE                          │
    │  ┌──────────┐  ┌──────────┐  ┌──────────┐                   │
    │  │  Gate   │  │ Employee │  │  User    │                   │
    │  │  pass   │  │          │  │          │                   │
    │  └─────────┘  └──────────┘  └──────────┘                   │
    └────────────────────────────────────────────────────────────────┘
```

---

## 5. UML DIAGRAMS

### 5.1 CLASS DIAGRAM

```
┌─────────────────────────────────────────────────────────────────────────┐
│                            USER                                          │
├─────────────────────────────────────────────────────────────────────────┤
│ - id: Integer                                                           │
│ - email: String                                                         │
│ - password: String                                                      │
│ - name: String                                                          │
│ - mobile: String                                                        │
│ - designation: String                                                   │
│ - location: String                                                      │
├─────────────────────────────────────────────────────────────────────────┤
│ + login()                                                               │
│ + logout()                                                              │
└─────────────────────────────────────────────────────────────────────────┘
                                    △
                                    │ 1..*
                                    │
┌─────────────────────────────────────────────────────────────────────────┐
│                           EMPLOYEE                                      │
├─────────────────────────────────────────────────────────────────────────┤
│ - id: Integer                                                          │
│ - code: String                                                         │
│ - first_name: String                                                   │
│ - middle_name: String                                                  │
│ - last_name: String                                                     │
│ - email: String                                                        │
│ - mobile: String                                                        │
│ - dob: Date                                                            │
│ - doj: Date                                                            │
│ - status: String                                                       │
│ - gender: String                                                       │
│ - location: String                                                     │
│ - department: String                                                   │
│ - category: String                                                     │
│ - designation: String                                                  │
│ - user_profile: String                                                 │
│ - week_off: String                                                     │
│ - bank_ifsc: String                                                    │
│ - bank_account: String                                                 │
│ - company: String                                                      │
│ - grade: String                                                        │
│ - keka_code: String                                                    │
│ - ocode: String                                                        │
├─────────────────────────────────────────────────────────────────────────┤
│ + add_employee()                                                       │
│ + update_employee()                                                    │
│ + view_employee()                                                      │
└─────────────────────────────────────────────────────────────────────────┘
         △                              △                              △
         │ 1..*                         │ 1..*                         │ 1..*
         │                              │                              │
┌────────┴────────┐         ┌───────────┴──────────┐      ┌──────────┴──────────┐
│    GATEPASS    │         │    TRAVELEXPENSE    │      │     PURCHASE        │
├────────────────┤         ├─────────────────────┤      ├──────────────────────┤
│ - id           │         │ - id                │      │ - id                 │
│ - gp_no        │         │ - emp_name         │      │ - category           │
│ - emp_id       │         │ - gender           │      │ - emp_name           │
│ - emp_name     │         │ - date             │      │ - department         │
│ - type         │         │ - department       │      │ - location           │
│ - from_location│         │ - designation      │      │ - mobile             │
│ - to_location │         │ - from_location    │      │ - date               │
│ - from_dept   │         │ - to_location      │      │ - shop_name          │
│ - to_dept     │         │ - travel_mode      │      │ - material_type      │
│ - reason       │         │ - amount           │      │ - item_category      │
│ - out_time    │         │ - status           │      │ - gift_type          │
│ - in_time     │         │ - approved_by      │      │ - holiday_type       │
│ - status      │         │ - approved_date    │      │ - purchase_type      │
│ - created_at  │         │ - remarks          │      │ - amount             │
└────────────────┘         └─────────────────────┘      │ - items             │
                                                           │ - extra             │
                          + submit_expense()               │ - status            │
                          + approve_expense()              │ - approved_by       │
                          + reject_expense()              │ - approved_date     │
                                                           │ - remarks           │
                                                           └─────────────────────┘
```

### 5.2 USE CASE DIAGRAM

```
                              ┌──────────────────┐
                              │     ACTOR        │
                              │   ┌──────────┐   │
                              │   │ Employee │   │
                              │   └──────────┘   │
                              └────────┬─────────┘
                                       │
        ┌──────────────────────────────┼──────────────────────────────┐
        │                              │                              │
        │                              │                              │
        ▼                              ▼                              ▼
┌───────────────┐            ┌─────────────────┐          ┌─────────────────┐
│  Login       │            │  Submit Travel  │          │  View My       │
│  System      │            │  Expense        │          │  Expenses      │
└───────────────┘            └─────────────────┘          └─────────────────┘
        │                              │                              │
        │                              │                              │
        ▼                              ▼                              ▼
┌───────────────┐            ┌─────────────────┐          ┌─────────────────┐
│  Logout      │            │  Submit Fuel   │          │  View My       │
│              │            │  Expense        │          │  Purchases     │
└───────────────┘            └─────────────────┘          └─────────────────┘
        │                              │                              │
        │                              │                              │
        ▼                              ▼                              ▼
┌───────────────┐            ┌─────────────────┐          ┌─────────────────┐
│  Create      │            │  Submit Food   │          │  View Gatepass │
│  Gatepass    │            │  Expense        │          │  History       │
└───────────────┘            └─────────────────┘          └─────────────────┘
        │                              │                              │
        │                              │                              │
        ▼                              ▼                              ▼
┌───────────────┐            ┌─────────────────┐          ┌─────────────────┐
│  Post        │            │  Submit Hotel  │          │  Create        │
│  Gatepass    │            │  Expense        │          │  Employee      │
└───────────────┘            └─────────────────┘          └─────────────────┘
        │                              │                              │
        │                              │                              │
        ▼                              ▼                              ▼
┌───────────────┐            ┌─────────────────┐          ┌─────────────────┐
│  Close       │            │  Submit Medical │          │  Edit Employee │
│  Gatepass    │            │  Expense        │          │                │
└───────────────┘            └─────────────────┘          └─────────────────┘
        │                              │
        │                              │
        ▼                              ▼
┌───────────────┐            ┌─────────────────┐
│  View Gatepass│            │  Submit         │
│  Report      │            │  Purchase       │
└───────────────┘            └─────────────────┘

                ┌──────────────────┐
                │     ACTOR        │
                │   ┌──────────┐   │
                │   │    HR    │   │
                │   └──────────┘   │
                └────────┬─────────┘
                         │
         ┌───────────────┼───────────────┐
         │               │               │
         ▼               ▼               ▼
┌───────────────┐ ┌───────────────┐ ┌───────────────┐
│ Approve      │ │ Reject        │ │ View All     │
│ Expenses     │ │ Expenses      │ │ Employees    │
└───────────────┘ └───────────────┘ └───────────────┘
         │               │               │
         ▼               ▼               ▼
┌───────────────┐ ┌───────────────┐ ┌───────────────┐
│ Approve      │ │ View All      │ │ Employee     │
│ Purchases    │ │ Expenses      │ │ Reports      │
└───────────────┘ └───────────────┘ └───────────────┘
```

### 5.3 SEQUENCE DIAGRAM - Gatepass Entry

```
┌─────────┐     ┌──────────┐     ┌──────────┐     ┌──────────┐     ┌────────┐
│Employee │     │  System  │     │ Database │     │    HR    │     │ Employee│
└────┬────┘     └────┬─────┘     └────┬─────┘     └────┬─────┘     └───┬────┘
     │                │                │                │               │
     │  1. Select Employee │            │                │               │
     │───────────────────▶│                │                │               │
     │                │                │                │               │
     │  2. Enter Gatepass Details      │                │               │
     │───────────────────▶│                │                │               │
     │                │                │                │               │
     │                │  3. Validate   │                │               │
     │                │────────────────▶│                │               │
     │                │                │                │               │
     │                │  4. Save       │                │               │
     │                │────────────────▶│                │               │
     │                │                │                │               │
     │                │  5. Confirm    │                │               │
     │◀────────────────│                │                │               │
     │                │                │                │               │
     │                │  6. Show in    │                │               │
     │                │────────────────▶│                │               │
     │                │                │                │               │
     │                │                │  7. Pending   │               │
     │                │                │────────────────▶│               │
     │                │                │                │               │
     │                │                │                │   8. Approve │
     │                │                │◀───────────────│               │
     │                │                │                │               │
     │                │                │  9. Update    │               │
     │                │◀────────────────│                │               │
     │                │                │                │               │
```

### 5.4 SEQUENCE DIAGRAM - Expense Submission

```
┌─────────┐     ┌──────────┐     ┌──────────┐     ┌──────────┐
│Employee │     │  System  │     │ Database │     │    HR    │
└────┬────┘     └────┬─────┘     └────┬─────┘     └────┬─────┘
     │                │                │                │
     │  1. Select Expense Type        │                │
     │───────────────────▶│                │                │
     │                │                │                │
     │  2. Fill Expense Form         │                │
     │───────────────────▶│                │                │
     │                │                │                │
     │                │  3. Validate   │                │
     │                │────────────────▶│                │
     │                │                │                │
     │                │  4. Save with  │                │
     │                │     status=     │                │
     │                │     Pending     │                │
     │                │────────────────▶│                │
     │                │                │                │
     │                │  5. Confirmation               │
     │◀────────────────│                │                │
     │                │                │                │
     │                │  6. Show in   │                │
     │                │     HR        │                │
     │                │     Approval  │                │
     │                │────────────────▶│                │
     │                │                │                │
     │                │                │  7. Review    │
     │                │                │◀───────────────│
     │                │                │                │
     │                │                │  8. Approve/  │
     │                │                │     Reject     │
     │                │                │────────────────▶│
     │                │                │                │
     │                │  9. Update    │                │
     │                │◀──────────────│                │
     │                │                │                │
     │  10. View Status              │                │
     │───────────────────▶│                │                │
     │                │                │                │
```

### 5.5 ACTIVITY DIAGRAM - Expense Approval Process

```
                           ┌─────────────────────┐
                           │    START           │
                           └──────────┬──────────┘
                                      │
                                      ▼
                           ┌─────────────────────┐
                           │ Employee Submits   │
                           │    Expense         │
                           └──────────┬──────────┘
                                      │
                                      ▼
                           ┌─────────────────────┐
                           │   System Saves     │
                           │   with Status      │
                           │   = "Pending"      │
                           └──────────┬──────────┘
                                      │
                                      ▼
                           ┌─────────────────────┐
                           │ HR Reviews         │
                           │    Expense         │
                           └──────────┬──────────┘
                                      │
                         ┌────────────┴────────────┐
                         │                         │
                         ▼                         ▼
              ┌──────────────────┐    ┌──────────────────┐
              │   Approve?       │    │   Approve?       │
              └────────┬─────────┘    └────────┬─────────┘
                       │                         │
              ┌────────┴─────────┐    ┌─────────┴────────┐
              │                  │    │                 │
              ▼                  ▼    ▼                 ▼
     ┌──────────────┐   ┌──────────────┐  ┌─────────────────┐
     │    YES       │   │     NO       │  │      NO        │
     └──────┬───────┘   └──────┬───────┘  └────────┬────────┘
            │                  │                   │
            ▼                  ▼                   ▼
   ┌──────────────┐   ┌──────────────┐   ┌──────────────┐
   │ Update Status│   │ Update Status│   │ Send Back to │
   │ to Approved │   │ to Rejected │   │ Employee     │
   └──────┬───────┘   └──────┬───────┘   └──────┬───────┘
          │                  │                   │
          ▼                  ▼                   ▼
   ┌──────────────┐   ┌──────────────┐   ┌──────────────┐
   │ Set Approved│   │ Set Rejected │   │ Employee     │
   │ By & Date   │   │ By & Date   │   │ Notified     │
   └──────┬───────┘   └──────┬───────┘   └──────┬───────┘
          │                  │                   │
          └──────────────────┼───────────────────┘
                             │
                             ▼
                    ┌─────────────────────┐
                    │       END          │
                    └─────────────────────┘
```

### 5.6 ACTIVITY DIAGRAM - Gatepass Process

```
                    ┌─────────────────────┐
                    │    START           │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ Employee Creates   │
                    │    Gatepass        │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ Status = "Pending" │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ Manager Posts     │
                    │    Gatepass        │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ Status = "Posted"  │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ Employee Returns   │
                    │ & Closes Gatepass  │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ Status = "Closed"  │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │       END          │
                    └─────────────────────┘
```

---

## 6. SYSTEM FEATURES SUMMARY

### 6.1 Modules

1. **Authentication Module**
   - Login/Logout
   - User Management

2. **Gatepass Module**
   - Entry (Create new gatepass)
   - Post (Manager approval)
   - Close (Employee returns)
   - In/Out Tracking
   - Report Generation
   - Export to CSV

3. **Travel Request Module**
   - Travel Expense
   - Fuel Expense
   - Food Expense
   - Hotel Expense
   - Medical Expense
   - Stationary Expense

4. **Purchase Module**
   - Stationary Purchase
   - Goodwill Purchase
   - Holidays Purchase
   - Material Purchase
   - Other Purchase

5. **HR Module**
   - Employee Master
   - Employee List
   - Employee Edit
   - Employee View (Profile)
   - HR Approval Dashboard
   - Approve/Reject Expenses
   - Approve/Reject Purchases

6. **Dashboard**
   - Statistics Overview
   - Quick Actions
   - Recent Activities
   - Pending Approvals Count

### 6.2 User Roles

1. **Employee**
   - Create gatepass
   - Submit expenses
   - Submit purchases
   - View own history
   - View gatepass status

2. **Manager**
   - Post gatepasses
   - Close gatepasses
   - View reports

3. **HR**
   - Approve/Reject expenses
   - Approve/Reject purchases
   - Manage employees
   - View all data

---

## 7. TECHNOLOGY STACK

- **Backend**: Python (Flask)
- **Database**: SQLite
- **ORM**: SQLAlchemy
- **Frontend**: HTML, CSS, Bootstrap 5
- **Icons**: Font Awesome
- **JavaScript**: Vanilla JS

---

*Document Generated for Malpani Group GatePass Management System*
*All Rights Reserved © 2026*

