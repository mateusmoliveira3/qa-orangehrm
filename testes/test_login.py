from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

# inicia navegador
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
wait = WebDriverWait(driver, 10)

try:
    # acessa o site
    driver.get("https://opensource-demo.orangehrmlive.com/")

    # login
    wait.until(EC.presence_of_element_located((By.NAME, "username"))).send_keys("Admin")
    driver.find_element(By.NAME, "password").send_keys("admin123")
    driver.find_element(By.TAG_NAME, "button").click()

    # ✅ ASSERT 1 - valida login
    wait.until(EC.url_contains("dashboard"))
    assert "dashboard" in driver.current_url.lower(), "Falha no login!"
    print("Login realizado com sucesso!")

    # navega para PIM
    wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='PIM']"))).click()

    # clicar em Add Employee
    wait.until(EC.element_to_be_clickable((By.XPATH, "//a[text()='Add Employee']"))).click()

    # aguarda carregamento
    wait.until(EC.presence_of_element_located((By.NAME, "firstName")))

    # preencher dados
    first_name = "Mateus"
    middle_name = "Marques"
    last_name = "Oliveira"

    driver.find_element(By.NAME, "firstName").send_keys(first_name)
    driver.find_element(By.NAME, "middleName").send_keys(middle_name)
    driver.find_element(By.NAME, "lastName").send_keys(last_name)

    # limpar Employee ID
    emp_id = driver.find_element(By.XPATH, "//label[text()='Employee Id']/following::input[1]")
    emp_id.clear()

    # upload de foto
    foto_path = r"C:\qa-orangehrm\assets\download.jpg"
    driver.find_element(By.XPATH, "//input[@type='file']").send_keys(foto_path)

    # salvar (CORRIGIDO)
    wait.until(EC.invisibility_of_element_located(
        (By.XPATH, "//div[contains(@class,'oxd-form-loader')]")
    ))

    save_btn = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//button[normalize-space()='Save']")
    ))
    save_btn.click()

    # aguarda spinner sumir
    try:
        wait.until(EC.invisibility_of_element_located(
            (By.XPATH, "//div[contains(@class,'oxd-loading-spinner')]")
        ))
    except:
        pass

    # ✅ ASSERT 2 - valida cadastro com sucesso
    toast = wait.until(EC.visibility_of_element_located(
        (By.XPATH, "//div[contains(@class,'oxd-toast') and contains(.,'Successfully Saved')]")
    ))
    assert "Successfully Saved" in toast.text, "Falha ao cadastrar funcionário!"

    # valida redirecionamento
    wait.until(EC.url_contains("viewEmployee"))
    print("Funcionário cadastrado com sucesso!")

    # ir para Employee List
    wait.until(EC.element_to_be_clickable((By.XPATH, "//a[text()='Employee List']"))).click()

    # valida URL da lista
    wait.until(EC.url_contains("viewEmployeeList"))

    # buscar funcionário
    search_box = wait.until(EC.presence_of_element_located(
        (By.XPATH, "//input[@placeholder='Type for hints...']")
    ))

    full_name = f"{first_name} {last_name}"
    search_box.send_keys(full_name)

    # clicar em Search
    driver.find_element(By.XPATH, "//button[@type='submit']").click()

    # aguarda resultados
    wait.until(EC.presence_of_element_located((By.XPATH, "//div[@class='oxd-table-body']")))

    # valida se encontrou
    rows = driver.find_elements(By.XPATH, "//div[@class='oxd-table-body']/div")
    found = any(full_name in row.text for row in rows)

    # ✅ ASSERT 3
    assert found, "Funcionário não encontrado!"
    print("Funcionário encontrado na Employee List!")

finally:
    driver.quit()