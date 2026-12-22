
from urllib.parse import urlencode

from selenium.webdriver import Chrome
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def web_search(q: str) -> str:
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--window-size=1920,1080")
    service = Service(r"D:\Pycharm\chromedriver\chromedriver.exe")
    chrome = Chrome(service=service, options=options)

    try:
        chrome.set_page_load_timeout(20)
        url = "https://www.bing.com/search?" + urlencode({"q": q})
        chrome.get(url)
        WebDriverWait(chrome, 20).until(
            EC.presence_of_all_elements_located(
                (By.CSS_SELECTOR, "#b_results li.b_algo h2 a")
            )
        )
        elements = chrome.find_elements(
            By.CSS_SELECTOR, "#b_results li.b_algo h2 a"
        )
        results = []
        for i, element in enumerate(elements[:10], 1):
            title = element.text
            link = element.get_attribute("href")
            if title:
                results.append(f"{i}. {title}\n链接：{link}")
        if results:
            return "\n\n".join(results)
        else:
            return "没有获取到搜索结果"
    except Exception as e:
        return f"搜索失败：{e}"
    finally:
        chrome.quit()
if __name__ == "__main__":
    result = web_search("人工智能的发展趋势")
    print(result)
