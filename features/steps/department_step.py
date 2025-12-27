from behave.api.pending_step import StepNotImplementedError
from behave import *

@given(u'a set of specific users')
def step_impl(context):
    context.users = [] #initialize an empty list users inside the context object
    #this list will be used to store each user as a dictionary

    for row in context.table: # reports the datatable defined in the feature file
        user = {
            "name": row["name"],
            "department": row["department"]
        }

        #finally we wil add / append the user to the list
        context.users.append(user)
        #print the user info
        print(f"Name : {user['name']}, Department : {user['department']}")


@when(u'we count the number of people in each department')
def step_impl(context):
    #Initialize the count dict : this will store how many people are in each department using the department name
    context.department_count = {}
    #loop through the users
    for user in context.users: #context.users is assumed to be a list of dict like:
        dept = user["department"] #extracts the department name for the current user
        context.department_count[dept] = context.department_count.get(dept,0) + 1
        #looks up the current count for that department, if it doesn't exist -> return 0 , if it exists it implement that dept count by 1
        print("\n Department Count : ")
        for dept, count in context.department_count.items():#return all key value pairs from the dic
            print(f"{dept} : {count}")




@then(u'we will find two people in "QA"')
def step_impl(context):
    count = context.department_count.get("QA",0)
    print(f"\n Verifying Count for QA : {count}")
    assert count == 2, \
        f'Expected two people in "QA", but found {count}'


@then(u'we will find one person in "DEV"')
def step_impl(context):
    count = context.department_count.get("DEV", 0)
    print(f"\n Verifying Count for DEV : {count}")
    assert count == 1, \
        f'Expected one person in "DEV", but found {count}'

