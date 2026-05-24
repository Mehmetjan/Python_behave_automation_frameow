import os
from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverManager

def before_feature(context, feature):
    if "UI" in feature.name:
        # Verify this line uses 'exist_ok=True' and NOT 'exist_user=True'
        snap_tmp_dir = os.path.expanduser("~/snap/firefox/common/tmp")
        os.makedirs(snap_tmp_dir, exist_ok=True)
        
        os.environ["TMPDIR"] = snap_tmp_dir

        options = webdriver.FirefoxOptions()
        options.set_preference("dom.webdriver.enabled", False)
        options.set_preference('useAutomationExtension', False)
        options.set_preference("general.useragent.override", "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:125.0) Gecko/20100101 Firefox/125.0")

        context.driver = webdriver.Firefox(
            service=Service(GeckoDriverManager().install()),
            options=options
        )
        context.driver.maximize_window()

def after_feature(context, feature):
    if "UI" in feature.name and hasattr(context, "driver"):
        context.driver.quit()