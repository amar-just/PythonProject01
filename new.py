'''this is added by other person'''
from selenium.webdriver.common.by import By
from urllib3 import request

# name = "amar jujgar"
# v = ''
# result = ''
# for i in name.split():
#     for item in i:
#
#         v = item + v
#     v += result + " "
# print(v)

# v = ""
# result = ''
# for i in name.split():
#     for item in i:
#         result = item + result
#     v+= result + ' '
# print(result)
# amar = 0
# print(result.strip())

# a = [[23,43,5,423,3],[23,52,13,45,1],[44,76,2,896,2,3]]
# b = sorted(a,key=lambda a: a[2] ,reverse=True )
# print(b)

# ajay = 100



# print(list(filter(lambda item : item in ["a",'m','a','r'],a)))


# v = [(s, d) for s, d in enumerate(a)]
# print(v)

# b = set()
# for i in a:
#     if i not in b:
#         b.add(i)
# print(b)
c = set(a)
print(c)
day = 49
c = c.add(23)
c = c.add(40)
print(c)
print("Amar will be top level automation Engineer")

# c = set(a)
# print(c)
# day = 49
# c = c.add(23)
# c = c.add(40)
# print(c)
# print("Amar will be top level automation Engineer")

from selenium import webdriver
# url = 'https://www.sreenidhirajakrishnan.com/practice?fbclid=PAT01DUAUbZVRwZG9mAmV4dG4DYWVtAjEwAHNydGMGYXBwX2lkDzU2NzA2NzM0MzM1MjQyNwABpyYX9HC1_q3-OzTSTWPMABaXS0KWlK-YH5PXfK2P5WnuIoPwi0adDuKj4GZT_aem_m_P3q1VrvaIqzIstHRpUMQ#section-6'
# driver = webdriver.Chrome(url)
# disappear_btn_xpath = driver.find_element(By.XPATH, '//*[@id= "disappear-btn" and contains(text(),"Click to make me disappear")]' )
#
# if disappear_btn_xpath.is_displayed():
#     disappear_btn_xpath.click()
#     if not disappear_btn_xpath.is_displayed():
#         print("button is clicked and not displayed to screen")

# import requests
# driver = webdriver.Chrome()
# driver.get("https://seleniumbase.io/demo_page")
# links = driver.find_elements(By.TAG_NAME, "a")
# for item in links:
#     href = item.get_attribute("href")
#     response_status = requests.get(href)
#     if response_status.status_code >= 200:
#         print("this is an broken link")


a = 'aisbdfinnsdfjnsmar'
for i in a:
    # if a.count(i) <=1:
    #     print(i)
    print(i +" : ",a.count(i))