# Agent instructions for C&C Drywall Media

## Start here

[README](README.md) · [Privacy policy](PRIVACY.md) · [Media rights](LICENSE)

Run `git status --short` and review the relevant diff before editing. Preserve unrelated changes.

| Task              | Where to start                                                                                                                                                                                            |
| ----------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Choose the folder | Use the [project list](README.md#project-folders) for album names. Check the [inventory](INVENTORY.md) before moving an original image.                                                                   |
| Check the source  | Review [website IDs](website.json) and the [site content register](https://github.com/ricardosaracino/cc-drywall-modernization/blob/main/src/content.json) before changing an existing cover or filename. |
| Verification      | Compare the edited paths with the [build rules](README.md#what-happens-at-build-time) and [refresh workflow](.github/workflows/refresh-site.yml). Confirm which albums changed.                           |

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
