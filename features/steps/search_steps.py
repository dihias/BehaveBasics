from time import sleep
from behave import *
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By


@given(u'I navigate to google.com')
def step_impl(context):
    print(u'Given I navigate to google.com')
    context.driver.get("http://google.com")

@when(u'I Validate the page title')
def step_impl(context):
    title = context.driver.title
    print("Title: is : " + title)
    assert "Googles" in title


@then(u'I enter the text as "{searchText}"')
def step_impl(context,searchText):
    context.driver.find_element(By.NAME, "q").send_keys(searchText)
    sleep(3)


@then(u'I click the search button')
def step_impl(context):
    #context.driver.find_element(By.XPATH,"//div[@class ='lJ9FBc'] // input[@ name='btnK']").click()
    context.driver.find_element(By.NAME, "q").send_keys(Keys.ENTER)
    sleep(3)