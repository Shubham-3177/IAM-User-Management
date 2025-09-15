
# IAM Automation Project

This is a **Python-based IAM Automation Project** using AWS Boto3 library.  
It allows you to manage IAM users with an interactive menu for Create, List, Attach Policy, Detach & Delete operations.

---

## **Features**

1. **Create User** – Add new IAM users programmatically.  
2. **List Users** – List all existing IAM users.  
3. **Attach Policy** – Attach AWS managed policies to a user.  
4. **Detach All Policies & Delete User** – Detach all attached policies and delete the user.  
5. **Interactive Menu** – Run all operations from a single script.

---

## **Prerequisites**

- Python 3.x  
- AWS CLI configured (`aws configure`)  
- Boto3 library installed:
```bash
pip install boto3
