from behave import given,when,then
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

@given("user is on the login page")
def step_impl(context):
    context.driver=webdriver.Chrome()
    context.driver.get("https://www.saucedemo.com/v1/")

@when("user enters valid username and  password")
def step_impl(context):
    context.driver.find_element(By.ID, "username")
    context.driver.find_element(By.ID, "password")

When("click on the login button")
def step_impl(context):
    context.driver.find_element(By.ID, "login-button")