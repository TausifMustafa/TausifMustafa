# Midnight Analytics — installation

1. Create public `TausifMustafa/TausifMustafa` with Add README enabled. The profile repository is independent of your project repositories.
2. Clone it locally. Extract the contents of this ZIP into the clone, replacing its initial README. Keep the hidden `.github` folder. Do not replace the `.git` directory.
3. Run `git add README.md assets scripts .github`, `git commit -m "Build Midnight Analytics profile"`, `git push`.
4. Open Actions → Update Pac-Man contribution graph. If needed, enable Actions and run the workflow manually. The output branch is reserved for generated SVGs. The README animation may be broken until its first successful run. No personal token is needed. The third-party actions use the upstream documented refs; review their source and pin immutable commit SHAs before enabling if you prefer stricter supply-chain controls. Disable the workflow if you don't want daily updates.
5. Add approved screenshots after reviewing for personal data, credentials, private source data and applicable publication terms. For each project, replace the corresponding HTML comment in README.md with a Markdown image such as `![Executive Overview](assets/energy-dashboard.png)` once the image exists. Do not publish PBIX or raw data as part of this setup.
6. The SVGs are editable; run `python scripts/generate_visuals.py` to rebuild them. The dataset numbers and normalized bars use the project's documented snapshot; update the source values and labels if the snapshot changes.

Links: https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme ; https://github.com/abozanona/pacman-contribution-graph ; https://github.com/tandpfun/skill-icons

The LinkedIn link uses the latest resume's displayed slug; confirm it resolves before publishing. Focus Wrapped is a personal copy of a team project, not a solo project. No profile settings or other repositories are modified by these files.
