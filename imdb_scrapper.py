from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time

# -------------------- Chrome Options --------------------
options = Options()
# HEADLESS OFF (important)
# options.add_argument("--headless")
options.add_argument("--start-maximized")
options.add_argument("--disable-blink-features=AutomationControlled")

# -------------------- Driver Setup --------------------
driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

wait = WebDriverWait(driver, 20)

# -------------------- IMDb URL --------------------
url = "https://www.imdb.com/chart/top/"
driver.get(url)

# -------------------- Consent Popup Handle --------------------
try:
    wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(text(),'Accept')]")
        )
    ).click()
except:
    pass

# -------------------- Page Load Wait --------------------
wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
time.sleep(5)

print("IMDb page loaded successfully")

# -------------------- Scraping --------------------
movies = []

movie_elements = driver.find_elements(
    By.XPATH, "//li[contains(@class,'ipc-metadata-list-summary-item')]"
)

for movie in movie_elements:
    try:
        title = movie.find_element(By.XPATH, ".//h3").text
        rating = movie.find_element(
            By.XPATH,
            ".//span[contains(@class,'ipc-rating-star')]"
        ).text

        movies.append({
            "Title": title,
            "Rating": rating
        })
    except:
        continue

# -------------------- Close Browser --------------------
driver.quit()

# -------------------- Save CSV & Excel --------------------
df = pd.DataFrame(movies)

df.to_csv("imdb_movies.csv", index=False)
df.to_excel("imdb_movies.xlsx", index=False)

print("✅ CSV & Excel files created successfully")