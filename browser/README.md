# Trading research API

The [public API](https://trading-techniques.lxe.co/api/meta) searches the same records as the offline browser. It accepts GET and HEAD requests without an account.

## Find a technique and read the Markdown

Search for partial fills in the execution category. The response gives the number of matches and a page of results. Use a result’s `id` to request the full entry.

```sh
base=https://trading-techniques.lxe.co/api
curl -G "$base/techniques" --data-urlencode 'q=partial fills' \
  --data-urlencode 'category=execution' --data-urlencode 'limit=5'
curl "$base/techniques/partial-fills"
```

The detail response includes the Markdown file in `body` and its repository location in `path`. The browser uses the same ID in the URL, for example `https://trading-techniques.lxe.co/#partial-fills`.

## Endpoints

| Path | What it returns | Filters |
| --- | --- | --- |
| `/api/meta` | Release commit, collection sizes, category counts, outcomes, source types and sources | `include_sources=false` omits the source list |
| `/api/techniques` | Methods, scores and related records | `category`, `outcome`, `source`, `citation`, `min_score` |
| `/api/leads` | Research proposals and scores | `technique`, `source`, `citation`, `min_score` |
| `/api/sources` | Public references and counts of linked techniques | `source_kind`, `stage`, `topic`, `category`, `technique` |
| `/api/cases` | Recorded observations | `outcome`, `technique` |
| `/api/guides` | Guides to research tasks | |

Append an ID to any collection path for a single record. For example, [lead W094](https://trading-techniques.lxe.co/api/leads/W094) includes the proposed rule, comparison and recorded result. A [source](https://trading-techniques.lxe.co/api/sources/src-22a2d4287fad) returns the ledger entry and its links. An unknown ID returns HTTP 404.

## Search and pagination

All five collection endpoints accept `q`, `match`, `sort`, `limit` and `offset`. The default page size is 24 and the maximum is 100. The response contains `total` before pagination, the effective `match` mode and an `items` array. Use `offset=24` to get the second default page.

Search uses SQLite full-text ranking. The default `match=auto` first requires every search term, then tries any term if there are no results after filtering. Choose `all` or `any` to fix that behavior. Use `literal` for a case-insensitive substring such as a code identifier. Without a query, `match` is `none`.

Search results put exact IDs and titles first, then sort by relevance. Without a query, sources sort by linked technique count and other collections sort by name. Use `sort=name` for alphabetical order. Techniques and leads also support `score`, `reproducibility` and `source` (number of linked references). Techniques support `category`. Sources support `count`. Scores measure [research value](../guides/scoring.md).

## Follow a source

```sh
curl -G "$base/sources" --data-urlencode 'q=self-match' \
  --data-urlencode 'source_kind=reddit'
curl "$base/techniques?source=src-22a2d4287fad"
```

The `source` filter accepts a source ID, a retired alias or a cataloged URL. For techniques it includes direct references and suggested applications. The `sources` array lists direct references. The `applied_sources` array identifies editorial connections, which the detail response explains in `applications`. To require an exact URL cited in the Markdown, use `citation`.

The source ledger contains only public references (`kind=external`). Use `source_kind` for the type, such as `paper` or `reddit`.

A source’s `stage` describes how it entered the collection. Search results can be useful starting points even when the researchers never opened the individual page. Some papers were identified only by title and have a null URL.

## Run locally

From the repository root, run `python3 browser/build.py` and then `python3 browser/api.py`. The local browser and API share the same base URL, `http://localhost:4175`. Set `PORT` to change the local port. The build creates the standalone HTML and a read-only SQLite search catalog. Rebuild after editing the Markdown or source ledger.
