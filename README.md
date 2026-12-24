# Alpenglow

Static archive of Christof Ruch’s nature photography blog. The January 6, 2014 WordPress backup supplied 68 public posts dated 2008-2013 and six published pages. The January 26 backup added the Lightroom Birding Plugin page and two reader comments. The archive now contains seven published pages, 56 approved reader comments and 57 photos across ten SimpleViewer galleries rebuilt in HTML. The homepage uses a Lofoten photograph from the original site’s headers.

## Browse locally

Open [docs/index.html](docs/index.html) in a browser. To preview it over HTTP with PHP installed, run the following from the repository root and open [127.0.0.1:8000](http://127.0.0.1:8000/).

```powershell
php -S 127.0.0.1:8000 -t docs
```

PHP serves the files for this optional local preview. The website itself is plain HTML, CSS and images.

## Publish on GitHub Pages

After adding, moving or removing pages, run `python sitemap.py` with Python 3.9 or later and commit `docs/sitemap.xml` with the changes.

1. Push the repository to GitHub on the `main` branch.
2. Open **Settings → Pages** and choose **Deploy from a branch**.
3. Select **main** and **/docs**, then save. GitHub displays the published URL after deployment.

The dated WordPress permalinks still work under the project prefix. Links between articles use the archived pages and their local images. The `.nojekyll` file enables direct publishing of the generated site. [GitHub Pages documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

## Restoration notes

- The Alpenglow photo archive supplied 20 missing uploads. The Dropbox backup supplied the [last five missing uploads](MISSING-MEDIA.md) and the Lightroom Birding Plugin illustrations. Competition photographs link to the Natural History Museum. Screenshots containing third-party maps are omitted.
- The archived Imprint retains the original licensing notice. Its old contact image and tracking-policy text were removed, as were the obsolete contact address on About, legacy software downloads, GPS tracks and the old FeedBurner link.
- Reader comments are shown in date order as plain text with their public display names. The database, drafts, spam, account details, commenter contact fields, and the separate family gallery are outside the archive.
- One restored JPEG had embedded GPS coordinates. Those tags were removed from the archived copy.
- The December 2026 outbound link audit adds inline notes for pages that are missing, redirect to general pages, or have changed purpose. Where the same resource was found at a new URL, the note links there. An unverified note means the original destination could not be confirmed and may still work.
