from lxml import html, etree
import httpx
import to_excel

sitemap_url = "https://www.verkada.com/en/legacy-sitemap.xml" # Sitemap URL


response = httpx.get(sitemap_url)
sitemap_content = response.text
root = etree.fromstring(sitemap_content.encode('utf-8'))

namespaces = {'ns': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
urls_sitemap = root.xpath('//ns:url/ns:loc/text()', namespaces=namespaces)
urls_sitemap.insert(0,"https://www.verkada.com/")
urls = {
    "URL" : urls_sitemap
}

# print(len(urls))
# to_excel.save_to_excel('sitemap.csv', ["https://www.verkada.com/"])
to_excel.save_to_excel('sitemap.csv', urls)