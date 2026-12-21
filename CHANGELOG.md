# Changelog

## [8.0.7](https://pypi.org/project/directory-sso-api-client/8.0.7/)(2026-12-21)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/113)
- Relax `tenacity` pin to `>=9.1.2,<10.0.0`
- Remove the `[test]` extra; dev/test tooling moved to unpinned PEP 735 dependency groups (`pip install -e . --group dev`)
- Remove unused tooling (black, isort, flake8, GitPython, pytest-codecov, pre-commit-hooks)
- Single-source ruff version in `.pre-commit-config.yaml`; add grouped Dependabot config

## [8.0.6](https://pypi.org/project/directory-sso-api-client/8.0.6/)(2026-15-12)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/111)
- Added v1 sha to ci.yml

## [8.0.4](https://pypi.org/project/directory-sso-api-client/8.0.4/)(2026-07-17)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/108)
- Bump Pytest and Black

## [8.0.3](https://pypi.org/project/directory-sso-api-client/8.0.3/)(2026-05-18)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/106)
- Add get user by email endpoint

## [8.0.2](https://pypi.org/project/directory-sso-api-client/8.0.2/)(2026-05-18)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/104)
- Convert GET to POST to fix URI limit error

## [8.0.1](https://pypi.org/project/directory-sso-api-client/8.0.1/)(2026-05-18)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/103)
- Add get_bulk_account_user endpoint to receieve emails using profile bg_auth_id

## [8.0.0](https://pypi.org/project/directory-sso-api-client/8.0.0/)(2026-04-17)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/101)
- Bump django to 5.2 lts

## [7.6.0](https://pypi.org/project/directory-sso-api-client/7.6.0/)(2026-01-22)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/98)
- BGST-813 add video on demand activity tracking endpoints.

## [7.5.4](https://pypi.org/project/directory-sso-api-client/7.5.3/)(2026-01-05)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/95)
- PLOPS-3225 pass secret key to account details endpoint.

## [7.5.3](https://pypi.org/project/directory-sso-api-client/7.5.3/)(2025-12-31)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/94)
- PLOPS-3225 add account details endpoint.

[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/93)
- PLOPS-3080 remove trailing slash from site root to align with parameter store pattern

## [7.5.1](https://pypi.org/project/directory-sso-api-client/7.5.1/)(2025-12-04)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/92)
- PLOPS-3080 Send origin/referer headers

## [7.5.0](https://pypi.org/project/directory-sso-api-client/7.5.0/)(2025-12-02)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/91)
- PLOPS-3080 Get/send csrf token and add logout endpoint

## [7.4.0](https://pypi.org/project/directory-sso-api-client/7.4.0/)(2025-11-28)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/90)
- PLOPS-3080 Add user login function to directory-sso-api-client

## [7.3.7](https://pypi.org/project/directory-sso-api-client/7.3.7/)(2025-11-26)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/89)
- PLOPS-2930 Added new account check token endpoint

## [7.3.6](https://pypi.org/project/directory-sso-api-client/7.3.6/)(2025-11-19)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/88)
- PLOPS-2930 Added new account endpoint

## [7.3.5](https://pypi.org/project/directory-sso-api-client/7.3.5/)(2025-11-19)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/87)
- PLOPS-2930 Added new account endpoint

## [7.3.4](https://pypi.org/project/directory-sso-api-client/7.3.4/)(2025-11-19)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/86)
- PLOPS-2930 Added new account endpoint

## [7.3.3](https://pypi.org/project/directory-sso-api-client/7.3.3/)(2025-11-19)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/85)
- PLOPS-2930 Added new password reset endpoint

## [7.3.2](https://pypi.org/project/directory-sso-api-client/7.3.2/)(2025-12-17)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/84)
- PLOPS-2928 Added new account user endpoint

## [7.3.0](https://pypi.org/project/directory-sso-api-client/7.3.0/)(2025-10-21)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/82)
- PLOPS-2928 Added new Account creation endpoints

## [7.2.8](https://pypi.org/project/directory-sso-api-client/7.2.7/)(2025-09-23)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/80)
- PLOPS-2750 Bumped python

## [7.2.7](https://pypi.org/project/directory-sso-api-client/7.2.7/)(2024-02-20)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/79)

## [7.2.3](https://pypi.org/project/directory-sso-api-client/7.2.3/)(2023-07-06)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/73)

- KLS-822 - Update directory_client_core  to 7.2.5

## [7.2.2](https://pypi.org/project/directory-sso-api-client/7.2.2/)(2023-07-05)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/72)

- KLS-822 - Update directory_client_core  to 7.2.4 and django to 4.2.3

