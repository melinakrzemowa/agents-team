"""
Browser testing tools using Playwright for automated web testing
"""

import os
import asyncio
from typing import Optional, Dict, Any
from pathlib import Path
from crewai.tools import tool
from playwright.sync_api import sync_playwright, Browser, Page
from dotenv import load_dotenv

load_dotenv()


class BrowserTestingTools:
    """Tools for browser-based testing"""
    
    def __init__(self):
        self.browser_type = os.getenv("BROWSER_TYPE", "chromium")
        self.headless = os.getenv("BROWSER_HEADLESS", "true").lower() == "true"
        self.work_dir = os.getenv("WORK_DIR", "./workspace")
        self.screenshot_dir = os.path.join(self.work_dir, "screenshots")
        
        os.makedirs(self.screenshot_dir, exist_ok=True)
        
        self._playwright = None
        self._browser = None
        self._page = None
    
    def get_browser(self) -> Browser:
        """Get or create browser instance"""
        if self._browser is None:
            self._playwright = sync_playwright().start()
            
            if self.browser_type == "firefox":
                self._browser = self._playwright.firefox.launch(headless=self.headless)
            elif self.browser_type == "webkit":
                self._browser = self._playwright.webkit.launch(headless=self.headless)
            else:
                self._browser = self._playwright.chromium.launch(headless=self.headless)
        
        return self._browser
    
    def get_page(self) -> Page:
        """Get or create page instance"""
        if self._page is None:
            browser = self.get_browser()
            self._page = browser.new_page()
        
        return self._page
    
    def close(self):
        """Close browser and cleanup"""
        if self._page:
            self._page.close()
            self._page = None
        
        if self._browser:
            self._browser.close()
            self._browser = None
        
        if self._playwright:
            self._playwright.stop()
            self._playwright = None


# Global instance for browser testing
_browser_tools_instance = None


def get_browser_tools_instance():
    """Get or create global browser tools instance"""
    global _browser_tools_instance
    if _browser_tools_instance is None:
        _browser_tools_instance = BrowserTestingTools()
    return _browser_tools_instance


@tool("Open Browser")
def open_browser(browser_type: str = "chromium") -> str:
    """
    Open a browser instance for testing.
    
    Args:
        browser_type: Type of browser (chromium, firefox, webkit)
    
    Returns:
        Success message
    """
    try:
        tools = get_browser_tools_instance()
        os.environ["BROWSER_TYPE"] = browser_type
        browser = tools.get_browser()
        return f"✓ Browser opened: {browser_type}"
    except Exception as e:
        return f"✗ Error opening browser: {str(e)}"


@tool("Navigate to URL")
def navigate_to_url(url: str, wait_until: str = "load") -> str:
    """
    Navigate to a URL in the browser.
    
    Args:
        url: URL to navigate to
        wait_until: Wait until event (load, domcontentloaded, networkidle)
    
    Returns:
        Success message with page title
    """
    try:
        tools = get_browser_tools_instance()
        page = tools.get_page()
        
        page.goto(url, wait_until=wait_until)
        title = page.title()
        
        return f"✓ Navigated to: {url}\nPage title: {title}"
    except Exception as e:
        return f"✗ Error navigating to URL: {str(e)}"


@tool("Click Element")
def click_element(selector: str, timeout: int = 5000) -> str:
    """
    Click an element on the page.
    
    Args:
        selector: CSS selector for the element
        timeout: Timeout in milliseconds
    
    Returns:
        Success message
    """
    try:
        tools = get_browser_tools_instance()
        page = tools.get_page()
        
        page.click(selector, timeout=timeout)
        
        return f"✓ Clicked element: {selector}"
    except Exception as e:
        return f"✗ Error clicking element: {str(e)}"


@tool("Fill Form Field")
def fill_form_field(selector: str, value: str, timeout: int = 5000) -> str:
    """
    Fill a form field with a value.
    
    Args:
        selector: CSS selector for the form field
        value: Value to fill
        timeout: Timeout in milliseconds
    
    Returns:
        Success message
    """
    try:
        tools = get_browser_tools_instance()
        page = tools.get_page()
        
        page.fill(selector, value, timeout=timeout)
        
        return f"✓ Filled field {selector} with: {value}"
    except Exception as e:
        return f"✗ Error filling form field: {str(e)}"


