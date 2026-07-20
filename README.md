# ✈️ Air Cargo Aviation SQL & Business Intelligence Analytics

[![Database](https://img.shields.io/badge/Database-SQLite%20%7C%20MySQL-blue?style=for-the-badge&logo=sqlite)](https://sqlite.org)
[![Python](https://img.shields.io/badge/Python-3.13+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Pandas](https://img.shields.io/badge/Data_Analysis-Pandas-150458?style=for-the-badge&logo=pandas)](https://pandas.pydata.org)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

An end-to-end SQL and Data Analytics project evaluating passenger flight itineraries, ticket revenue, brand market share, and route network operational efficiency for an aviation service provider.

---

## 📌 Executive Summary

This project models, audits, and analyzes **Air Cargo Aviation** data using SQL and Python. It answers critical business questions regarding customer loyalty, revenue generation across travel classes, fleet distribution, and route distance profiling.

### Key Performance Indicators (KPIs)
* 💰 **Total Ticket Revenue**: **$15,369.00** across 50 completed transactions.
* 🎯 **Target Milestone**: Exceeded $10,000 revenue target by **+$5,369.00** (+53.7%).
* 🥇 **Top Airline Brand**: **Emirates** ($5,634 revenue | 36.7% market share).
* 💎 **Highest Yield Class**: **Business Class** ($6,034 revenue | 39.3% revenue share).
* ✈️ **Fleet Backbone**: **Boeing 767-301ER** (operates 35.3% of logged passenger flights).
* 🛠️ **Data Quality Recovery**: Identified and fixed critical data entry typos (`"Bristish Airways"`, `"Bussiness"`), unlocking **$6,034.00** in previously uncounted business class revenue.

---

## 🧬 Entity-Relationship (ER) Diagram

```mermaid
erDiagram
    CUSTOMER ||--o{ PASSENGERS_ON_FLIGHTS : "books flight"
    CUSTOMER ||--o{ TICKET_DETAILS : "purchases ticket"
    ROUTES ||--o{ PASSENGERS_ON_FLIGHTS : "operates route"
    
    CUSTOMER {
        int customer_id PK
        string first_name
        string last_name
        date date_of_birth
        string gender
    }

    PASSENGERS_ON_FLIGHTS {
        int customer_id FK
        string aircraft_id
        int route_id FK
        string depart
        string arrival
        string seat_num
        string class_id
        date travel_date
        int flight_num
    }

    TICKET_DETAILS {
        date p_date
        int customer_id FK
        string aircraft_id
        string class_id
        int no_of_tickets
        string a_code
        decimal price_per_ticket
        string brand
    }

    ROUTES {
        int route_id PK
        int flight_num
        string origin_airport
        string destination_airport
        string aircraft_id
        int distance_miles
    }
```

---

## 📂 Project Structure

```text
├── Datasets/
│   ├── customer.csv               # Customer demographic profiles
│   ├── passengers_on_flights.csv  # Passenger flight itineraries & seats
│   ├── routes.csv                 # Route network distances & origins
│   └── ticket_details.csv         # Ticket purchase transactions & prices
├── Solutions/                     # SQL query scripts (Questions 2 to 13)
│   ├── Qn 2                       # DDL constraints & route distance audit
│   ├── Qn 3                       # Route 1-25 passenger filter
│   ├── Qn 4                       # Business class revenue calculation
│   ├── Qn 5                       # Customer full name extraction
│   ├── Qn 6                       # Registered customers with bookings
│   ├── Qn 7                       # Emirates brand customer breakdown
│   ├── Qn 8                       # Economy Plus GROUP BY & HAVING query
│   ├── Qn 9                       # Revenue threshold evaluation (> $10k)
│   ├── Qn 10                      # Business class virtual database view
│   ├── Qn  11                     # Dynamic route procedure with exception handling
│   ├── Qn 12                      # Long distance route procedure (> 2k miles)
│   └── Qn 13                      # Route categorization procedure (SDT/IDT/LDT)
├── run_project.py                 # Master Python + SQLite execution script
├── air_cargo.db                   # Generated SQLite database file
└── README.md                      # Comprehensive project documentation
```

---

## 🔍 Detailed Query Solutions & Key Results

### Q2: Table Constraints & Data Audit
Enforced constraints (`distance_miles > 0` and `flight_num > 1`). Audit confirmed **0 invalid records**.

### Q3: Route 1 to 25 Passenger Analysis
Extracted **26 passenger travel records** flying routes between 1 and 25.

### Q4: Business Class Revenue Audit (Data Quality Fix)
* **Raw Query Result**: $0.00 *(due to `"Bussiness"` typo)*.
* **Cleaned Query Result**: **13 Passengers | $6,034.00 Total Revenue**.

### Q8: Economy Plus Passenger Analysis (`GROUP BY` & `HAVING`)
Identified **9 unique passengers** flying Economy Plus using post-aggregation filtering.

### Q9: Revenue Target Benchmark
Overall ticket revenue (**$15,369.00**) successfully crossed the $10,000 threshold.

### Q13: Network Route Distance Categorization
Categorized all 49 flight routes:
- **Short Distance Travel (SDT $\le$ 2000 mi)**: 25 routes (51.0%)
- **Intermediate Distance Travel (IDT 2001–6500 mi)**: 21 routes (42.9%)
- **Long Distance Travel (LDT > 6500 mi)**: 3 routes (6.1%)

---

## 📊 Strategic Business Intelligence

### 1. Airline Partner Market Share
| Airline Brand | Tickets Sold | Total Revenue | Revenue Share | Avg Ticket Price |
| :--- | :---: | :---: | :---: | :---: |
| **Emirates** | 18 | $5,634.00 | 36.7% | $313.00 |
| **Qatar Airways** | 13 | $4,270.00 | 27.8% | $328.46 |
| **British Airways** | 10 | $3,440.00 | 22.4% | $344.00 |
| **Jet Airways** | 9 | $2,025.00 | 13.2% | $225.00 |

### 2. Cabin Class Yield
- **Business Class**: 13 tickets | **$6,034.00** (39.3% revenue)
- **First Class**: 13 tickets | **$4,885.00** (31.8% revenue)
- **Economy Plus**: 10 tickets | **$2,460.00** (16.0% revenue)
- **Economy Class**: 14 tickets | **$1,990.00** (13.0% revenue)

> *Key Insight*: Premium cabins (**Business + First Class**) generate **71.1% of revenue** from **52.0% of total seats**.

---

## 🚀 How to Run Locally

### Prerequisites
* Python 3.10+ installed

### Execution
1. Clone the repository:
   ```bash
   git clone https://github.com/ravish2005/Air-cargo-Analysis.git
   cd Air-cargo-Analysis
   ```

2. Run the master python script:
   ```bash
   python run_project.py
   ```

---

## 👤 Author & Contact

* **Developer**: Ravish
* **GitHub**: [@ravish2005](https://github.com/ravish2005)
* **Repository**: [Air-cargo-Analysis](https://github.com/ravish2005/Air-cargo-Analysis.git)
