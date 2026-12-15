# Mohammad Zeeshan · Portfolio with a free CMS

Your portfolio, with every text, image, link and list stored in editable content files.
You can edit it two ways, both free:

- **Online CMS** (Pages CMS): forms on any device, at app.pagescms.org.
- **Editor inside your site**: open your site with `#/admin` at the end of the address, then click text and images to change them.

Both save to the same files, so use whichever is handy.

```
index.html        the site
content/          all text, links and lists (JSON files)
images/           all images (new uploads go to images/uploads)
.pages.yml        the online CMS setup
```

---

## 1. Put the site online with GitHub Pages (once, about 10 minutes)

1. Create a free account at [github.com](https://github.com) (skip this if you have one).
2. Click **New repository**. Name it `portfolio`, keep it **Public**, then click **Create repository**.
   *Tip: name it `yourusername.github.io` instead, and your site address won't end in `/portfolio`.*
3. On the empty repository page, click **uploading an existing file**. Drag in **everything** from this folder: `index.html`, the `content` and `images` folders, and the two hidden files `.pages.yml` and `.nojekyll`. Then click **Commit changes**.
   - Files that start with a dot are hidden by default. On a Mac, press **Cmd + Shift + .** in Finder to show them. On Windows, open File Explorer, go to **View**, then turn on **Hidden items**.
   - If `.pages.yml` doesn't upload: click **Add file → Create new file**, name it `.pages.yml`, paste in everything from `pages-cms-config.yml`, then commit.
4. Go to **Settings → Pages**. Under **Build and deployment**, set **Source** to **Deploy from a branch**, then choose **main** and **/ (root)**, then click **Save**.
5. About a minute later your site is live at `https://yourusername.github.io/portfolio/`. The address also shows at the top of the Pages settings.

## 2. Edit with the online CMS (Pages CMS)

1. Go to [app.pagescms.org](https://app.pagescms.org) and click **Sign in with GitHub**.
2. When asked, allow Pages CMS to access your `portfolio` repository.
3. Open the repository. The sidebar lists everything you can edit:
   - **Settings**
   - **Home**
   - **Projects**
   - **Playground**
   - **About**
   - **Page images**
   - **Text · …** for each page
4. Change what you need and click **Save**. Every save goes live about a minute later.

It works on your phone, too.

## 3. Edit right on your site

1. Open `https://yourusername.github.io/portfolio/#/admin`.
2. To change your site:
   - **Text:** click any text on the page and type.
   - **Images:** click an image to replace it.
   - **Lists, links and settings:** use **Content**, or a purple **Edit …** chip on any list (strip, projects, tools …).
3. Changes save automatically as a draft on that device. If a list change isn't on the page yet, click **Update preview**.
4. Click **Publish**. The first time, it asks you to connect GitHub with a token:
   1. Open [github.com/settings/personal-access-tokens/new](https://github.com/settings/personal-access-tokens/new).
   2. Under **Repository access**, choose **Only select repositories**, then pick `portfolio`.
   3. Under **Permissions → Repository permissions**, set **Contents** to **Read and write**.
   4. Click **Generate token**, then copy it and paste it into the editor.

   The token is saved only in that browser. Visitors never see the editor, and nobody can publish without your token.
5. To leave the editor, open the **⋯** menu and click **Exit editor**.

The **⋯** menu also has:
- **Download backup**: all your content in one file.
- **Load a backup**
- **Download single-file site**: the whole site as one HTML file you can keep or host anywhere.
- **Discard unpublished changes**

---

## What you can change

| Where | What |
|---|---|
| Settings | Name, header line, email, resume link, LinkedIn / Behance / Instagram / X, **Open to work** on or off, avatar, project links (Campus Pilot app, Framer case studies, DigiMantra site, Pay Equity), search description |
| Home | Moving UI strip (portrait or landscape shots), selected work, live projects, tools, services, ways of working, life-outside photos, plus every heading and line |
| Projects | Add, remove or reorder projects (each links to a case study or any web address), and which "More work" cards show under each case study |
| Playground | Design and AI experiments: image, title, category, wide tile, brief |
| About | Portrait, tags, numbers, experience, education, education photo, how-I-work steps, photos, every paragraph |
| Case studies | Every heading, paragraph and image |

## Good to know

- **Images:** JPG, PNG and WebP all work. The site editor resizes uploads to 2000 px and converts them to WebP. With Pages CMS, try to keep each image under about 1 MB.
- **Resume as a PDF:** upload the PDF in Pages CMS (Media) and paste its address into **Resume link**. A Google Drive link works too.
- **History:** every change is saved in GitHub, so you can see or undo older versions from the repository's commit history.
- **Two editors at once:** if a file was changed in Pages CMS while you were editing on the site, Publish warns you before replacing it.
- **Custom domain:** go to **Settings → Pages → Custom domain**.
- The case study layouts are fixed. Their text and images are all editable, and new projects can link to Behance, a live site or a Framer page.
