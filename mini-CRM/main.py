import json

def load_users(filename):
    with open(filename, "r") as file:
        return json.load(file)

def active_user(users):
    """This function creates the list of active users"""
    users_list = []
    for item in users:
        if item["active"] == True:
            users_list.append(item["name"])
    return users_list

def count_activ_inactiv(users):
    """This function count the number of active and not active users"""
    count_active = 0
    count_inactive = 0
    for item in users:
        if item["active"] == True:
            count_active += 1
        else:
            count_inactive += 1
    return count_active, count_inactive

def user_id(users):
    """This feature find the user by ID and return the dict"""
    user_id_dict = {item["id"]: item["name"] for item in users}
    return user_id_dict

def deactivate_user(users):
    """This feature deactibe the user and return the dict"""
    for item in users:
        if item["active"] == True:
            item["active"] = False
    return users

def delete_user(users, user_id):
    """This feature removes the used by ID and return new list without deleted user"""
    new_users = []
    found = False
    for item in users:
        if item["id"] == user_id:
            found = True
        else:
            new_users.append(item)

    if not found:
        print("User with this ID was not found")

    return new_users

def build_id(users):
    """This feature creates a dict by ID in the form {1: {...}, 2: {...}}"""
    id_dict = {}
    for item in users:
        user_copy = item.copy()
        user_id = user_copy.pop("id")
        id_dict[user_id] = user_copy

    return id_dict

def generate_report(users):

   return {"List of active users is presented here": active_user(users),
        "Total amount of active and inactive users": count_activ_inactiv(users),
        }

def save_report(report, filename):
    with open(filename, "w") as file:
        json.dump(report, file, indent=4)

if __name__ == "__main__":

    users = load_users("users.json")

    report = generate_report(users)

    print("Report was generated successfully")

    save_report(report, "report_users.json")