@tool("Take Screenshot")
def take_screenshot(filename: str, full_page: bool = False) -> str:
    """
    Take a screenshot of the current page.
    
    Args:
        filename: Name of the screenshot file
        full_page: Capture full scrollable page
    
    Returns:
        Path to the screenshot
    """
    try:
        tools = get_browser_tools_instance()
        page = tools.get_page()
        
        if not filename.endswith('.png'):
            filename += '.png'
        
        screenshot_path = os.path.join(tools.screenshot_dir, filename)
        page.screenshot(path=screenshot_path, full_page=full_page)
        
        return f"✓ Screenshot saved: {screenshot_path}"
    except Exception as e:
        return f"✗ Error taking screenshot: {str(e)}"


@tool("Verify Element Exists")
def verify_element_exists(selector: str, timeout: int = 5000) -> str:
    """
    Verify that an element exists on the page.
    
    Args:
        selector: CSS selector for the element
        timeout: Timeout in milliseconds
    
    Returns:
        Verification result
    """
    try:
        tools = get_browser_tools_instance()
        page = tools.get_page()
        
        element = page.wait_for_selector(selector, timeout=timeout, state="attached")
        
        if element:
            is_visible = element.is_visible()
            return f"✓ Element found: {selector}\nVisible: {is_visible}"
        else:
            return f"✗ Element not found: {selector}"
    except Exception as e:
        return f"✗ Element not found: {selector}\nError: {str(e)}"


@tool("Verify Text Present")
def verify_text_present(text: str, timeout: int = 5000) -> str:
    """
    Verify that specific text is present on the page.
    
    Args:
        text: Text to search for
        timeout: Timeout in milliseconds
    
    Returns:
        Verification result
    """
    try:
        tools = get_browser_tools_instance()
        page = tools.get_page()
        
        # Use text selector
        page.wait_for_selector(f"text={text}", timeout=timeout, state="attached")
        
        return f"✓ Text found on page: '{text}'"
    except Exception as e:
        return f"✗ Text not found on page: '{text}'\nError: {str(e)}"


@tool("Get Page Content")
def get_page_content() -> str:
    """
    Get the HTML content of the current page.
    
    Returns:
        Page HTML content
    """
    try:
        tools = get_browser_tools_instance()
        page = tools.get_page()
        
        content = page.content()
        
        # Truncate if too long
        if len(content) > 10000:
            content = content[:10000] + "\n...(truncated)"
        
        return f"Page Content:\n{content}"
    except Exception as e:
        return f"✗ Error getting page content: {str(e)}"


@tool("Get Element Text")
def get_element_text(selector: str, timeout: int = 5000) -> str:
    """
    Get the text content of an element.
    
    Args:
        selector: CSS selector for the element
        timeout: Timeout in milliseconds
    
    Returns:
        Element text content
    """
    try:
        tools = get_browser_tools_instance()
        page = tools.get_page()
        
        element = page.wait_for_selector(selector, timeout=timeout)
        text = element.text_content()
        
        return f"Element text: {text}"
    except Exception as e:
        return f"✗ Error getting element text: {str(e)}"


@tool("Close Browser")
def close_browser() -> str:
    """
    Close the browser and cleanup.
    
    Returns:
        Success message
    """
    try:
        tools = get_browser_tools_instance()
        tools.close()
        
        global _browser_tools_instance
        _browser_tools_instance = None
        
        return "✓ Browser closed"
    except Exception as e:
        return f"✗ Error closing browser: {str(e)}"


@tool("Run Accessibility Check")
def run_accessibility_check() -> str:
    """
    Run basic accessibility checks on the current page.
    
    Returns:
        Accessibility check results
    """
    try:
        tools = get_browser_tools_instance()
        page = tools.get_page()
        
        issues = []
        
        # Check for alt text on images
        images_without_alt = page.locator("img:not([alt])").count()
        if images_without_alt > 0:
            issues.append(f"- {images_without_alt} images without alt text")
        
        # Check for form labels
        inputs_without_labels = page.locator("input:not([aria-label]):not([id])").count()
        if inputs_without_labels > 0:
            issues.append(f"- {inputs_without_labels} form inputs without labels")
        
        # Check for heading hierarchy
        h1_count = page.locator("h1").count()
        if h1_count == 0:
            issues.append("- No H1 heading found")
        elif h1_count > 1:
            issues.append(f"- Multiple H1 headings found ({h1_count})")
        
        if issues:
            return f"⚠ Accessibility issues found:\n" + "\n".join(issues)
        else:
            return "✓ No basic accessibility issues found"
            
    except Exception as e:
        return f"✗ Error running accessibility check: {str(e)}"

