# Troy Mitchell
# Retirement Year Analyzer
# Enjoyment - I liked analyzing retirement data and understanding how social security minimums affect earnings.
# Struggle - Understanding how to properly join tables and ensure accurate calculations.
# How DDL and DML work and how I used them: DDL is used to define the structure of the database tables, 
# and DML is used to manipulate the data within those tables. I used DDL to create the Employee, Pay, and 
# SocialSecurityMin tables, and DML to insert data into them.
# How SQL SELECT JOIN works and how I used it: SQL SELECT JOIN allows 
# combining data from multiple tables based on a related column. I used it to join Employee, Pay, and 
# SocialSecurityMin tables to generate the retirement report.
# Two things I learned:
# Joining multiple tables to retrieve related data.
# Using conditional logic in SQL to determine if earnings meet the social security minimum.

import csv
import sqlite3

def createTablesTVM(connTVM):
    connTVM.execute("""
        CREATE TABLE IF NOT EXISTS Employee (
            EmployeeID INTEGER PRIMARY KEY,
            Name TEXT NOT NULL
        )
    """)

    connTVM.execute("""
        CREATE TABLE IF NOT EXISTS Pay (
            EmployeeID INTEGER NOT NULL,
            Year INTEGER NOT NULL,
            Earnings REAL NOT NULL,
            PRIMARY KEY (EmployeeID, Year),
            FOREIGN KEY (EmployeeID) REFERENCES Employee (EmployeeID)
        )
    """)

    connTVM.execute("""
        CREATE TABLE IF NOT EXISTS SocialSecurityMin (
            Year INTEGER PRIMARY KEY,
            Minimum REAL NOT NULL
        )
    """)

def importDataTVM(connTVM):
    # Primary keys and INSERT OR IGNORE prevent duplicate rows on later runs.
    with open("Employee.txt", "r", newline="") as fileEmployeeTVM:
        readerEmployeeTVM = csv.reader(fileEmployeeTVM)
        next(readerEmployeeTVM)

        for lRecordTVM in readerEmployeeTVM:
            iEmployeeIDTVM = int(lRecordTVM[0])
            sNameTVM = lRecordTVM[1]
            connTVM.execute(
                "INSERT OR IGNORE INTO Employee (EmployeeID, Name) VALUES (?, ?)",
                (iEmployeeIDTVM, sNameTVM)
            )

    with open("Pay.txt", "r", newline="") as filePayTVM:
        readerPayTVM = csv.reader(filePayTVM)
        next(readerPayTVM)

        for lRecordTVM in readerPayTVM:
            iEmployeeIDTVM = int(lRecordTVM[0])
            iYearTVM = int(lRecordTVM[1])
            fEarningsTVM = float(lRecordTVM[2])
            connTVM.execute(
                "INSERT OR IGNORE INTO Pay (EmployeeID, Year, Earnings) "
                "VALUES (?, ?, ?)",
                (iEmployeeIDTVM, iYearTVM, fEarningsTVM)
            )

    with open("SocialSecurityMinimum.txt", "r", newline="") as fileMinimumTVM:
        readerMinimumTVM = csv.reader(fileMinimumTVM)
        next(readerMinimumTVM)

        for lRecordTVM in readerMinimumTVM:
            iYearTVM = int(lRecordTVM[0])
            fMinimumTVM = float(lRecordTVM[1])
            connTVM.execute(
                "INSERT OR IGNORE INTO SocialSecurityMin (Year, Minimum) "
                "VALUES (?, ?)",
                (iYearTVM, fMinimumTVM)
            )

def reportResultsTVM(connTVM):
    lResultsTVM = connTVM.execute("""
        SELECT Employee.Name, Pay.Year, Pay.Earnings,
               SocialSecurityMin.Minimum,
               CASE
                   WHEN Pay.Earnings >= SocialSecurityMin.Minimum THEN 'Yes'
                   ELSE 'No'
               END
        FROM Employee
        INNER JOIN Pay
            ON Employee.EmployeeID = Pay.EmployeeID
        INNER JOIN SocialSecurityMin
            ON Pay.Year = SocialSecurityMin.Year
        ORDER BY Employee.Name, Pay.Year
    """)

    print(
        f"{'Employee Name':<22}"
        f"{'Year':>8}"
        f"{'Earnings':>16}"
        f"{'Minimum':>16}"
        f"{'Include':>9}"
    )

    for lRecordTVM in lResultsTVM:
        sNameTVM = lRecordTVM[0]
        iYearTVM = lRecordTVM[1]
        fEarningsTVM = lRecordTVM[2]
        fMinimumTVM = lRecordTVM[3]
        sIncludeTVM = lRecordTVM[4]

        print(
            f"{sNameTVM:<22}"
            f"{iYearTVM:>8}"
            f"{fEarningsTVM:>16,.2f}"
            f"{fMinimumTVM:>16,.2f}"
            f"{sIncludeTVM:>9}"
        )

def main():
    connTVM = sqlite3.connect("Retirement.db")
    connTVM.execute("PRAGMA foreign_keys = ON")

    try:
        createTablesTVM(connTVM)
        importDataTVM(connTVM)
        connTVM.commit()
        reportResultsTVM(connTVM)
    finally:
        connTVM.close()

main()
