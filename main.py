# Hospital Management System (Lite Edition)
# Step 1: Create lists for patients and bills

patients = [] 
bills = []

# Step 2: Create a dictionary for health issues mapping to respective doctors

doctors = {
  "fever": "Dr. Hamza (General Physician)",
  "cold": "Dr. Baber (General Physician)", 
  "heart": "Dr. Jhon (Cardiologist)",
  "bones": "Dr. Abdullah (Orthopedic)",
  "skin": "Dr. Aminah (Dermatologist)",
  "eye": "Dr. Khuram (Ophthalmologist)"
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
    if not patients:  
      print("\n📭 No patients registered yet.\n")
    else:
      print("\n🧾 List of Registered Patients:")
      for p in patients:  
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
        if p[0].lower() == name.lower(): 
            found = True
            print("\nAvailable Services:")
            for s, price in services.items():
                print(f"- {s}: £{price}")

            selected = [] 
            total = 0      

            while True:  
                service_the_patient_wants = input("Enter service name to add (or type 'done' to finish): ")
                if service_the_patient_wants.lower() == 'done':
                    break
                else:
                    # Find matching service (case-insensitive)
                    matching_service = None
                    for service_name in services:
                        if service_name.lower() == service_the_patient_wants.lower():
                            matching_service = service_name
                            break
                    
                    if matching_service:
                        selected.append(matching_service)
                        total += services[matching_service]
                        print(f"Added {matching_service} - £{services[matching_service]}")
                    else:
                        print("Invalid service. Please try again.")

            
            bill = (name, selected, total)
            bills.append(bill)

            print(f"\n Bill for {name}:")
            print("Services:", ", ".join(selected))
            print("Total: £", total)
            print()

    if not found:
        print("\n Patient not found.\n")

  elif choice == "5":
    if not patients:
      print("\n📭 No patients registered yet.\n")
    else:
      symptoms_set = set()  

      for p in patients:
        symptoms_set.add(p[2].lower())  
      
      print("\n📋 Unique Symptoms Registered:")
      for s in symptoms_set:
        print("-", s.capitalize())  
      print()
  
  elif choice == "6":
    print("\n Thanks for using our Hospital System.\n")
    break 
  else:
      print("\n Invalid choice. Please enter a number between 1-6.\n")











