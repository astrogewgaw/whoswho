
<div align="center">

# whoswho

<br/><br/>
<img
alt="Header Image"
src="https://raw.githubusercontent.com/astrogewgaw/logos/main/rasters/whoswho.png"
/>
<br/><br/>

![License][license]
[![Gitmoji][gitmoji-badge]][gitmoji]

![Last Updated][updated]

![Count][count]
![Contactable][contactable]
![Tweeters][tweeters]

</div>

<br/>

<div align="justify">

This repository holds the [**Who's Who in Astrochemistry**][whoswho], a contact
list of astrochemists from around the globe. The website is built with
[**Quarto**][quarto] and published to GitHub Pages.

| Path | What it is |
| --- | --- |
| `_quarto.yml`, `styles.scss` | Site configuration, navigation and theme. |
| `index.qmd`, `data.qmd`, `edits.qmd`, `globe.qmd` | The four pages of the site. |
| `data/whoswho.csv` | The database, shown on the *Data* page. |
| `scripts/update.py` | Pulls the latest list from the Google Sheet and refreshes the badges above. |

To preview the site locally (it reloads as you edit):

```bash
quarto preview
```

To update your copy of the database (only the Python standard library is needed):

```bash
python scripts/update.py
```

To print statistics about the local copy of the database:

```bash
python scripts/update.py --stats
```

Every push to `main` re-renders the site and publishes it. The database is also
refreshed automatically every Christmas. If you see a bug or want a feature, open
an [**issue**][issues].

[whoswho]: https://whoswho.astrogewgaw.com
[issues]: https://github.com/astrogewgaw/whoswho/issues
[quarto]: https://quarto.org

[gitmoji]: https://gitmoji.dev
[license]: https://img.shields.io/github/license/astrogewgaw/whoswho?style=for-the-badge
[count]: https://img.shields.io/badge/Astrochemists-405-blueviolet?style=for-the-badge
[updated]: https://img.shields.io/badge/Last%20Updated-Thursday%2025%20December,%202025%2012:57:08%20pm%20UTC-purple?style=for-the-badge
[gitmoji-badge]: https://img.shields.io/badge/gitmoji-%20😜%20😍-FFDD67.svg?style=for-the-badge
[tweeters]: https://img.shields.io/badge/Tweeters-55-blue?style=for-the-badge&logo=twitter
[contactable]: https://img.shields.io/badge/Contactable-302-darkgreen?style=for-the-badge&logo=gmail

</div>
