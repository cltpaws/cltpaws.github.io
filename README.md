# Greater Charlotte Pamper and Walk Sitters

[![Website status](https://img.shields.io/website?url=https%3A%2F%2Fcltpaws.github.io&label=website)](https://cltpaws.github.io)
[![Deploy](https://github.com/cltpaws/cltpaws.github.io/actions/workflows/pages.yml/badge.svg?branch=main)](https://github.com/cltpaws/cltpaws.github.io/actions/workflows/pages.yml)

The Greater Charlotte Pamper and Walk Sitters (PAWS) website, built with [Jekyll](https://jekyllrb.com/).

## Run it locally

Requires the Ruby version in `.ruby-version`.

```bash
bundle install
bundle exec jekyll serve
```

Then open <http://localhost:4000>.

## Change the content

| To change | Edit |
| --- | --- |
| Phone, email, social links, service area | `_config.yml` (restart the server afterwards) |
| Services and prices | `_data/services.yml` |
| Carey and Alex's bios | `_data/team.yml` |
| Gallery photos | `_data/gallery.yml`, with the images in `assets/img/pets` |
| Colors, light and dark | the top of `assets/css/main.css` |

Resize new photos to about 720px wide and remove their location data before adding them. This repository is public.

## Publish a change

Changes to `main` go through a pull request. `.github/workflows/test-build.yml` builds the site and checks that every internal link, image, and section link works, and it must pass before merging. To run the same checks yourself:

```bash
bundle exec jekyll build --strict_front_matter
python3 scripts/check_site.py _site
```

Merging runs `.github/workflows/pages.yml`, which publishes the site a minute or so later.

## Launch

The site is at <https://cltpaws.github.io> until the domain moves from Squarespace.

1. In the repository's **Settings > Pages**, enter `www.cltpaws.com` as the custom domain, then update the DNS records at DNSimple.
2. Cancel Squarespace only after the new site is live on the domain.

Old Squarespace addresses such as `/ourservices` redirect to the matching section. They are in `redirects/`.

## Copyright

© 2026 Greater Charlotte Pamper and Walk Sitters, LLC. All rights reserved. This repository is public so that GitHub can host the website, but its contents aren't offered for reuse. See [LICENSE](LICENSE), which also lists the fonts and other third-party work that keep their own terms.
