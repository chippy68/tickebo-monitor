
import asyncio
from playwright.async_api import async_playwright

URL = "https://ticket.tickebo.jp/show/event.html?info=16646"

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(
            locale="ja-JP",
            user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
        )

        try:
            await page.goto(URL, wait_until="domcontentloaded", timeout=60000)
            await page.wait_for_timeout(10000)

            text = await page.locator("body").inner_text()

            print("ページ取得成功")
            print("出品待ち:", "出品待ち" in text)
            print("出品中:", "出品中" in text)
            print("出品なし:", "出品なし" in text)

            for word in ["出品待ち", "出品中", "出品なし"]:
                pos = text.find(word)
                if pos >= 0:
                    print(f"{word} 周辺:", text[max(0, pos-100):pos+150])

        except Exception as e:
            print("取得エラー:", str(e))
        finally:
            await browser.close()

asyncio.run(main())
