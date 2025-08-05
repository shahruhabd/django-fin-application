from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementClickInterceptedException
from fins.models import FinancialOrganization
import time

import chromedriver_autoinstaller
chromedriver_autoinstaller.install()

def parse_banks_from_govkz():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)

    url = "https://www.gov.kz/memleket/entities/ardfm/financial-organizations/24?lang=ru"
    driver.get(url)

    WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located((By.CLASS_NAME, "collapse"))
    )

    time.sleep(2)
    collapses = driver.find_elements(By.CLASS_NAME, "collapse")

    print(f"Найдено организаций: {len(collapses)}")

    for index, collapse in enumerate(collapses):
        try:
            header = collapse.find_element(By.CLASS_NAME, "collapse__header")

            # Скроллим до заголовка и кликаем через JS
            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", header)
            time.sleep(0.3)
            driver.execute_script("arguments[0].click();", header)

            # ждём, пока раскроется
            WebDriverWait(collapse, 5).until(
                lambda d: collapse.find_element(By.CLASS_NAME, "collapse__content").is_displayed()
            )

            name = collapse.find_element(By.CLASS_NAME, "col-11").text.strip()
            bin_code = collapse.find_element(By.XPATH, ".//*[contains(text(),'БИН')]/../../div[2]").text.strip()
            address = collapse.find_element(By.XPATH, ".//*[contains(text(),'Адрес')]/../../div[2]").text.strip()
            phone_number = collapse.find_element(By.XPATH, ".//*[contains(text(),'Телефон')]/../../div[2]").text.strip()
            website = collapse.find_element(By.XPATH, ".//*[contains(text(),'Web-сайт')]/../../div[2]").text.strip()
            email = collapse.find_element(By.XPATH, ".//*[contains(text(),'E-mail')]/../../div[2]").text.strip()

            print(f"Парсим: {name} / БИН: {bin_code}")

            FinancialOrganization.objects.update_or_create(
                bin=bin_code,
                defaults={
                    "title": name,
                    "address": address,
                    "phone_number": phone_number,
                    "website": website,
                    "email": email,
                    "org_type": "bank",
                }
            )

        except ElementClickInterceptedException:
            print(f"❌ Элемент #{index + 1} не кликается — пропускаем.")
            continue
        except Exception as e:
            print(f"❌ Ошибка на элементе #{index + 1}:", e)
            continue

    driver.quit()
