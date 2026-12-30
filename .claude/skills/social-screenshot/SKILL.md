---
name: social-screenshot
description: Make an image of a news post's preview for sharing on social media such as LinkedIn, using utils/screenshot_post_preview.py, and check that the image reads well. Use when asked for a screenshot, image, card, or graphic of a news post, release announcement, or newsletter for social media.
---

# Social media screenshot

[utils/screenshot_post_preview.py](../../../utils/screenshot_post_preview.py) renders a post's excerpt, as shown on the News page, onto a 1080 x 1350 canvas in `social/`, which git ignores. Use it rather than taking a screenshot of a preview server. Run all commands from the repository root, with the `moalmanac-docs` environment's Python.

## 1. Choose the post

Use the posts the user named. Otherwise use the newest in `docs/news/posts/` by date, and say which one you chose. If several share that date, make an image of each.

Check that each post has a `<!-- more -->` marker. Without one, the excerpt is the whole post, which is too long to read in one image. Ask where to put the marker before going on.

## 2. Generate the image

```bash
python utils/generate_schema_pages.py
python utils/generate_api_pages.py
python utils/copy_algorithm_pages.py
python utils/screenshot_post_preview.py <slug> [<slug> ...]
```

The screenshot script builds the site itself; pass `--no-build` when only changing how the image is framed.

If Playwright or Chromium is missing:

```bash
python -m pip install -r requirements-dev.txt
python -m playwright install chromium
```

## 3. Check the image

Open each `social/<slug>-linkedin.png` with Read and check that:

- the date, categories, and title are shown;
- no text is cut off at an edge;
- the text is large enough to read on a phone;
- no "View on GitHub" or "Continue reading" line is left over.

## 4. Adjust if needed

- Short excerpt with too much white space: raise `--max-zoom` (default 1.4).
- Text too close to the edges: raise `--padding` (default 48).
- Text too small: the excerpt is too long. Suggest moving `<!-- more -->` up, and do not edit the post without being asked.

For another size, pass `--width` and `--height` (for example `--width 1080 --height 1080` for a square). The file name still ends in `-linkedin.png`, so also pass `--output-dir social/<name>` to keep the default image.

## 5. Hand off

Send the images to the user and give their paths. Do not post them anywhere.
