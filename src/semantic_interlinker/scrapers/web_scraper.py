"""Web scraping functionality using Scrapy."""

import logging
import scrapy
import scrapydo
from bs4 import BeautifulSoup
from urllib.parse import urlparse
from typing import List, Dict, Set
from ..models.page import Page


logger = logging.getLogger(__name__)

scrapydo.setup()


class WebSpider(scrapy.Spider):
    """Scrapy spider for extracting page content and links."""

    name = 'web_spider'

    custom_settings = {
        'CONCURRENT_REQUESTS': 100,
        'CONCURRENT_REQUESTS_PER_DOMAIN': 10,
        'DEPTH_LIMIT': 1,
        'DNSCACHE_ENABLED': True,
        'ROBOTSTXT_OBEY': False,
        'LOG_LEVEL': 'WARNING',
        'USER_AGENT': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/108.0.0.0 Safari/537.36'
    }

    def parse(self, response):
        """
        Parse response and extract page data.

        Args:
            response: Scrapy response object

        Yields:
            Dictionary with page data
        """
        page_url = response.meta.get('url', response.url)
        logger.debug(f"Parsing URL: {page_url}")

        html_page = response.text
        soup = BeautifulSoup(html_page, 'lxml')

        # Extract text content
        text = soup.get_text()
        word_count = len(text.split())

        # Extract title
        title = response.xpath("//title/text()").get()

        # Extract links
        internal_links, external_links = self._extract_links(response)

        return {
            "url": page_url,
            "title": title,
            "content": text,
            "word_count": word_count,
            "internal_links": internal_links,
            "external_links": external_links
        }

    def _extract_links(self, response) -> tuple[Set[str], List[str]]:
        """
        Extract internal and external links from the page.

        Args:
            response: Scrapy response object

        Returns:
            Tuple of (internal_links, external_links)
        """
        response_url = response.url
        root_domain = urlparse(response_url).hostname

        internal_links = set()
        external_links = []

        # Try to find links in common content areas
        link_selectors = [
            'div.entry-content a[href]',
            'article a[href]',
            'main a[href]',
            'a[href]'
        ]

        links = []
        for selector in link_selectors:
            links = response.css(selector)
            if links:
                break

        for link in links:
            try:
                href = link.attrib.get('href', '')
                if not href or href.startswith('#') or href == response_url:
                    continue

                # Parse the href
                parsed = urlparse(href)
                href_domain = parsed.hostname

                if href_domain == root_domain:
                    internal_links.add(href)
                elif href_domain:  # Only add if it has a domain
                    external_links.append(href)
            except Exception as e:
                logger.debug(f"Error parsing link: {e}")
                continue

        return internal_links, external_links


class WebScraper:
    """High-level web scraper interface."""

    def __init__(self, concurrent_requests: int = 100, timeout: int = 30):
        """
        Initialize web scraper.

        Args:
            concurrent_requests: Number of concurrent requests
            timeout: Request timeout in seconds
        """
        self.concurrent_requests = concurrent_requests
        self.timeout = timeout

    def scrape(self, urls: List[str]) -> List[Page]:
        """
        Scrape multiple URLs and return Page objects.

        Args:
            urls: List of URLs to scrape

        Returns:
            List of Page objects
        """
        logger.info(f"Scraping {len(urls)} URLs")

        custom_settings = {
            'CONCURRENT_REQUESTS': self.concurrent_requests,
            'DOWNLOAD_TIMEOUT': self.timeout,
        }

        try:
            items = scrapydo.run_spider(
                WebSpider,
                settings=custom_settings,
                capture_items=True,
                start_urls=urls
            )

            pages = [Page.from_dict(item) for item in items]
            logger.info(f"Successfully scraped {len(pages)} pages")

            return pages

        except Exception as e:
            logger.error(f"Error during scraping: {e}")
            raise


def scrape_urls(urls: List[str], config: dict = None) -> List[Page]:
    """
    Convenience function to scrape URLs.

    Args:
        urls: List of URLs to scrape
        config: Optional configuration dictionary

    Returns:
        List of Page objects
    """
    config = config or {}
    scraper = WebScraper(
        concurrent_requests=config.get('concurrent_requests', 100),
        timeout=config.get('timeout', 30)
    )
    return scraper.scrape(urls)
