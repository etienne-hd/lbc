## 1.2.5

### Fix

- Return the User-Agent for iOS. #33

## 1.2.4

### Changed

- Updated impersonate list. #31

## 1.2.3

### Changed

- Updated impersonate list.

## 1.2.2

### Fix

- Add the missing `x-lbc-experiment` header to session, fixing a 403 error. #29

### Changed

- Updated `curl_cffi`.
- Updated random User Agent generation.
- Updated impersonate list.

## 1.2.1

### Fixed

- Add the missing `api-key` header to `/finder/search`, fixing a 403 error. #27

## 1.2.0

### Fixed

- Unquote arg value when calling `build_search_payload_with_url`. #26

## 1.1.9

### Fixed

- Properly handle session timeouts. #24

### Added

- Automatically close the previous session when creating a new one. #25

## 1.1.8

### Added

- `Ad.condition` is the `value_label` of the `condition` attribute (for example `"Très bon état"`), or `None` if the ad has none. #21
- `RequestTimeout` and `ParseError` exceptions. #20

### Changed

- **Breaking:** `Ad.brand` is now the `value_label` of the first attribute whose key is `brand` or ends with `_brand`, or `None` if there is none. It used to be the top-level `brand` field, which is always the platform name (`"leboncoin"`). #22
- `Client._fetch` now wraps transport errors (timeout, connection, DNS, proxy) and undecodable responses in `LBCError` subclasses, keeping the original exception as `__cause__`. #20
- `Ad.raw` exposes the raw JSON used to build the ad, for ads from `search()` and `get_ad()`. #19
- `User.raw` and `Pro.raw` expose the raw JSON returned by the API (`get_user()` and `ad.user`). #19
- Updated the list of random impersonation clients. #23

## 1.1.7

### Changed

- Corrected the price sort order for the `CHEAPEST` and `EXPENSIVE` enums. #17
- Updated the list of random impersonation clients. #17

## 1.1.6

### Added

- `search_in` argument parsing for url #15

### Changed

- Updated `curl_cffi`

## 1.1.5

### Added

- Implemented multiple search using conditional OR operators.

### Changed

- Updated dependencies.
- Simplified the DataDome 403 error message. #13

## 1.1.4

### Changed

- Changed `lbc.Ad.attributes` from `list[Attribute]` to `dict[str, Attribute]` for easier and more intuitive access. **(Breaking change: this may break existing code and require reimplementing attribute-related logic.)** #12

## 1.1.3

### Changed

- Updated the minimum Python version from 3.9 to 3.10
- Updated `curl_cffi`
- Switched the build backend to `uv`
- Formatted the codebase with `ruff`
- Replaced `typing` imports with Python 3.10 built-in generics and union syntax (`list`, `dict`, `|`, etc.)
- Hid internal `ad` fields from `repr`

## 1.1.2

### Changed

- Proxy handling, you can now remove proxy using `client.proxy = None`
- `client._session` is now public -> `client.session`

### Added

- Proxy example at [examples/proxy.py](examples/proxy.py)

## 1.1.1

### Added

- Optional `scheme` attribute on the Proxy dataclass, allowing custom proxy URL schemes (#7)

## 1.1.0

### Changed

- Project structure reorganized: features such as **search**, **user**, and **ad** are now separated using mixins.

### Added

- Realistic dynamic mobile User-Agent generation.

## 1.0.10

### Fix

- KeyError when using shippable=True (#5)

## 1.0.9

### Fix

- Fixed SSL verification issue during Leboncoin cookie initialization.

## 1.0.8

### Added

- `max_retries` and `timeout` parameters to `Client`.
- `NotFoundError` exception raised when an ad or user is not found.

## 1.0.7

### Added

- Automatic rotation of browser impersonation when `impersonate` argument in `Client` is set to None.
- Ability to choose which browser to impersonate via the `impersonate` argument in `Client`.
- Option to disable SSL verification for requests by setting `request_verify` to `False` in `Client`.

## 1.0.6

### Fixed

- "Unknown location type" error when searching with a URL containing a zipcode.

## 1.0.5

### Fixed

- 404 error when fetching a pro user who doesn't have a public page

## 1.0.4

### Added

- A lot of new user information can be retrieved (feedback, badges & professional info).
- New [examples](examples/) directory with practical usage cases.
- `get_ad` function to retrieve ad information.
- `get_user` function to retrieve user information (with pro info such as siret).
- Automatic cookies initialization during session setup to prevent HTTP 403 errors.

### Changed

- Codebase refactored: models are now split by functionality (e.g., all user dataclasses are in `user.py`).
- Proxies can now be updated after `Client` creation via `client.proxy = ...`.
- The session can also be changed dynamically via `client.session = ...`.

### Removed

- Removed the `test/` folder (migrated to `examples/`).

## 1.0.3

### Fixed

- Incorrect raw data extraction for location and owner in `Search.build` function

## 1.0.2

### Added

- Support for full Leboncoin URL in `client.search(url=...)`
- New `shippable` argument in the `search` function

### Fixed

- Incorrect enum key assignment in the `build_search_payload_with_args` function

## 1.0.1

### Added

- Realistic `Sec-Fetch-*` headers to prevent 403 errors

## 1.0.0

- Initial release
