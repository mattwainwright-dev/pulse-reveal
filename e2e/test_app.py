from playwright.sync_api import Page, expect


def test_heading(page: Page):
    page.goto("http://localhost:5173/")
    expect(page.get_by_role("heading", name="Explore All Artists")).to_be_visible()


def test_add_button(page: Page):
    page.goto("http://localhost:5173/")
    expect(page.get_by_role("button", name="Add artist")).to_be_visible()


def test_artist_name_textbox(page: Page):
    page.goto("http://localhost:5173/")
    expect(page.get_by_role("textbox", name="Artist name")).to_be_visible()
