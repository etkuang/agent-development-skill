# When can a lookup reuse an earlier result?

Use this when a previous result could satisfy another lookup. Skip it when the next node simply reads a value from the preceding node. Keep any required live check, such as fetching the current ticket status immediately before an update.

> “Employees often ask about the same leave policy several times in one session.”

Check the inputs, result scope and any stated freshness requirement. Reuse any decision from [tools and services](../../plans/tools-and-services.md) or [data storage](../../plans/data-storage.md), including a decision to fetch every time.

If the choice is open, check whether the caller knows the current version before searching. If so, ask, “For the same query and handbook version in this session, may we reuse the passages, or should we search again each time?” If the caller cannot detect updates and every answer must be current, recommend a fresh search.

Suppose the developer chooses reuse until the session ends.

- In the `search_handbook` operation description, allow reuse only within that session for the same query and handbook version. Fetch fresh passages when any of these changes.
- In **Data to save**, record that the project saves passages after a successful lookup for repeat questions and removes them at session end. In **Storage locations and lookup**, give the agreed location, such as session memory indexed by query and version. Link to the operation for the reuse rule.

Carry the answer into whichever discussion comes next. If storage planning reveals a change to an approved tool entry, propose it before editing.

**Check** — Repeat a query twice in one session and count one search. Change the version and repeat the query. Expect a second search and passages from the new version.

If the lookup uses an HTTP cache, also check the response's matching, freshness and validation requirements under [RFC 9111, section 4](https://www.rfc-editor.org/rfc/rfc9111.html#section-4). Checked 2026-12-14.
