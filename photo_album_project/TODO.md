# TODO

## Task: Uploaded photo not visible

### Step 1 — Repo analysis

- [x] Search for MEDIA/MEDIA_URL/MEDIA_ROOT/static handling and how images are rendered
- [x] Inspect Photo/Album models and templates that show uploaded photos
- [x] Inspect settings for file storage backend (Cloudinary vs local media)

### Step 2 — Implement fix

- [ ] Add template-level fallback so the page won’t render a broken image when `photo.image.url` is empty/invalid
- [ ] Add Cloudinary configuration validation in `settings.py` (warn loudly if creds missing)
- [ ] (If needed) ensure Cloudinary storage is actually used for `ImageField`

### Step 3 — Test

- [ ] Run migrations if any schema changes are needed (expected: none)
- [ ] Upload a photo and verify it renders on album detail
- [ ] If still broken, check generated image URLs in rendered HTML and verify they’re publicly accessible on Render
