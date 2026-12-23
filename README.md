# Repository Coverage

[Full report](https://htmlpreview.github.io/?https://github.com/botify-labs/judyz/blob/python-coverage-comment-action-data/htmlcov/index.html)

| Name                        |    Stmts |     Miss |   Branch |   BrPart |   Cover |   Missing |
|---------------------------- | -------: | -------: | -------: | -------: | ------: | --------: |
| judyz\_cffi/\_\_init\_\_.py |        8 |        0 |        0 |        0 |    100% |           |
| judyz\_cffi/\_build.py      |        6 |        6 |        0 |        0 |      0% |      1-13 |
| judyz\_cffi/\_common.py     |       16 |        1 |        8 |        1 |     92% |        17 |
| judyz\_cffi/exceptions.py   |        8 |        4 |        2 |        0 |     40% |     24-28 |
| judyz\_cffi/internal.py     |        9 |        0 |        2 |        0 |    100% |           |
| judyz\_cffi/judy1.py        |       71 |        8 |       24 |        7 |     84% |24, 36, 54, 59, 65, 75, 88, 96 |
| judyz\_cffi/judyl.py        |      116 |       16 |       40 |       13 |     80% |27, 39, 59, 65, 78, 87, 94, 102-104, 110, 121, 127, 133, 142, 147 |
| judyz\_cffi/judysl.py       |      170 |       31 |       60 |       13 |     77% |30-\>37, 45-\>exit, 61, 71, 77, 101, 120, 127-135, 142, 144, 152, 156-163, 174, 183, 197-198, 208-\>210, 230-231 |
| **TOTAL**                   |  **404** |   **66** |  **136** |   **34** | **79%** |           |


## Setup coverage badge

Below are examples of the badges you can use in your main branch `README` file.

### Direct image

[![Coverage badge](https://raw.githubusercontent.com/botify-labs/judyz/python-coverage-comment-action-data/badge.svg)](https://htmlpreview.github.io/?https://github.com/botify-labs/judyz/blob/python-coverage-comment-action-data/htmlcov/index.html)

This is the one to use if your repository is private or if you don't want to customize anything.

### [Shields.io](https://shields.io) Json Endpoint

[![Coverage badge](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/botify-labs/judyz/python-coverage-comment-action-data/endpoint.json)](https://htmlpreview.github.io/?https://github.com/botify-labs/judyz/blob/python-coverage-comment-action-data/htmlcov/index.html)

Using this one will allow you to [customize](https://shields.io/endpoint) the look of your badge.
It won't work with private repositories. It won't be refreshed more than once per five minutes.

### [Shields.io](https://shields.io) Dynamic Badge

[![Coverage badge](https://img.shields.io/badge/dynamic/json?color=brightgreen&label=coverage&query=%24.message&url=https%3A%2F%2Fraw.githubusercontent.com%2Fbotify-labs%2Fjudyz%2Fpython-coverage-comment-action-data%2Fendpoint.json)](https://htmlpreview.github.io/?https://github.com/botify-labs/judyz/blob/python-coverage-comment-action-data/htmlcov/index.html)

This one will always be the same color. It won't work for private repos. I'm not even sure why we included it.

## What is that?

This branch is part of the
[python-coverage-comment-action](https://github.com/marketplace/actions/python-coverage-comment)
GitHub Action. All the files in this branch are automatically generated and may be
overwritten at any moment.