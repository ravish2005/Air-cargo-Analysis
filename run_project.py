"""
BCG Air Cargo SQL Project - Master Execution Script
This script loads all datasets into SQLite, executes all project queries (Q2 - Q13),
applies data quality fixes, and prints structured outputs.
"""

import os
import sqlite3
import pandas as pd

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATASETS_DIR = os.path.join(BASE_DIR, "Datasets")
DB_PATH = os.path.join(BASE_DIR, "air_cargo.db")

def run_project():
    print("=" * 70)
    print("      BCG AIR CARGO AVIATION PROJECT - MASTER EXECUTION")
    print("=" * 70)
    
    # 1. Load Datasets
    print("\n[1/4] Loading CSV Datasets...")
    customer_df = pd.read_csv(os.path.join(DATASETS_DIR, "customer.csv"))
    passengers_df = pd.read_csv(os.path.join(DATASETS_DIR, "passengers_on_flights.csv"))
    routes_df = pd.read_csv(os.path.join(DATASETS_DIR, "routes.csv"))
    ticket_df = pd.read_csv(os.path.join(DATASETS_DIR, "ticket_details.csv"))
    
    print(f"  - Customer table: {len(customer_df)} rows")
    print(f"  - Passengers table: {len(passengers_df)} rows")
    print(f"  - Routes table: {len(routes_df)} rows")
    print(f"  - Ticket Details table: {len(ticket_df)} rows")
    
    # 2. Database Connection
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Write Raw Tables
    customer_df.to_sql("customer", conn, if_exists="replace", index=False)
    passengers_df.to_sql("passengers_on_flights", conn, if_exists="replace", index=False)
    routes_df.to_sql("routes", conn, if_exists="replace", index=False)
    ticket_df.to_sql("ticket_details", conn, if_exists="replace", index=False)
    
    # Write Cleaned Tables
    ticket_clean = ticket_df.copy()
    ticket_clean['brand'] = ticket_clean['brand'].replace({'Bristish Airways': 'British Airways'})
    ticket_clean['class_id'] = ticket_clean['class_id'].replace({'Bussiness': 'Business'})
    ticket_clean.to_sql("ticket_details_clean", conn, if_exists="replace", index=False)
    
    passengers_clean = passengers_df.copy()
    passengers_clean['class_id'] = passengers_clean['class_id'].replace({'Bussiness': 'Business'})
    passengers_clean.to_sql("passengers_on_flights_clean", conn, if_exists="replace", index=False)
    
    print("  -> SQLite Database successfully updated at 'air_cargo.db'")

    # Helper function
    def execute_and_print(qn_num, title, query):
        print(f"\n----------------------------------------------------------------------")
        print(f"Question {qn_num}: {title}")
        print("----------------------------------------------------------------------")
        res = pd.read_sql_query(query, conn)
        print(res.to_string(index=False))
        print(f"\nTotal Returned Records: {len(res)}")
        return res

    # 3. Execute Solutions Q2 - Q13
    print("\n[2/4] Executing Project Solutions Q2 to Q13...")

    # Q2
    execute_and_print("2", "Route Distance Check (< 0 miles)", """
        SELECT * FROM routes WHERE distance_miles < 0;
    """)

    # Q3
    execute_and_print("3", "Passengers Traveling in Routes 01 to 25", """
        SELECT DISTINCT c.customer_id, c.first_name, c.last_name, p.route_id, p.travel_date
        FROM customer AS c
        INNER JOIN passengers_on_flights AS p ON c.customer_id = p.customer_id
        WHERE p.route_id BETWEEN 1 AND 25
        ORDER BY p.route_id, c.customer_id;
    """)

    # Q4
    execute_and_print("4", "Business Class Passengers & Total Revenue (Cleaned Data)", """
        SELECT SUM(no_of_tickets) AS number_passenger_business,
               SUM(Price_per_ticket * no_of_tickets) AS total_revenue_business
        FROM ticket_details_clean
        WHERE class_id = 'Business';
    """)

    # Q5
    execute_and_print("5", "Customer Full Name Extraction", """
        SELECT customer_id, first_name || ' ' || last_name AS customer_full_name
        FROM customer
        LIMIT 10;
    """)

    # Q6
    execute_and_print("6", "Customers Registered & Booked Tickets", """
        SELECT DISTINCT t.customer_id, c.first_name, c.last_name, t.no_of_tickets
        FROM ticket_details AS t
        INNER JOIN customer AS c ON t.customer_id = c.customer_id
        WHERE p_date IS NOT NULL AND no_of_tickets IS NOT NULL
        ORDER BY t.customer_id ASC;
    """)

    # Q7
    execute_and_print("7", "Emirates Airline Customers", """
        SELECT DISTINCT t.customer_id, t.brand, c.first_name, c.last_name
        FROM ticket_details AS t
        LEFT JOIN customer AS c ON t.customer_id = c.customer_id
        WHERE t.brand = 'Emirates'
        ORDER BY t.customer_id ASC;
    """)

    # Q8
    execute_and_print("8", "Economy Plus Passengers (GROUP BY & HAVING)", """
        SELECT p.customer_id, p.class_id, c.first_name, c.last_name
        FROM passengers_on_flights AS p
        LEFT JOIN customer AS c ON p.customer_id = c.customer_id
        GROUP BY p.customer_id, p.class_id, c.first_name, c.last_name
        HAVING p.class_id = 'Economy Plus';
    """)

    # Q9
    execute_and_print("9", "Revenue > $10,000 Check", """
        SELECT SUM(price_per_ticket * no_of_tickets) AS total_revenue,
               CASE WHEN SUM(price_per_ticket * no_of_tickets) > 10000 THEN 'Crossed' ELSE 'Not Crossed' END AS Revenue_Crossed_10000
        FROM ticket_details;
    """)

    # Q10
    execute_and_print("10", "Business Class Customers & Airline Brand", """
        SELECT t.customer_id, t.class_id, t.brand, c.first_name, c.last_name
        FROM ticket_details_clean AS t
        LEFT JOIN customer AS c ON t.customer_id = c.customer_id
        WHERE t.class_id = 'Business';
    """)

    # Q12
    execute_and_print("12", "Routes > 2000 Miles", """
        SELECT * FROM routes WHERE distance_miles > 2000 ORDER BY distance_miles DESC LIMIT 10;
    """)

    # Q13
    execute_and_print("13", "Distance Travel Categorization (SDT, IDT, LDT)", """
        SELECT route_id, flight_num, origin_airport, destination_airport, distance_miles,
               CASE 
                 WHEN distance_miles <= 2000 THEN 'short distance travel (SDT)'
                 WHEN distance_miles > 6500 THEN 'long-distance travel (LDT)'
                 ELSE 'intermediate distance travel (IDT)'
               END AS flight_category
        FROM routes
        ORDER BY distance_miles DESC
        LIMIT 10;
    """)

    # 4. Strategic Business Summary
    print("\n" + "=" * 70)
    print("[3/4] EXECUTIVE SUMMARY STATS")
    print("=" * 70)
    tot_rev = pd.read_sql_query("SELECT SUM(price_per_ticket * no_of_tickets) AS rev, SUM(no_of_tickets) AS tickets FROM ticket_details_clean;", conn)
    print(f"  - Total Revenue: ${tot_rev['rev'].iloc[0]:,.2f}")
    print(f"  - Total Tickets Sold: {tot_rev['tickets'].iloc[0]}")
    
    conn.close()
    print("\n[4/4] PROJECT EXECUTION SUCCESSFULLY COMPLETED!")
    print("=" * 70)

if __name__ == "__main__":
    run_project()
