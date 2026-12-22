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


def test_fill_artist_name(page: Page):
    page.goto("http://localhost:5173/")
    page.get_by_role("textbox", name="Artist name").fill("Test Artist")
    expect(page.get_by_role("textbox", name="Artist name")).to_have_value("Test Artist")


def test_clear_filters(page: Page):
    page.goto("http://localhost:5173/")
    page.get_by_placeholder("Search artists by name...").fill("Test Artist")
    page.get_by_role("button", name="Clear Filters").click()
    expect(page.get_by_placeholder("Search artists by name...")).to_have_value("")


def test_select_genre(page: Page):
    page.goto("http://localhost:5173/")
    page.get_by_role("combobox").first.select_option(label="metal")
    expect(page.get_by_role("combobox").first).to_have_value("metal")


def test_fill_search(page: Page):
    page.goto("http://localhost:5173/")
    page.get_by_placeholder("Search artists by name...").fill("The Illusionz")
    expect(page.get_by_placeholder("Search artists by name...")).to_have_value("The Illusionz")


def test_clear_both_filters(page: Page):
    page.goto("http://localhost:5173/")
    page.get_by_placeholder("Search artists by name...").fill("The Illusionz")
    page.get_by_role("combobox").first.select_option(label="metal")
    page.get_by_role("button", name="Clear Filters").click()
    expect(page.get_by_placeholder("Search artists by name...")).to_have_value("")
    expect(page.get_by_role("combobox").first).to_have_value("")