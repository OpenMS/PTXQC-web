from streamlit.testing.v1 import AppTest
import pytest
import json


# Pages to smoke-test, by their script path as registered in app.py's navigation.
PAGES = (
    "content/ptxqc_upload.py",
    "content/ptxqc_configure.py",
    "content/ptxqc_run.py",
    "content/ptxqc_results.py",
    "content/help.py",
    "content/about.py",
)


@pytest.fixture
def app():
    """Boot the real app (app.py runs st.navigation) so pages are exercised inside
    the same navigation shell they get in production.

    Testing pages standalone via AppTest.from_file("content/<page>.py") skips
    st.navigation, so st.page_link cannot resolve its target and raises
    KeyError('url_pathname') — and wrapping that in try/except would also let a
    genuinely broken page link pass silently. Driving app.py + switch_page tests
    navigation for real. See docs/adr/0001-gui-tests-drive-real-navigation.md.
    """
    at = AppTest.from_file("app.py")
    with open("settings.json", "r") as f:
        at.session_state.settings = json.load(f)
    at.session_state.settings["test"] = True   # bypass captcha
    at.secrets["workspace"] = "test"
    at.run(timeout=60)
    assert not at.exception, "app shell (app.py) failed to boot"
    return at


# R/PTXQC is not installed in CI, so the config helper degrades gracefully — every
# page must still render without error inside the real navigation shell.
@pytest.mark.parametrize("page", PAGES)
def test_launch(app, page):
    """Test that each page can be launched without errors."""
    app.switch_page(page)
    app.run(timeout=60)
    assert not app.exception