## [7.2.1](https://pypi.org/project/directory-sso-api-client/7.2.1/)(2023-05-24)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/71)

- KLS-622 - Update directory_client_core  to 7.2.2

## [7.2.0](https://pypi.org/project/directory-sso-api-client/7.2.0/)(2023-05-23)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/70)

- KLS-622 - Update Django to 4.2

## [7.1.1](https://pypi.org/project/directory-sso-api-client/7.1.1/)(2023-02-17)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/66/files)

- KLS-408 - Update directory_client_core requirement for Django 3.2.18

## [7.1.0](https://pypi.org/project/directory-sso-api-client/7.1.0/)(2022-08-24)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/64/files)

- GLS-385 - Update directory_client_core requirement for Django 3.2

## [7.0.0](https://pypi.org/project/directory-sso-api-client/7.0.0/)(2022-08-19)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/58/files)

- GLS-385 - Update for Django 3.2 compatability
- GP2-3859 - Create Profile with optional Phone Number

## [6.5.5](https://pypi.org/project/directory-sso-api-client/6.5.5/)(2021-04-30)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/58/files)

- GP2-2135 - User data endpoints

## [6.5.4](https://pypi.org/project/directory-sso-api-client/6.5.4/)(2021-04-12)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/57/files)

- No ticket - Value for Money backend

## [6.5.3](https://pypi.org/project/directory-sso-api-client/6.5.3/)(2020-08-10)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/54/files)

- No ticket - Upgraded directory-client-core package

## [6.5.2](https://pypi.org/project/directory-sso-api-client/6.5.2/)(2020-08-10)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/53/files)

- GP2-36 - delete endpoint for lesson completed model

## [6.5.1](https://pypi.org/project/directory-sso-api-client/6.5.1/)(2020-08-10)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/53/files)

- GP2-36 - Remove topic field as per model change

## [6.5.0](https://pypi.org/project/directory-sso-api-client/6.5.0/)(2020-08-10)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/53/files)

- GP2-36 - User Lesson completed endpoint

## [6.4.0](https://pypi.org/project/directory-sso-api-client/6.4.0/)(2020-07-23)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/51/files)

- GP2-239 - User page views

## [6.3.0](https://pypi.org/project/directory-sso-api-client/6.3.0/)(2020-02-21)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/50/files)

- TT-2288 - add support for custom authenticators

## [6.2.0](https://pypi.org/project/directory-sso-api-client/6.2.0/) (2019-09-27)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/49/files)

- No ticket - added user profile to SSOUser

## [6.1.0](https://pypi.org/project/directory-sso-api-client/6.1.0/) (2019-09-06)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/48/files)

- TT-1760 - added user profile update

## [6.0.1](https://pypi.org/project/directory-sso-api-client/6.0.1/) (2019-07-18)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/38/files)

## Bugs fixed
- No ticket - Prevent unnecessary session cycling

## [6.0.0](https://pypi.org/project/directory-sso-api-client/6.0.0/) (2019-07-16)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/38/files)

 ### Breaking change

 - No ticket - update directory_client_core > 6.0.0 which requires django 2.2

## [5.1.1](https://pypi.org/project/directory-sso-api-client/5.1.1/) (2019-07-16)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/38/files)

- Allow user model to be pluggable

## [5.1.0](https://pypi.org/project/directory-sso-api-client/5.1.0/) (2019-07-14)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/37/files)

### Implemented enhancements

- Added authentication backend

## [5.0.1](https://pypi.org/project/directory-sso-api-client/5.0.1/) (2019-07-04)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/36/files)

### Implemented enhancements
- No ticket - Can now import the instantiated client as `from directory_sso_api_client import sso_api_client`
- No ticket - Remove `version.py`

### Bugs fixed
- No ticket - Upgrade vulnerable django version to django 1.11.22


## [5.0.0](https://pypi.org/project/directory-sso-api-client/5.0.0/) (2019-04-23)
[Full Changelog](https://github.com/uktrade/directory-sso-api-client/pull/35/files)

### Implemented enhancements

- Upgraded directory client core to reduce overzealous logging from the fallback cache.
- Improved documentation in readme.
- The client responses are now subclasses of `request.Response`.
- README.md now renders nicely in PyPi.
- Improve packaging by moving development requirements to setup.py

### Breaking changes

- Directory client core has been upgraded a major version 5.0.0. [See](https://github.com/uktrade/directory-client-core/pull/16)
- Dropped support for Python 3.5
- The client responses dropped the `raw_response` property. The attributes of `raw_response` are now available on the client responses.
