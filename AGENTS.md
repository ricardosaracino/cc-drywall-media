# Agent instructions for C&C Drywall Media

## Start here

[README](README.md) · [Privacy policy](PRIVACY.md) · [Media rights](LICENSE) · [Handoffs](handoffs/README.md)

Run `git status --short` and review the relevant diff before editing. Preserve unrelated changes.

| Task              | Where to start                                                                                                                                                                                            |
| ----------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Choose the folder | Use the [project list](README.md#project-folders) for album names. Check the [inventory](INVENTORY.md) before moving an original image.                                                                   |
| Check the source  | Review [website IDs](website.json) and the [site content register](https://github.com/ricardosaracino/cc-drywall-modernization/blob/main/src/content.json) before changing an existing cover or filename. |
| Verification      | Compare the edited paths with the [build rules](README.md#what-happens-at-build-time) and [refresh workflow](.github/workflows/refresh-site.yml). Confirm which albums changed.                           |

## Git permissions

- Leave edits unstaged for review by default. A request to commit authorizes staging and committing the requested work. A request to push also authorizes the necessary commit and a normal push to the requested branch, including `main` when specified.
- Apply permission only to the repositories and changes in the current request. For a multi-project request, check each repository separately. Preserve unrelated staged, unstaged and untracked work.
- Review the diff, run applicable checks and verify the destination before pushing. If the remote advances, inspect the new commits and revalidate the combined result. Verify the remote commit and report CI failures or pending checks.
- Get separate explicit authorization for history rewrites, force pushes, tags, releases, signing, store submissions and deployments. A Git push alone grants none of these permissions.

## Handoff lifecycle

Use the [handoff index](handoffs/README.md) as the source of status. Read the relevant brief and check the current branch before resuming work. Keep one row per brief and update it in the same change as the work.

- **Planned** records a proposal. **In progress** means work has started. **Blocked** names the dependency and what would unblock it.
- **Partial** separates working behaviour from outstanding scope. **Implemented** requires a link to the implementation or delivered document and verification evidence. Record release status separately.
- **Archived** retains the history of a retired or superseded item. Link its replacement or explain why it ended. Reopen the existing item if work resumes.

For a new brief, use `handoffs/<topic>.md`. Record the goal, owning component, current behaviour, remaining work, relevant files, checks and results, and the next concrete action. Keep secrets and personal data out of examples. Use the existing guide directly when it already covers the topic.

## Continuous integration

[CI](.github/workflows/ci.yml) runs on pull requests targeting `main`, pushes to `main` and manual dispatch. Run `python .github/check_docs.py` from the repository root with Python 3.10 or newer to check local file links, JSON examples and handoff coverage.

Run `python .github/check_media.py` to check gallery structure, image signatures, normalized filename collisions and website inventory references. Review consent and private details manually. The existing gallery refresh workflow runs separately.

## Project scope

Keep gallery originals in `gallery/<project>/`, reused website files in `website/`, branding in `images/` and README screenshots in `previews/`. The website project generates thumbnails and counts. Keep its configuration and build output separate.

## Photo review

- Use only approved still JPEG, PNG and WebP files. Check image contents and metadata for private details before adding an original to public history.
- Keep files directly inside the album. Check that normalized names are unique. For example, `Kitchen.jpg` and `kitchen.png` both become `kitchen.webp`.
- Preserve working URLs and keep each published album nonempty. Flag a new album that still needs a matching website entry.

## Publishing

A push to `main` affecting `gallery/`, `images/` or `website/` can trigger a website rebuild. Documentation alone does not trigger that workflow. Check the Pages result before reporting a live update. Keep the deploy hook private.

## Documentation and handoff

- Keep the upload steps and project links easy to find. Preserve the media rights notice and the distinction between public originals and generated copies.
- Check relative links, heading targets and the final diff. Keep policy wording and licensing terms intact during layout changes.
- Summarize the change, checks run, remaining risks and next step if work is unfinished. Identify any follow-up needed in the site repository.
