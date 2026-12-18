# OpenPing SDKs

Official clients for the OpenPing API in Python, TypeScript, Go, PHP and Rust.
Every SDK is generated from one file, [`openapi.json`](openapi.json), so they all
cover the same endpoints. Don't edit the generated folders by hand; the next
regeneration overwrites them.

| Language | Folder | Package |
| --- | --- | --- |
| Python | [`python/`](python) | `openping` |
| TypeScript | [`typescript/`](typescript) | `@openping/sdk` |
| Go | [`go/`](go) | `github.com/Ruki111/OpenPing-SDK/go` |
| PHP | [`php/`](php) | `openping/openping` |
| Rust | [`rust/`](rust) | `openping` |

## Sign in

Create a personal access token in OpenPing under **Settings → API and SDKs**.
Each SDK sends it as `Authorization: Bearer op_pat_...`.

```python
import openping

config = openping.Configuration(host="https://your-openping-host/api", access_token="op_pat_...")
with openping.ApiClient(config) as client:
    contacts = openping.ContactsApi(client).list_contacts(limit=10)
```

Each folder's README has the same example for its language.

## Regenerate

Needs Docker and `uv`. With the API checked out next to this repo (or
`OPENPING_API_DIR` pointing at its `api/` folder):

```bash
./scripts/generate.sh
```

The script exports the spec from the API, then runs OpenAPI Generator for
every language.

## Versions

There are two version numbers:

- **API version** (`info.version` in `openapi.json`). Set in the API's
  `app/main.py`. It changes only when the API breaks existing callers.
- **SDK version** ([`VERSION`](VERSION)). One number for all five packages,
  following [semver](https://semver.org):
  - **Patch** (`0.1.1`): fixes; the generated surface is the same.
  - **Minor** (`0.2.0`): new endpoints or fields.
  - **Major** (`1.0.0`): a method or field removed or renamed, or a new API
    major version.

To release: bump `VERSION`, run `./scripts/generate.sh`, commit, and tag
`v<version>` and `go/v<version>` (Go needs the folder prefix for a module in a
subfolder). The other packages publish from the `v` tag.
While the SDKs are `0.x`, minor versions may still break.
