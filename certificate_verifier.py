from database import load_data


def verify_certificate_flow():
    print("\nVerify Certificate")

    certificate_id = input("Enter Certificate ID: ").upper()

    data = load_data()

    if certificate_id in data:
        print("\nCertificate Verified Successfully!")
        print("Student Name :", data[certificate_id]["name"])
        print("Course       :", data[certificate_id]["course"])
    else:
        print("\nCertificate Not Found!")