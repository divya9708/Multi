# Laboratory Chemical Inventory Validation

## Python Activity Based Learning – Case Study 04

### Student Details

- **Name:** [Enter Your Name]
- **Roll Number:** [Enter Your Roll Number]
- **Branch:** [Enter Your Branch]
- **Section:** [Enter Your Section]
- **Subject:** Python Programming

---

## 1. Problem Statement

Laboratories maintain inventories of different chemicals that must be stored according to specified storage categories and quantity restrictions.

Maintaining and validating chemical inventory records manually can be difficult and may lead to storage errors.

The aim of this project is to develop a Python program that analyses hypothetical chemical inventory records using storage categories, maximum permitted quantities, and compatibility restrictions. The program identifies invalid quantities, exceeded category limits, and incompatible combinations of chemicals stored in the same location.

## 2. Objectives

1. To develop a laboratory inventory validation system using Python.
2. To accept multiple chemical inventory records.
3. To classify chemicals into predefined storage categories.
4. To verify maximum permitted quantities.
5. To calculate combined quantities for each category and storage location.
6. To identify incompatible chemical category combinations.
7. To generate a validation report.
8. To flag invalid inventory records for review.

## 3. Assumptions

The following rules are hypothetical and are used only for academic programming purposes.

### Storage Categories and Maximum Quantities

| Storage Category | Maximum Quantity |
|---|---:|
| Flammable | 50 litres |
| Acid | 20 litres |
| Base | 20 litres |
| Oxidizer | 10 litres |
| General | 100 litres |

### Compatibility Restrictions

The following category combinations are considered incompatible in this example:

| Category 1 | Category 2 |
|---|---|
| Flammable | Oxidizer |
| Acid | Base |
| Acid | Oxidizer |

### Other Assumptions

1. Each inventory record contains a chemical name, category, quantity, and storage location.
2. Quantity must be greater than zero.
3. Maximum quantity is checked for each category at each storage location.
4. Compatibility is checked between categories stored at the same location.
5. All quantities are entered in litres.
6. These rules are illustrative, not actual chemical storage or safety standards.

## 4. Algorithm

1. Start the program.
2. Initialize maximum quantity limits.
3. Define incompatible category combinations.
4. Read the number of inventory records.
5. For each record:
   - Read chemical name.
   - Read storage category.
   - Read quantity.
   - Read storage location.
   - Store the information in a list.
6. Check whether individual quantities are valid.
7. Calculate the combined quantity for each category at each location.
8. Compare the combined quantity with the maximum permitted quantity.
9. Check compatibility between chemicals stored at the same location.
10. Display all validation errors.
11. Generate the final inventory report.
12. Stop the program.

## 5. Pseudocode

```text
START

DEFINE maximum quantity limits

DEFINE incompatible category pairs

READ number of inventory records

FOR each record:

    READ chemical name
    READ storage category
    READ quantity
    READ storage location

    STORE inventory record

END FOR

FOR each inventory record:

    IF quantity <= 0:
        DISPLAY invalid quantity

    ELSE IF quantity > category limit:
        DISPLAY individual quantity exceeded

    ELSE:
        DISPLAY quantity within limit

END FOR

FOR each unique category and location:

    CALCULATE combined quantity

    IF combined quantity > maximum limit:
        DISPLAY category limit exceeded

END FOR

FOR each pair of inventory records:

    IF storage locations are equal:

        IF categories are incompatible:
            DISPLAY compatibility violation

END FOR

DISPLAY final inventory report

STOP
```

## 6. Flowchart

```text
              START
                |
                v
       Initialize Storage Rules
                |
                v
       Enter Number of Records
                |
                v
       Enter Chemical Details
                |
                v
       Store Inventory Records
                |
                v
       Validate Individual Quantity
                |
                v
       Calculate Combined Quantity
                |
                v
       Check Maximum Category Limit
                |
                v
       Check Chemical Compatibility
                |
                v
       Are Violations Detected?
           /          \
         Yes           No
          |             |
          v             v
     Flag Errors    Mark Valid
          |             |
          +------+------+
                 |
                 v
       Generate Final Report
                 |
                 v
                STOP
```

## 7. Python Source Code

The complete Python source code is available in:

`chemical_inventory.py`

## 8. Test Cases

| Test | Category | Quantity | Location | Expected Result |
|---|---|---:|---|---|
| 1 | Flammable | 30 L | A1 | Valid |
| 2 | Acid | 25 L | A2 | Individual limit exceeded |
| 3 | Base | 10 L | A3 | Valid |
| 4 | Oxidizer | 12 L | A4 | Individual limit exceeded |
| 5 | Flammable | 30 L | A5 | Valid individually |
| 6 | Oxidizer | 5 L | A5 | Compatibility violation |
| 7 | Acid | 12 L | A6 | Valid individually |
| 8 | Base | 10 L | A6 | Compatibility violation |
| 9 | General | -5 L | A7 | Invalid quantity |

### Combined Quantity Test

| Category | Location | Record Quantities | Combined Quantity | Expected Result |
|---|---|---|---:|---|
| Flammable | B1 | 30 L + 25 L | 55 L | Limit exceeded |
| Acid | B2 | 10 L + 5 L | 15 L | Within limit |
| General | B3 | 40 L + 30 L | 70 L | Within limit |

## 9. Sample Output

```text
LABORATORY CHEMICAL INVENTORY VALIDATION

Enter number of inventory records: 4

Enter details for Record 1
Enter chemical name: Chemical A
Enter category choice: 1
Enter quantity in litres: 30
Enter storage location: A1

Enter details for Record 2
Enter chemical name: Chemical B
Enter category choice: 4
Enter quantity in litres: 5
Enter storage location: A1

Enter details for Record 3
Enter chemical name: Chemical C
Enter category choice: 2
Enter quantity in litres: 25
Enter storage location: A2

Enter details for Record 4
Enter chemical name: Chemical D
Enter category choice: 3
Enter quantity in litres: 10
Enter storage location: A3

========== QUANTITY VALIDATION ==========

Chemical A: Quantity within limit
Chemical B: Quantity within limit
Chemical C: Maximum quantity exceeded
Chemical D: Quantity within limit

========== CATEGORY LIMIT VALIDATION ==========

Flammable at A1 | Total: 30.0 | Within limit
Oxidizer at A1 | Total: 5.0 | Within limit
Acid at A2 | Total: 25.0 | Within limit
Base at A3 | Total: 10.0 | Within limit

========== COMPATIBILITY VALIDATION ==========

INCOMPATIBLE: Chemical A and Chemical B at A1

========== FINAL INVENTORY REPORT ==========

Total Inventory Records: 4

Invalid Individual Records:
Chemical C - Acid

Inventory validation completed.
Please review all flagged records before approving inventory.
```

## 10. Conclusion

The Laboratory Chemical Inventory Validation program was successfully developed using Python. It accepts multiple inventory records, validates individual quantities, checks combined category limits, and identifies incompatible category combinations within the same storage location.

The program generates a report highlighting invalid records and storage violations.

This project demonstrates the practical application of Python concepts such as variables, conditional statements, loops, lists, dictionaries, functions, and comparison operators.

It helps demonstrate how programming can be used to automate inventory validation and identify records that require further review.

---

**End of Case Study 04**
