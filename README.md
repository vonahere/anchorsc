# Anchor Sealcoating Website

Files to upload (unzip `anchor-sealcoating.zip` first, then upload everything inside it):
- `index.html`: the website
- `images/`: the 4 photos, already compressed to WebP (about 240 KB total) for fast loading
- `robots.txt` and `sitemap.xml`: help Google find and index the site

## Photos
Every photo is stored on your own site in `images/`, so nothing loads from other websites. Each one is named with keywords and has a written description, which helps Google Images.
- Snow removal photos: the ones you supplied
- Cracked asphalt (before): Unsplash, free for commercial use
- Sealcoated driveway (after): U.S. Geological Survey, public domain

**To swap in your own job photos later:** save each new photo under the same file name and replace the old one in `images/`. A .webp file is best: free sites like squoosh.app convert and shrink photos. If you use a .jpg instead, change the matching file name in `index.html`.

## 1. Publish on GitHub Pages
1. Sign in at github.com and click **+ → New repository**. Name it `anchor-sealcoating`, set it to **Public**, then click **Create repository**.
2. Click **uploading an existing file**. Drag in `index.html`, `robots.txt`, `sitemap.xml` **and the whole `images` folder**, which keeps its folder name when you drag it in. Then click **Commit changes**.
3. Go to **Settings → Pages**. Set Source to **Deploy from a branch** and Branch to **main** / **(root)**, then click **Save**.
4. After 1–2 minutes the site is live at `https://YOURUSERNAME.github.io/anchor-sealcoating/`.

## 2. Your site address
The site lives at **https://anchoryourproperty.com/**. The `CNAME` file tells GitHub Pages to use that domain, so don't delete it. In **Settings → Pages**, keep **Enforce HTTPS** ticked.

## 3. Get found on Google (the biggest wins)
1. **Google Business Profile** (business.google.com): create a free listing as a service-area business in Attleboro and add the same towns. For local searches like "sealcoating near me" this matters more than anything on the website.
2. **Google Search Console** (search.google.com/search-console): choose **Domain**, enter `anchoryourproperty.com` and add the TXT record it gives you at your domain registrar. You can also choose **URL prefix**, enter `https://anchoryourproperty.com/` and use the HTML tag option: send me the tag and I'll add it. Then submit `https://anchoryourproperty.com/sitemap.xml`.
3. Ask happy customers for Google reviews.
4. Add real job photos. Name them like `driveway-sealcoating-north-attleborough.jpg` and give each one alt text.
5. Use the exact same name, phone number and town on Facebook, Yelp, Nextdoor and similar sites.

## What's already built in for SEO
- A page title, description and main heading aimed at "driveway sealcoating Attleboro MA"
- LocalBusiness schema telling Google your services, phone number, and all 12 towns you serve
- FAQ schema, which can show your questions and answers directly in Google results
- A service-area section and an FAQ that mention each town naturally
- Previews for links shared on Facebook or by text, a canonical URL, robots.txt and a sitemap
- Works well on phones and loads fast, with a single file and no heavy images
