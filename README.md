# The Jesus Way website

Static website for The Jesus Way (TheJesusWayIowa.com), hosted on Netlify.

- `site/` is the finished website that Netlify publishes (set in `netlify.toml`).
- `src/build.py` builds every page in `site/` from one file. Phone, email, mailing address and the bed-availability message are at the top under SETTINGS.
- `src/site.css` is the shared look (colors, fonts, layout).
- `site/forms/` holds the fillable Project 5:17 application and house rules PDFs offered for download.

To rebuild after editing: `python3 src/build.py`

Forms (referral, packet request, application upload, online application, contact) use Netlify Forms.
After the first deploy, turn on email notifications in Netlify under Site configuration > Forms > Form notifications.
