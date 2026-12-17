
class PatientRecord:
    def __init__(self, no, name, date, doctor):
        self.no = no
        self.name = name
        self.date = date
        self.doctor = doctor

    def display(self):
        print("Patient No:", self.no)
        print("Name:", self.name)
        print("Date:", self.date)
        print("Doctor:", self.doctor)
        print("------------------------")


class PatientManager:
    def add_patient(self):
        no = input("Enter Patient No: ")
        name = input("Enter Name: ")
        date = input("Enter Date: ")
        doctor = input("Enter Doctor Name: ")

        with open("patient.txt", "a") as f:
            f.write(f"{no},{name},{date},{doctor}\n")

        print("Patient added successfully!")

    def display_patient(self):
        try:
            with open("patient.txt", "r") as f:
                found = False

                for line in f:
                    data = line.strip().split(",")

                    if len(data) == 4:
                        patient = PatientRecord(data[0], data[1], data[2], data[3])
                        patient.display()
                        found = True

                if not found:
                    print("No patient records found!")

        except FileNotFoundError:
            print("No patient records found!")

    def search_patient(self):
        no = input("Enter Patient No to search: ")

        try:
            with open("patient.txt", "r") as f:
                for line in f:
                    data = line.strip().split(",")

                    if len(data) == 4 and data[0] == no:
                        patient = PatientRecord(data[0], data[1], data[2], data[3])
                        patient.display()
                        return

            print("Patient not found!")

        except FileNotFoundError:
            print("No patient records found!")


s = PatientManager()

while True:
    print("\n===== Hospital Patient Record System =====")
    print("1. Add Patient")
    print("2. Display Patients")
    print("3. Search Patient")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        s.add_patient()
    elif choice == "2":
        s.display_patient()
    elif choice == "3":
        s.search_patient()
    elif choice == "4":
        print("Thank you for using the system!")
        break
    else:
        print("Invalid choice! Please try again.")
