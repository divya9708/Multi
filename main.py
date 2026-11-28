
# Hospital Billing and Patient Classification System

CONSULTATION_CHARGE = 500
DIAGNOSTIC_CHARGE = 1000


def calculate_bill(consultation, diagnostic, treatment):
    total = consultation + diagnostic + treatment
    return total


def calculate_concession(total, age, income):
    concession = 0

    if age >= 60:
        concession = concession + 10

    if income <= 150000:
        concession = concession + 15

    if concession > 25:
        concession = 25

    discount = total * concession / 100
    return discount


def classify_patient(final_bill, amount_paid):

    if amount_paid < 0:
        return "Invalid Payment"

    if amount_paid > final_bill:
        return "Invalid Payment"

    if amount_paid == 0:
        return "Unpaid"

    elif amount_paid == final_bill:
        return "Paid"

    else:
        return "Partially Paid"


def main():

    print("HOSPITAL BILLING SYSTEM")

    name = input("Enter patient name: ")
    patient_id = input("Enter patient ID: ")

    age = int(input("Enter patient age: "))
    income = float(input("Enter annual family income: "))

    print("\nEnter hospital charges")

    consultation = float(input(
        "Consultation charge (500): "
    ))

    diagnostic = float(input(
        "Diagnostic charge (1000): "
    ))

    treatment = float(input(
        "Treatment charge: "
    ))

    if age < 0 or income < 0:
        print("Invalid patient details.")
        return

    if consultation < 0 or diagnostic < 0 or treatment < 0:
        print("Invalid billing amount.")
        return

    total = calculate_bill(
        consultation,
        diagnostic,
        treatment
    )

    discount = calculate_concession(
        total,
        age,
        income
    )

    final_bill = total - discount

    print("\nTotal Bill:", total)
    print("Concession:", discount)
    print("Final Bill:", final_bill)

    amount_paid = float(input(
        "\nEnter amount paid by patient: "
    ))

    status = classify_patient(
        final_bill,
        amount_paid
    )

    print("\n===== PATIENT BILL DETAILS =====")

    print("Patient Name:", name)
    print("Patient ID:", patient_id)
    print("Total Bill:", total)
    print("Concession:", discount)
    print("Final Payable Amount:", final_bill)
    print("Amount Paid:", amount_paid)

    if status == "Invalid Payment":
        print("Payment Status:", status)
    else:
        balance = final_bill - amount_paid
        print("Payment Status:", status)
        print("Remaining Balance:", balance)


if __name__ == "__main__":
    main()
