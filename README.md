# C&C Drywall media

Use this repository to update photos on the [C&C Drywall website](https://github.com/ricardosaracino/cc-drywall-modernization). The site copies the images into its own deployment. Visitors view the photos on the website.

**[Add photos](#add-photos)** · [Project folders](#project-folders) · [Build process](#what-happens-at-build-time) · [Publishing](#publishing) · [Inventory](INVENTORY.md)

[Privacy policy](PRIVACY.md) · [Media rights](LICENSE) · [Agent guide](AGENTS.md)

## Add photos

1. Find the project below. Select **Upload photos** or open its folder and choose **Add file → Upload files**.
2. Drag in still JPEG, PNG or WebP files. Use distinct names such as `kitchen-before.jpg` and `kitchen-after.jpg`. Keep all photos directly inside the project folder.
3. Commit to `main` if you have write access, or submit a pull request for review. The site uses the photos at its next build. You do not need to edit a counter, create thumbnails or change application code.

**This repository is public.** Only upload approved material. Remove location data and personal details before uploading. Anyone can see the original files and their history, even when the website serves a smaller copy. Keep private plans and customer submissions out of these folders.

## Project folders

| Project | Area | Add images |
| --- | --- | --- |
| [119 Wesley Avenue](gallery/wesley-avenue/) | Ottawa | [Upload photos](https://github.com/ricardosaracino/cc-drywall-media/upload/main/gallery/wesley-avenue) |
| [1745 Courtwood Crescent](gallery/courtwood-crescent/) | Ottawa | [Upload photos](https://github.com/ricardosaracino/cc-drywall-media/upload/main/gallery/courtwood-crescent) |
| [209 Iona Street](gallery/iona-street/) | Ottawa | [Upload photos](https://github.com/ricardosaracino/cc-drywall-media/upload/main/gallery/iona-street) |
| [215 & 217 Belford Crescent](gallery/belford-crescent/) | Ottawa | [Upload photos](https://github.com/ricardosaracino/cc-drywall-media/upload/main/gallery/belford-crescent) |
| [2979 Merivale Road](gallery/merivale-road/) | Ottawa | [Upload photos](https://github.com/ricardosaracino/cc-drywall-media/upload/main/gallery/merivale-road) |
| [38 Côte-des-Neiges Road](gallery/38-cote-des-neiges/) | Ottawa | [Upload photos](https://github.com/ricardosaracino/cc-drywall-media/upload/main/gallery/38-cote-des-neiges) |
| [702 & 704 Carmella Crescent](gallery/carmella-crescent/) | Ottawa | [Upload photos](https://github.com/ricardosaracino/cc-drywall-media/upload/main/gallery/carmella-crescent) |
| [82A & 82B Templeton Avenue](gallery/templeton-avenue/) | Ottawa | [Upload photos](https://github.com/ricardosaracino/cc-drywall-media/upload/main/gallery/templeton-avenue) |
| [95 Côte-des-Neiges Road](gallery/cote-des-neiges/) | Ottawa | [Upload photos](https://github.com/ricardosaracino/cc-drywall-media/upload/main/gallery/cote-des-neiges) |
| [Bentley at Bayshore](gallery/bentley-bayshore/) | Ottawa • Bayshore | [Upload photos](https://github.com/ricardosaracino/cc-drywall-media/upload/main/gallery/bentley-bayshore) |
| [Brownlee Road](gallery/brownlee-road/) | Richmond | [Upload photos](https://github.com/ricardosaracino/cc-drywall-media/upload/main/gallery/brownlee-road) |
| [Cash 4 You](gallery/cash4you/) | Ottawa • Merivale Road | [Upload photos](https://github.com/ricardosaracino/cc-drywall-media/upload/main/gallery/cash4you) |
| [Kawartha Dairy](gallery/kawartha-dairy/) | Ottawa • Carling Avenue | [Upload photos](https://github.com/ricardosaracino/cc-drywall-media/upload/main/gallery/kawartha-dairy) |
| [Kemptville Landing](gallery/kemptville-landing/) | Kemptville | [Upload photos](https://github.com/ricardosaracino/cc-drywall-media/upload/main/gallery/kemptville-landing) |
| [Nike at Tanger Outlets](gallery/tanger-outlets/) | Kanata | [Upload photos](https://github.com/ricardosaracino/cc-drywall-media/upload/main/gallery/tanger-outlets) |
| [Strathmere Spa](gallery/strathmere-spa/) | North Gower | [Upload photos](https://github.com/ricardosaracino/cc-drywall-media/upload/main/gallery/strathmere-spa) |

## What happens at build time

- The site sorts filenames naturally, so `002.webp` comes before `010.webp`. A new photo can have a descriptive name. Existing filenames keep their URLs when more photos are added. To replace a photo at the same URL, replace its file.
- Filename extensions become `.webp`. Spaces become hyphens, accents are simplified and letters become lowercase. Avoid names that produce the same result, such as `Kitchen.jpg` and `kitchen.png`. Use a new filename if cached copies of an older photo need to stay separate.
- The site generates WebP images, thumbnails, counts, gallery links and sitemap entries. Keep at least one photo in each published project. If the chosen cover is removed, the first photo becomes the cover.
- A new project needs a matching entry in the site's [content register](https://github.com/ricardosaracino/cc-drywall-modernization/blob/main/src/content.json) with a unique folder name, project description, category and cover filename. Keep the folder name stable once published.

## Publishing

The [site configuration](https://github.com/ricardosaracino/cc-drywall-modernization/blob/main/media/source.json) selects this repository and branch by default. Changes to `gallery/`, `images/` or `website/` on `main` run [Refresh the C&C Drywall gallery](https://github.com/ricardosaracino/cc-drywall-media/actions/workflows/refresh-site.yml).

To trigger a Pages build automatically, follow the [deployment guide](https://github.com/ricardosaracino/cc-drywall-modernization/blob/main/DEPLOYMENT.md#automatic-photo-updates) and save the Pages deploy hook as the `CLOUDFLARE_DEPLOY_HOOK` Actions secret here. Until then, rebuild the site manually. Check the Pages deployment status to confirm the update is live.

## Other files

- [Website](website/) holds reusable images from the previous site. The site publishes a selection of these files. Keep their IDs intact.
- [Images](images/) holds the logo and illustrative homepage hero. [Previews](previews/) contains screenshots for the website README.
- [Inventory](INVENTORY.md) records the original sources and migration counts.

## License

[Media rights](LICENSE) apply to the original files and their published copies.

C&C Drywall and the respective rights holders retain their rights to the images and branding. The website's MIT software license does not grant permission to republish this media.
