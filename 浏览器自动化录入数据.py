from playwright.sync_api import sync_playwright
import time

p = sync_playwright().start()
# headless False显示界面
b = p.chromium.launch(headless=False)
page = b.new_page()
page.goto('https://www.bilibili.com')
page.fill('#nav-searchform > div.nav-search-content > input',' python')
page.locator('#nav-searchform > div.nav-search-btn > svg').click()

time.sleep(10)
b.close()