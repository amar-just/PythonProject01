
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
url = "https://www.sreenidhirajakrishnan.com/practice?fbclid=PAT01DUAUbZVRwZG9mAmV4dG4DYWVtAjEwAHNydGMGYXBwX2lkDzU2NzA2NzM0MzM1MjQyNwABpyYX9HC1_q3-OzTSTWPMABaXS0KWlK-YH5PXfK2P5WnuIoPwi0adDuKj4GZT_aem_m_P3q1VrvaIqzIstHRpUMQ#section-6"


driver.get(url)
print(driver.title)

element = driver.find_element(By.XPATH, '//*[@class = "text-xl font-semibold" and contains(text(), "Dropdown")]')
# element.location_once_scrolled_into_view
driver.execute_script("arguments[0].scrollIntoView({behaviour : 'smooth', block : 'center'})", element)

# driver.execute_script("arguments[0].scrollIntoView({ behavior: 'smooth', block: 'center' });", element)

