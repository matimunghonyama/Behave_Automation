import time
from behave import given, when, then
from playwright.sync_api import sync_playwright


@given('I am logged into OrangeHRM as "{user}"')
def step_impl(context, user):
    context.p = sync_playwright().start()
    context.browser = context.p.chromium.launch(headless=False)
    context.page = context.browser.new_page()
    
    print("Navigating to login page...")
    context.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    context.page.get_by_placeholder("Username").fill(user)
    context.page.get_by_placeholder("Password").fill("admin123")
    context.page.get_by_role("button", name="Login").click()
    
    context.page.wait_for_selector(".oxd-topbar-header-title", timeout=10000)
    context.page.screenshot(path="behave_01_login.png")


@when('I create a new employee named "{first}" "{last}"')
def step_impl(context, first, last):
    context.page.get_by_role("link", name="PIM").click()
    context.page.get_by_role("button", name="Add").click()
    

    timestamp = str(int(time.time()))[-6:] 
    unique_last = f"{last}_{timestamp}"
    context.full_name = f"{first} {unique_last}"
    
    context.page.get_by_placeholder("First Name").fill(first)
    context.page.get_by_placeholder("Last Name").fill(unique_last)



    emp_id_field = context.page.locator(".orangehrm-employee-form").get_by_role("textbox").nth(4)
    emp_id_field.click()
    context.page.keyboard.press("Control+A")
    context.page.keyboard.press("Backspace")
    emp_id_field.fill(timestamp)
    
    print(f"Creating Employee with ID: {timestamp}")
    
    
    context.page.locator("button[type='submit']").first.click()
    
    
    context.page.wait_for_url("**/viewPersonalDetails/**", timeout=20000)
    context.page.wait_for_selector(".orangehrm-edit-employee-name", timeout=10000)
    context.page.screenshot(path="behave_02_employee_created.png")


@when('I assign "{leave_type}" leave from "{start}" to "{end}"')
def step_impl(context, leave_type, start, end):
    context.page.get_by_role("link", name="Leave").click()
    context.page.get_by_role("link", name="Assign Leave").click()
    
    
    emp_input = context.page.get_by_placeholder("Type for hints...")
    emp_input.fill(context.full_name.split()[0])
    context.page.wait_for_selector(".oxd-autocomplete-dropdown", timeout=10000)
    context.page.get_by_role("option", name=context.full_name).first.click()
    
    
    context.page.locator(".oxd-select-text").first.click()
    context.page.get_by_role("option", name=leave_type).first.click()
    
    
    from_f = context.page.locator("input[placeholder='yyyy-dd-mm']").first
    to_f = context.page.locator("input[placeholder='yyyy-dd-mm']").last
    
    for field, val in [(from_f, start), (to_f, end)]:
        field.click()
        context.page.keyboard.press("Control+A")
        context.page.keyboard.press("Backspace")
        field.fill(val)
        context.page.keyboard.press("Enter")

    context.page.get_by_role("button", name="Assign").click()
    
    try:
        ok_btn = context.page.get_by_role("button", name="Ok")
        if ok_btn.is_visible(timeout=3000):
            ok_btn.click()
    except:
        pass


@then('the leave should be successfully assigned')
def step_impl(context):
    context.page.wait_for_selector(".oxd-toast--success", timeout=10000)
    context.page.screenshot(path="behave_03_leave_assigned.png")
    print("Automation Finished Successfully.")
    
    
    context.browser.close()
    context.p.stop()