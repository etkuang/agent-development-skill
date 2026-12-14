# Which database settings should apply at initialization?

Use this for each database selected for the project. Start with a read, write or deletion that depends on how the database is set up. A task that saves a file in a directory can go straight to its location and lookup rule.

Check the selected version, deployment type and initialization code. Verify each relevant parameter's name, values, default and timing in official documentation. For each open choice, explain the trade-off, link the source and ask the developer to confirm or revise your recommended value.

> “Save paused reviews in a new local SQLite database. Reviewers can clear old reviews.”

Deletion is agreed. If disk usage is still open, ask, “After someone clears old reviews, should the file shrink at commit, or can the application keep the space for future reviews?”

- If the developer wants to release unused pages at commit, recommend `PRAGMA auto_vacuum = FULL` before creating the first table. Moving pages can increase fragmentation. Partially filled pages may remain.
- If the space can serve future reviews, recommend `NONE`. This is the usual default. Check the actual build because it can override that default.

Record the confirmed setting and its application time once in **Storage method and location**. The [data storage example](../../plans/data-storage.md#deliverable-2--storage-locations-and-lookup) shows the `FULL` choice for `review_progress`. For adjustable values, reference the [settings dictionary](../../plans/settings-dictionary.md) key.

**Check** — Create a disposable database through the application's initialization path. For the `FULL` choice, reopen it and check that `PRAGMA auto_vacuum` returns `1`. Insert enough sample rows to fill several pages, commit, then delete those rows and commit again. Compare the page count before and after deletion. It should fall when whole pages are freed.

See the SQLite 3 documentation for [auto_vacuum](https://www.sqlite.org/pragma.html#pragma_auto_vacuum) and [page_count](https://www.sqlite.org/pragma.html#pragma_page_count). Checked 2026-12-14.
