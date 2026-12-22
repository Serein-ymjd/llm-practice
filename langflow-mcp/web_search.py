
from urllib.parse import urlencode

from selenium.webdriver import Chrome
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def web_search(q: str) -> str:

    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )
    chrome = None

    chrome = Chrome(options=options)

    url = "https://www.baidu.com/s?" + urlencode({"wd": q})
    chrome.get(url)

    wait_by = (By.XPATH, '//h3[contains(@class,"t")]')

    WebDriverWait(chrome, 20).until(
        EC.presence_of_all_elements_located(wait_by)
    )

    # 5. 获取搜索结果
    elements = chrome.find_elements(*wait_by)

    search_text = "\n".join(
        [element.text for element in elements if element.text]
    )
    if chrome:
        chrome.quit()

    return search_text

if __name__ == "__main__":
    result = web_search("人工智能的发展趋势")
    print(result)
