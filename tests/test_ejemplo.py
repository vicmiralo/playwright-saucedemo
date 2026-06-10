from playwright.sync_api import Page, expect


def test_login_correcto(page: Page):
    
    ###############Ir a la pagina que vamos a testear###################
    page.goto("https://www.saucedemo.com/")
    
    ###############Verificaciones antes del login###################
    # Verificar que el campo está vacío antes de escribir
    expect(page.get_by_placeholder("Username")).to_be_empty()
    # Verificar que el campo está visible
    expect(page.get_by_placeholder("Username")).to_be_visible()
    # Verificar que el campo está habilitado
    expect(page.get_by_placeholder("Username")).to_be_enabled()
    
    ###############Acciones de login###################
    page.locator("[data-test=\"username\"]").click()
    page.get_by_placeholder("Username").fill("standard_user")
    page.locator("[data-test=\"password\"]").click()
    page.get_by_placeholder("Password").fill("secret_sauce")
    
    
    ###############Verificaciones durante el login###################
    # Verificar que el campo tiene el valor correcto después del fill
    expect(page.get_by_placeholder("Username")).to_have_value("standard_user")
    
    ###############Accion para logearse###################
    page.locator("[data-test=\"login-button\"]").click()
    
    ###############Verificaciones despues del login################### 
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(page).to_have_title("Swag Labs")
    expect(page.get_by_text("Products")).to_be_visible()
    expect(page.locator("#header_container")).to_be_visible()




def test_login_incorrecto(page: Page):
    
    ###############Ir a la pagina que vamos a testear###################
    page.goto("https://www.saucedemo.com/")
    
    ###############Verificaciones antes del login###################
    # Verificar que el campo está vacío antes de escribir
    expect(page.get_by_placeholder("Username")).to_be_empty()
    # Verificar que el campo está visible
    expect(page.get_by_placeholder("Username")).to_be_visible()
    # Verificar que el campo está habilitado
    expect(page.get_by_placeholder("Username")).to_be_enabled()
    
    ###############Acciones de login###################
    page.locator("[data-test=\"username\"]").click()
    page.get_by_placeholder("Username").fill("Pepe")
    page.locator("[data-test=\"password\"]").click()
    page.get_by_placeholder("Password").fill("Manolo")
    
    ###############Accion para logearse###################
    page.locator("[data-test=\"login-button\"]").click()
    
    ###############Verificaciones despues del login################### 
    expect(page).to_have_url("https://www.saucedemo.com/")
    expect(page.locator("[data-test='error-button']")).to_be_visible()
