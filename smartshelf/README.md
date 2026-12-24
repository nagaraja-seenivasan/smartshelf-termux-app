# Termux for SmartShelf

SmartShelf installs the Termux app from this fork's releases. They're Termux's own releases with one change
(`change.py`): a new Termux lets apps that have Android's "Run commands in Termux environment" permission use it, and asks
for storage, so nothing has to be pasted.

- **New Termux release:** `smartshelf-check.yml` looks once a day and opens a pull request. **Merge** it to build that
  version, **close** it to skip it. To look now: Actions › SmartShelf, look for a new Termux › Run workflow.
- **After a build:** the release is on this fork's Releases page. It reaches the phone with the next SmartShelf version
  (`python3 termux/pin.py` there).
- `version` is the Termux release in use. The rest of this fork's code isn't used, so it never needs syncing.

Once, in this repository's settings:
1. **Actions** tab: allow workflows, and enable "SmartShelf, look for a new Termux" (GitHub turns timed ones off in forks).
2. **Settings › Actions › General › Workflow permissions:** tick "Allow GitHub Actions to create and approve pull requests".
