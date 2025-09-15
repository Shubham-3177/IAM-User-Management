
import boto3

# IAM client
iam = boto3.client('iam')

# 1. Create User
def create_user(username):
    try:
        iam.create_user(UserName=username)
        print(f"User '{username}' created successfully.")
    except Exception as e:
        print(f"Error: {e}")

# 2. List Users
def list_users():
    try:
        response = iam.list_users()
        print("IAM Users:")
        for user in response['Users']:
            print(user['UserName'])
    except Exception as e:
        print(f"Error: {e}")

# 3. Attach Policy
def attach_policy(username, policy_arn):
    try:
        iam.attach_user_policy(UserName=username, PolicyArn=policy_arn)
        print(f"Policy attached to '{username}' successfully.")
    except Exception as e:
        print(f"Error: {e}")

# 4. Detach All Policies & Delete User
def detach_and_delete_user(username):
    try:
        # Get all attached policies
        response = iam.list_attached_user_policies(UserName=username)
        policies = response['AttachedPolicies']

        # Detach each policy
        for policy in policies:
            iam.detach_user_policy(UserName=username, PolicyArn=policy['PolicyArn'])
            print(f"Policy '{policy['PolicyName']}' detached from '{username}' successfully.")

        # Delete user
        iam.delete_user(UserName=username)
        print(f"User '{username}' deleted successfully.")
        
    except Exception as e:
        print(f"Error: {e}")

# Main Menu
def main():
    while True:
        print("\n---- IAM Automation Menu ----")
        print("1. Create User")
        print("2. List Users")
        print("3. Attach Policy")
        print("4. Detach All Policies & Delete User")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            username = input("Enter username to create: ")
            create_user(username)
        elif choice == '2':
            list_users()
        elif choice == '3':
            username = input("Enter username to attach policy: ")
            policy_arn = input("Enter policy ARN: ")
            attach_policy(username, policy_arn)
        elif choice == '4':
            username = input("Enter username to detach all policies & delete: ")
            detach_and_delete_user(username)
        elif choice == '5':
            print("Exiting...")
            break
        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()
