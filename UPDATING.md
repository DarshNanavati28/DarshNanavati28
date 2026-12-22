# Maintaining the island profile

The public page lives in `README.md`. Edit `profile.json` to change its content. Each illustrated project card links to its project. The images live alongside the README and all artwork, fonts and animation work without a badge server or an API key.

## Publish to GitHub

Place the **contents** of this folder, including `.github/`, at the root of the public repository **DarshNanavati28/DarshNanavati28** on its default branch. The committed README and images display immediately. GitHub uses a public repository matching your username for this feature. [GitHub profile README documentation](https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme)

## Update the content

| Config field | What to change |
| --- | --- |
| `name`, `handle`, `role`, `bio` | Your banner title, byline and introduction. A short byline fits the postcard best. |
| `stack`, `contacts` | Technologies and public contact links, in display order. |
| `projects` | Copy a project entry, give it a unique lowercase ID and set its destination. Choose `devices`, `chess`, `redirect`, `glass` or `saturn` for the illustration. The description wraps automatically. |
| `contributions` | Link to a file, commit, released feature or merged pull request. Describe your part. |
| `hackathons` | Events attended. Optionally add a project, detail or certificate URL. |
| `wins` | Confirmed prizes. Each entry generates an illustrated award card. A public results URL is optional. |
| `stats` | Update the values, source URLs and snapshot date together. These are dated, manually curated figures. |

A win entry uses the following shape. Replace every sample value with the actual result before adding it to the array.

```json
{
  "title": "Event name",
  "award": "Award or placement",
  "project": "Project name",
  "description": "What the project did",
  "url": "https://example.org/results"
}
```

## Regenerate

Run these commands from the repository root with Python 3.9 or newer. On macOS and Linux, use `python3` if needed.

```sh
python scripts/build.py
python scripts/build.py --check
```

Commit the config, README and generated files in `assets/` together. The check exits with an error if any generated file is stale. Removing a project from the config also removes its generated card on the next build.

The included GitHub Actions workflow also regenerates the files when you push changes to the config, artwork or generator on the default branch. You can run **Actions → Regenerate profile → Run workflow** manually. The workflow needs permission to write repository contents. If branch protection requires a pull request, run the two commands locally and include the generated files in your pull request.

## Artwork

`art/island.jpg` is the reusable source illustration. Replace it with another landscape JPEG to change the scene. The generator embeds it in `assets/postcard.svg` so the banner loads as one image. The pixel traveler follows the foreground path in a four-pose walk cycle. Both the traveler and GlyphLab’s ASCII planet have a still pose for reduced-motion viewers. To adjust the trail, sprite or project illustrations, edit `scripts/illustrations.py` and rebuild. GitHub can render the page from repository-relative image paths. [GitHub guide to images in Markdown](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax#images)

The original illustration was generated with the built-in image generation tool using this prompt.

> A landscape vintage travel postcard illustration, panoramic 3:2 composition, full bleed with no text, no letters and no border. A charismatic monumental weathered basalt moai in three-quarter view facing left, on a sunlit golden grass headland above deep turquoise Pacific waves, two smaller moai receding into the distance, a vermilion-orange sun low beside the large statue, tiny seabirds, bands of aqua sky and off-white clouds. Collectible 1930s screen-printed travel poster with bold interlocking cut-paper silhouettes, precise angular carved shadows in midnight petrol, restrained worn paper grain and linocut details, seafoam and ochre highlights. Strong graphic composition, playful but dignified. Full statue head comfortably inside the frame. This scene is the illustrated right panel of an editorial island field journal.
