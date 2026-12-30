# cltpaws.github.io

Greater Charlotte Pamper And Walk Sitters website, built with [Jekyll](https://jekyllrb.com/).

## Run it locally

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
| Colors | the top of `assets/css/main.css` |

Resize new photos to about 720px wide and remove their location data before adding them. This repository is public.

## Launch

1. In the repository's **Settings > Pages**, set the source to **GitHub Actions**.
2. Push to `main`. The site publishes to <https://cltpaws.github.io>.
3. To move the domain, enter `www.cltpaws.com` as the custom domain in the same settings, then update the DNS records at DNSimple.
4. Cancel Squarespace only after the new site is live on the domain.

Old Squarespace addresses such as `/ourservices` redirect to the matching section. They are in `redirects/`.
