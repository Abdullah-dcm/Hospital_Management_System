# Hospital Management System (Lite Edition)
# Step 1: Create lists for patients and bills

patients = [] 
bills = []

# Step 2: Create a dictionary for health issues mapping to respective doctors

doctors = {
  "fever": "Dr. Arif (General Physician)",
  "cold": "Dr. Baber (General Physician)", 
  "heart": "Dr. Malik (Cardiologist)",
  "bones": "Dr. Hira (Orthopedic)",
  "skin": "Dr. Zara (Dermatologist)",
  "eye": "Dr. Kamal (Ophthalmologist)"
}

# Step 3: Create a dictionary for services and respective cost

services = {
  "Checkup": 100,
  "X-Ray": 200,
  "Lab Test": 300,
  "Injection": 50,
  "ECG": 1000
}
# Print welcome message

print("\n Welcome to  Hospital Management System!\n")
  
# Step 5: Create main loop for program
# Give options to:
# - register new patient
# - view patients
# - search patient by doctor or symptoms
# - generate bill for patient
# - show unique symptoms
  
while True:
  print("Select an option:")
  print("1. Register New Patient")
  print("2. View All Patients") 
  print("3. Search Patient by Doctor or Symptom")
  print("4. Generate Bill for a Patient")
  print("5. Show Unique Symptoms")
  print("6. Exit")

  choice = input("Enter your choice (1-6): ")

  if choice == "1":
    name = input("Enter patient name: ")
    age = input("Enter age: ")
    symptom = input("Enter main symptom/disease: ").lower()
    assigned_doctor = doctors.get(symptom, "Dr. Sana (General Consultant)")
    patient = (name, age, symptom, assigned_doctor)
    patients.append(patient)

  elif choice == "2":
    if not patients:  # Check if list is empty
      print("\n📭 No patients registered yet.\n")
    else:
      print("\n🧾 List of Registered Patients:")
      for p in patients:  # Loop through each patient
        print(f"Name of patient: {p[0]} | Age of patient: {p[1]} | Symptom of patient: {p[2]} | Doctor assigned to patient: {p[3]}")
    print()


  elif choice == "3":
    key = input("Enter doctor name or symptom to search: ").lower()
    found = False  
    print("\n🔍 Search Results:")

    for p in patients:
        if key in p[2].lower() or key in p[3].lower():
            print(f"Name of patient: {p[0]} | Age of patient: {p[1]} | Symptom of patient: {p[2]} | Doctor assigned to patient: {p[3]}")
            found = True

    if not found:
        print("No matching patients found.")
    print()
  elif choice == "4":
    name = input("Enter patient name for billing: ")
    found = False

    for p in patients:
        if p[0].lower() == name.lower():  # Find the patient
            found = True
            print("\nAvailable Services:")
            for s, price in services.items():
                print(f"- {s}: Rs.{price}")

            selected = []  # Shopping cart for services
            total = 0      # Running total

            while True:  # Keep adding services until done
                s = input("Enter service name to add (or type 'done' to finish): ")
                if s.lower() == 'done':
                    break
                elif s in services:
                    selected.append(s)
                    total += services[s]  # Add to total
                else:
                    print("Invalid service. Please try again.")

            # Create and save the bill
            bill = (name, selected, total)
            bills.append(bill)

            print(f"\n💰 Bill for {name}:")
            print("Services:", ", ".join(selected))
            print("Total: Rs.", total)
            print()

    if not found:
        print("\n❌ Patient not found.\n")


