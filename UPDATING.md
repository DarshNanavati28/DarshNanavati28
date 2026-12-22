# Updating the island profile

Edit `profile.json` to update the profile. The generated `README.md` uses repository-relative image links, so the page works with the committed assets. The banner is a real looping GIF. The README embeds the GIF directly. A [still version](assets/island-rest.png) is also available.

## Build locally

From the repository root, use Python 3.13 with the pinned Pillow image renderer.

```sh
python -m pip install -r requirements.txt
python scripts/build.py
python scripts/build.py --check
```

Commit `profile.json`, `README.md` and `assets/` together. The included GitHub Action also builds on pushes that change the config, generator or renderer dependency on the default branch. Set repository contents write permission for the workflow to commit generated files. With a protected default branch, regenerate locally and include the results in the pull request.

## Content

| Field | What it controls |
| --- | --- |
| `name`, `handle`, `role`, `bio` | The sunset title, repository directory link and introduction. |
| `stack` | Tool chips in display order. |
| `projects` | One illustrated card per project. Copy an existing entry, give it a unique lowercase hyphen-separated ID and set its HTTPS destination. Pick `devices`, `chess`, `redirect`, `glass` or `saturn` as the art. |
| `contributions` | A title, description of the work, and link to the source, commit or pull request. |
| `wins`, `hackathons` | Award cards and participation tickets. A public results or certificate URL is optional. |
| `stats` | Curated values and their snapshot date. Update the values, links and date together. |
| `contacts` | Contact buttons in display order. |

## Artwork and layout

- `scripts/island.py` draws the entire scene, including the four moai, tide, birds, and walking sprite. Adjust the path and timing in `render()`. Rebuilding produces both `assets/island-walk.gif` and `assets/island-rest.png`.
- `scripts/pixels.py` defines the pixel lettering. `scripts/illustrations.py` holds the inventory icons.
- `scripts/build.py` lays out the README and generates SVG panels. The intro, contribution and award panels have narrow versions for phones.

To publish the profile, place the package contents, including `.github/`, on the default branch of the public repository named `DarshNanavati28/DarshNanavati28`. [GitHub profile README guide](https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme)
