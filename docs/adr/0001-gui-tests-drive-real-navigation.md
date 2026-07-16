# GUI tests drive the real `app.py` navigation shell

`test_gui.py` boots the actual app via `AppTest.from_file("app.py")` (which runs
`st.navigation`) and then `switch_page`s to each page, instead of loading each
page standalone with `AppTest.from_file("content/<page>.py")`.

We do this because `st.page_link` resolves its target through the page registry
that `st.navigation` builds. A standalone page run never calls `st.navigation`,
so `st.page_link` raises `KeyError('url_pathname')` — a failure that only exists
in the test, not in production. The tempting "fix" is to wrap every `page_link`
in `try/except`, but that both papers over a test that isn't running pages the
way they actually run *and* silently swallows a genuinely broken page link (a
typo'd target passes CI green). Driving `app.py` + `switch_page` runs pages in
their real navigation context, so `page_link` works without guards and a broken
link fails the test.

## Consequences

- No defensive `try/except` around `st.page_link` in the `content/` pages.
- Do **not** "simplify" `test_gui.py` back to per-page `AppTest.from_file` — it
  reintroduces the `KeyError`, the guards, and the silent bug-hiding.
- The fixture must inject `settings["test"] = True` (captcha bypass) and a
  `workspace` secret, since it now goes through the app's real entrypoint.
