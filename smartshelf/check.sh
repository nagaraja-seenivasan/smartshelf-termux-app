#!/usr/bin/env bash
# Opens a pull request when Termux has a newer release than smartshelf/version. Run by smartshelf-check.yml.
set -euo pipefail

have=$(cat smartshelf/version)
new=$(gh release view -R termux/termux-app --json tagName -q .tagName)     # never a beta
[[ "$new" =~ ^v[0-9]+\.[0-9]+\.[0-9]+$ ]] || { echo "Not a version: $new"; exit 1; }

if [ "$(printf '%s\n%s\n' "$new" "$have" | sort -V | tail -n 1)" = "$have" ]; then
  echo "Termux $have is still the latest."
  exit 0
fi
branch="termux-$new"
if [ "$(gh pr list -R "$GITHUB_REPOSITORY" --head "$branch" --state all --json number -q length)" != 0 ]; then
  echo "Termux $new has been asked about already."
  exit 0
fi

git switch -c "$branch"
echo "$new" > smartshelf/version
git -c user.name="github-actions[bot]" -c user.email="41898282+github-actions[bot]@users.noreply.github.com" \
  commit -qam "Termux $new"
git push -q --force origin "$branch"
gh pr create -R "$GITHUB_REPOSITORY" --base "$GITHUB_REF_NAME" --head "$branch" --assignee "$GITHUB_REPOSITORY_OWNER" \
  --title "Termux $new is out" --body "You have $have.

**Merge** to build and publish $new for SmartShelf. **Close** to skip this version.

What's new: https://github.com/termux/termux-app/releases/tag/$new" \
  || { echo "::error::Allow it once in Settings > Actions > General: \"Allow GitHub Actions to create and approve pull requests\"."; exit 1; }
